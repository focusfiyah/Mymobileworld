"""First cut from Shot Cam takes: quick cuts (silent, hard cuts, 7-20 s). $0, local ffmpeg + OpenCV.

usage: python3 autocut.py quick LIST.json TAKES_DIR OUT_DIR [--length 7] [--preset veryfast] [--allow-missing]
LIST.json = the app's record (store.py get ID). Takes are found by name: "<slug> S03 take2.mp4".
Per shot it scores every take in short windows (sharp, well lit, moving, not jerky; the first 0.3 s and last 0.4 s
are skipped because the thumb is on the button), keeps the best window, and joins them in shot order.
Writes OUT/cut.mp4, OUT/plan.json (take + seconds used per shot, and the runner-up), OUT/sheet.jpg (3 frames a shot).
Prints CUT_OK only when the finished file passes: 1080x1920, no audio, right length, no black or frozen stretch.
"""
import argparse, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import cv2
import numpy as np

NAME = re.compile(r"^(.+) S(\d\d+) take(\d+)( phone)?(?: ?\(\d+\))?\.(mp4|mov|webm|m4v)$", re.I)
FPS, W, H = 10, 360, 640


def run(*a):
    return subprocess.run(a, capture_output=True, text=True, check=True)


def probe(p):
    d = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", p).stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    return {"dur": float(d["format"].get("duration") or v.get("duration") or 0), "w": v["width"], "h": v["height"],
            "hdr": v.get("color_transfer") in ("arib-std-b67", "smpte2084"), "audio": any(s["codec_type"] == "audio" for s in d["streams"])}


def find_takes(folder, slug):
    """{shot: [path...]} for this video only; other products' files in the same folder are ignored."""
    out = {}
    for root, _, files in os.walk(folder):
        for f in sorted(files):
            m = NAME.match(f)
            if m and m[1].lower() == slug.lower():
                out.setdefault(int(m[2]), []).append(os.path.join(root, f))
    return out


def measure(p):
    """Per-frame sharpness, brightness, motion and camera jerk at 10 fps."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-an", "-vf", f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},format=gray",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)
    sharp = np.array([cv2.Laplacian(f, cv2.CV_64F).var() for f in fr])
    light = fr.reshape(len(fr), -1).mean(1)
    small = [cv2.resize(f, (90, 160)).astype(np.float32) for f in fr]
    motion = np.array([0.0] + [float(np.abs(b - a).mean()) for a, b in zip(small, small[1:])])
    win = cv2.createHanningWindow((90, 160), cv2.CV_32F)
    shift = np.array([[0.0, 0.0]] + [cv2.phaseCorrelate(a, b, win)[0] for a, b in zip(small, small[1:])])
    jerk = np.zeros(len(fr))
    if len(fr) > 2:
        jerk[2:] = np.linalg.norm(np.diff(shift, axis=0)[1:], axis=1)
    return {"sharp": sharp, "light": light, "motion": motion, "jerk": jerk}


def windows(p, info, m, need):
    n, w = len(m["sharp"]), max(2, round(need * FPS))
    lo, hi = round(0.3 * FPS), n - round(0.4 * FPS) - w
    if hi < lo:
        lo = hi = max(0, (n - w) // 2)
    for i in range(lo, hi + 1):
        k = slice(i, i + w)
        light, mot = m["light"][k].mean(), m["motion"][k].mean()
        score = np.log1p(np.percentile(m["sharp"][k], 25))            # the soft frames decide, not the best one
        score -= 0.35 * min(3, np.percentile(m["jerk"][k], 90))       # hand jolts
        score -= 0.02 * max(0, 70 - light) + 0.02 * max(0, light - 205)
        score += 0.35 * min(1, mot / 2) - (0.8 if mot < 0.25 else 0)  # a still shot reads as a picture
        yield {"file": p, "start": round(i / FPS, 2), "score": round(float(score), 3), "light": round(float(light)), "motion": round(float(mot), 2)}


def pick(paths, need):
    best = []
    for p in paths:
        info = probe(p)
        if info["dur"] < need + 0.1:
            continue
        w = max(windows(p, info, measure(p), need), key=lambda x: x["score"], default=None)
        if w:
            best.append(dict(w, hdr=info["hdr"]))
    return sorted(best, key=lambda x: -x["score"])


def render(c, dur, out, preset):
    vf = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,format=yuv420p"
    if c["hdr"]:   # iPhone camera HDR looks washed out unless it is mapped down
        vf = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p," + vf
    frames = round(dur * 30)
    run("ffmpeg", "-v", "error", "-y", "-ss", str(c["start"]), "-i", c["file"], "-frames:v", str(frames), "-vf", vf, "-an", "-map_metadata", "-1",
        "-c:v", "libx264", "-preset", preset, "-crf", "18", "-threads", "2", out)


def check(p, length):
    i, errs = probe(p), []
    if (i["w"], i["h"]) != (1080, 1920): errs.append(f"size {i['w']}x{i['h']}")
    if i["audio"]: errs.append("has audio")
    if abs(i["dur"] - length) > 0.2: errs.append(f"length {i['dur']:.2f} s, planned {length:.2f} s")
    log = subprocess.run(["ffmpeg", "-i", p, "-vf", "blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-60dB:d=0.5", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    if "black_start" in log: errs.append("black frames")
    if "freeze_start" in log: errs.append("a frozen stretch")
    return errs, i["dur"]


def quick(a):
    rec = json.load(open(a.list))
    if rec.get("type") != "quick":
        sys.exit(f"this video is type {rec.get('type')!r}, not quick cuts")
    shots, takes = rec["shots"], find_takes(a.takes, rec["slug"])
    length = a.length or rec.get("length") or 10
    missing = [s["n"] for s in shots if s["n"] not in takes]
    if missing and not a.allow_missing:
        print("MISSING_SHOTS", *missing); sys.exit(2)
    use = [s for s in shots if s["n"] in takes]
    if not use:
        print("NO_TAKES for", rec["slug"]); sys.exit(2)
    need = round(length / len(use) * 30) / 30
    os.makedirs(a.out, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        picks = list(ex.map(lambda s: pick(takes[s["n"]], need), use))
    short = [s["n"] for s, p in zip(use, picks) if not p]
    if short:
        print("TOO_SHORT_SHOTS", *short, f"(each needs {need + 0.1:.1f} s)"); sys.exit(2)
    parts = [os.path.join(a.out, f"part{s['n']:02d}.mp4") for s in use]
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda x: render(x[0][0], need, x[1], a.preset), zip(picks, parts)))
    lst = os.path.join(a.out, "parts.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    cut = os.path.join(a.out, "cut.mp4")
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", cut)
    total = need * len(use)
    plan = {"id": rec["id"], "length": round(total, 2), "missing": missing, "shots": [
        {"n": s["n"], "direction": s["direction"], "used": p[0], "runner_up": p[1] if len(p) > 1 else None} for s, p in zip(use, picks)]}
    for s in plan["shots"]:
        for k in ("used", "runner_up"):
            if s[k]: s[k] = dict(s[k], file=os.path.basename(s[k]["file"]))
    json.dump(plan, open(os.path.join(a.out, "plan.json"), "w"), indent=1)
    run("ffmpeg", "-v", "error", "-y", "-i", cut, "-vf", f"fps=3/{need:.4f},scale=270:-1,tile=6x{-(-len(use) // 2)}", "-frames:v", "1", "-q:v", "3", os.path.join(a.out, "sheet.jpg"))
    errs, dur = check(cut, total)
    for s in plan["shots"]:
        u = s["used"]; print(f"S{s['n']:02d} {u['file']} from {u['start']} s (light {u['light']}, motion {u['motion']})" + ("  DARK" if u["light"] < 60 else ""))
    if errs:
        print("FAIL " + "; ".join(errs)); sys.exit(1)
    print(f"CUT_OK {dur:.2f}s {len(use)} shots" + (f" MISSING {missing}" if missing else ""))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["quick"]); ap.add_argument("list"); ap.add_argument("takes"); ap.add_argument("out")
    ap.add_argument("--length", type=float); ap.add_argument("--preset", default="veryfast"); ap.add_argument("--allow-missing", action="store_true")
    quick(ap.parse_args())
