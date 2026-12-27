"""First cut from Shot Cam takes. $0, local ffmpeg + OpenCV + faster-whisper. The record decides which edit:
quick: silent hard cuts, 7-20 s. own / script on camera: best take of each line, gaps closed, her real voice at normal speed.
own / script as voiceover: the voice take leads, the best parts of each line's clips play under it.
free: whatever they filmed, in their order. Talking: all of it minus pauses and repeated tries, clips without talking become cutaways.
No sound: the best moments of every clip.
Per-person settings and notes: styles/grace.json, styles/ralph.json (picked by who is filming).

usage: python3 autocut.py LIST.json TAKES_DIR OUT_DIR [--length 7] [--preset veryfast] [--allow-missing]
LIST.json = the app's record (store.py get ID). Takes are found by name: "<slug> S03 take2.mp4".
Per shot it scores every take in short windows (sharp, well lit, moving, not jerky; the first 0.3 s and last 0.4 s
are skipped because the thumb is on the button), keeps the best window, and joins them in shot order.
Writes OUT/cut.mp4, OUT/plan.json (take + seconds used per shot, and the runner-up), OUT/sheet.jpg (3 frames a shot).
Prints CUT_OK only when the finished file passes: 1080x1920, right length, no black or frozen stretch; silent videos have no
audio; talking videos are transcribed again and compared with the script, and the longest pause is measured.
"""
import argparse, difflib, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
try:
    import cv2, numpy as np
except ImportError:   # a fresh session has neither (first real use, 2026-12-26)
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "opencv-python-headless", "numpy"], check=True)
    import cv2, numpy as np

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


def render(c, dur, out, preset, zoom=1.0):
    vf = "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1,format=yuv420p"
    if c["hdr"]:   # iPhone camera HDR looks washed out unless it is mapped down
        vf = "zscale=t=linear:npl=150,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p," + vf
    if zoom != 1:
        vf += f",crop=iw/{zoom}:ih/{zoom}:(iw-iw/{zoom})/2:(ih-ih/{zoom})/3,scale=1080:1920:flags=lanczos"
    frames = round(dur * 30)
    run("ffmpeg", "-v", "error", "-y", "-ss", str(c["start"]), "-i", c["file"], "-frames:v", str(frames), "-vf", vf, "-an", "-map_metadata", "-1",
        "-c:v", "libx264", "-preset", preset, "-crf", "18", "-threads", "2", out)


def check(p, length, silent=True):
    i, errs = probe(p), []
    if (i["w"], i["h"]) != (1080, 1920): errs.append(f"size {i['w']}x{i['h']}")
    if i["audio"] == silent: errs.append("has audio" if silent else "no audio")
    if abs(i["dur"] - length) > 0.2: errs.append(f"length {i['dur']:.2f} s, planned {length:.2f} s")
    log = subprocess.run(["ffmpeg", "-i", p, "-vf", "blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-60dB:d=0.5", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    if "black_start" in log: errs.append("black frames")
    if "freeze_start" in log: errs.append("a frozen stretch")
    return errs, i["dur"]


def join(parts, out):
    lst = out + ".txt"
    open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out)


def sheet(cut, n, dur, out):
    n = max(1, min(n, 24))
    run("ffmpeg", "-v", "error", "-y", "-i", cut, "-vf", f"fps={3 * n / dur:.4f},scale=270:-1,tile=6x{-(-n // 2)}", "-frames:v", "1", "-q:v", "3", out)


def shot_takes(a, rec):
    takes = find_takes(a.takes, rec["slug"])
    missing = [s["n"] for s in rec["shots"] if s["n"] not in takes]
    if missing and not a.allow_missing:
        print("MISSING_SHOTS", *missing); sys.exit(2)
    use = [s for s in rec["shots"] if s["n"] in takes]
    if not use:
        print("NO_TAKES for", rec["slug"]); sys.exit(2)
    return takes, use, missing


def finish(a, plan, cut, total, n, silent, more=()):
    json.dump(plan, open(os.path.join(a.out, "plan.json"), "w"), indent=1)
    sheet(cut, n, total, os.path.join(a.out, "sheet.jpg"))
    errs, dur = check(cut, total, silent)
    errs += more
    if errs:
        print("FAIL " + "; ".join(errs)); sys.exit(1)
    print(f"CUT_OK {dur:.2f}s {n} shots" + (f" MISSING {plan['missing']}" if plan["missing"] else ""))


def quick(a, rec, style):
    takes, use, missing = shot_takes(a, rec)
    length = a.length or rec.get("length") or style["quick"]["length"]
    need = round(length / len(use) * 30) / 30
    with ThreadPoolExecutor(4) as ex:
        picks = list(ex.map(lambda s: pick(takes[s["n"]], need), use))
    short = [s["n"] for s, p in zip(use, picks) if not p]
    if short:
        print("TOO_SHORT_SHOTS", *short, f"(each needs {need + 0.1:.1f} s)"); sys.exit(2)
    parts = [os.path.join(a.out, f"part{s['n']:02d}.mp4") for s in use]
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda x: render(x[0][0], need, x[1], a.preset), zip(picks, parts)))
    cut = os.path.join(a.out, "cut.mp4"); join(parts, cut)
    base = lambda w: w and dict(w, file=os.path.basename(w["file"]))
    plan = {"id": rec["id"], "length": round(need * len(use), 2), "missing": missing, "shots": [
        {"n": s["n"], "direction": s["direction"], "used": base(p[0]), "runner_up": base(p[1]) if len(p) > 1 else None} for s, p in zip(use, picks)]}
    for s in plan["shots"]:
        u = s["used"]; print(f"S{s['n']:02d} {u['file']} from {u['start']} s (light {u['light']}, motion {u['motion']})" + ("  DARK" if u["light"] < 60 else ""))
    finish(a, plan, cut, need * len(use), len(use), True)


# ---------- talking ----------
SR, HOP = 48000, 480   # sound at 48 kHz, loudness every 10 ms


def sound(p):
    raw = run_bytes("ffmpeg", "-v", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-")
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


def run_bytes(*a):
    return subprocess.run(a, capture_output=True, check=True).stdout


TIGHT = 16   # dB under her voice: quieter than this sounds like a gap, even with a breath, a word's tail or room noise in it
def loud(x, ws=(), under=20):
    """True where someone is speaking, every 10 ms (level set from this clip's own voice and room noise).
    Between two words of ws only sound near voice level counts, so rustling in a gap is still a gap."""
    n = len(x) // HOP
    db = 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-6)
    db = np.convolve(db, np.ones(3) / 3, "same")
    floor, voice = np.percentile(db, 5), np.percentile(db, 90)
    on = db > max(voice - under, min(floor + 8, voice - 15))
    for p, q in zip(ws, ws[1:]):
        if q["a"] - p["b"] > 0.2:
            k = slice(round(p["b"] * 100) + 5, round(q["a"] * 100) - 5); on[k] &= db[k] > voice - 12
    return on


def longest_pause(x):
    on, best, k = loud(x, under=TIGHT), 0, 0
    for v in on:
        k = 0 if v else k + 1; best = max(best, k)
    return best * HOP / SR


COMMON = set("the and you your for are but with that this its they them she her his have has had was can could will just get got too very all out from also when what how there here not dont im ive youre theyre other getting going really".split())
ONES = "zero one two three four five six seven eight nine ten eleven twelve".split()
def norm(t):
    w = re.sub(r"[^a-z0-9' ]", " ", t.lower().replace("\u2019", "'").replace("-", " ")).replace("'", "").split()
    return [ONES[int(x)] if x.isdigit() and int(x) < 13 else x for x in w]


def transcribe(files, out, *opts):
    py = os.path.expanduser("~/.cache/transcribe-venv/bin/python")
    if not os.path.exists(py):   # talking videos need the free local transcriber
        subprocess.run([sys.executable, "-m", "venv", os.path.dirname(os.path.dirname(py))], check=True)
        subprocess.run([py, "-m", "pip", "install", "-q", "faster-whisper", "numpy"], check=True)
    if not os.path.exists(py):
        sys.exit("NO_TRANSCRIBER: run the transcribe skill once on any file, it installs itself")
    run(py, os.path.join(os.path.dirname(os.path.abspath(__file__)), "words.py"), out, *opts, *files)
    return json.load(open(out))


def best_line(line, ws):
    """Where this line is said best in a take: (share of its words said, start s, end s). A later try wins a tie."""
    want, flat = norm(line), [(n, w) for w in ws for n in norm(w["w"])]
    best = None
    for i in range(len(flat)):
        if flat[i][0] not in want[:3]:
            continue
        for extra in (0, 2, 5):
            seg = flat[i:i + len(want) + extra]
            m = [b for b in difflib.SequenceMatcher(None, want, [n for n, _ in seg], autojunk=False).get_matching_blocks() if b.size]
            if not m:
                continue
            seg = seg[m[0].b:m[-1].b + m[-1].size]
            hit = sum(b.size for b in m)
            score = 2 * hit / (len(want) + len(seg))
            if best is None or score >= best[0] - 1e-9 and (score > best[0] + 1e-9 or seg[0][1]["a"] > best[1] + 0.5):
                best = (score, seg[0][1]["a"], seg[-1][1]["b"])
    return best


def stretches(spans, snd, out):
    """Every stretch of talking inside the chosen spans [(file, from, to)], heard on its own: one [{"a", "b", "t": words}] per span. Over a whole file the transcriber skips a
    false start that is said again, so it stays in the cut unnoticed (walking stick, 2026-12-27)."""
    import wave
    d = os.path.join(out, "stretches"); os.makedirs(d, exist_ok=True); todo = []
    for k, (f, t0, t1) in enumerate(spans):
        runs = []
        for i, v in enumerate(loud(snd[f])):
            if v and runs and i - runs[-1][1] <= 35: runs[-1][1] = i + 1
            elif v: runs.append([i, i + 1])
        runs = [(max(b, int(t0 * 100) - 10), min(e, int(t1 * 100) + 15)) for b, e in runs]   # she may run straight on into the next line
        for b, e in (r for r in runs if r[1] - r[0] >= 12 and r[1] / 100 > t0 + 0.05 and r[0] / 100 < t1 - 0.05):
            p = os.path.join(d, f"{k:02d}_{b:05d}.wav")
            with wave.open(p, "wb") as h:
                h.setnchannels(1); h.setsampwidth(2); h.setframerate(SR); h.writeframes((snd[f][max(0, b - 10) * HOP:(e + 10) * HOP] * 32767).astype("<i2").tobytes())
            todo.append((k, b / 100, e / 100, p))
    heard = transcribe([p for *_, p in todo], os.path.join(out, "stretches.json")) if todo else {}
    res = [[] for _ in spans]
    for k, b, e, p in todo: res[k].append({"a": b, "b": e, "t": [n for w in heard[p] for n in norm(w["w"])]})
    return res


def where(want, t):
    """(words matched, first, last): the part of the line this stretch covers, or None when it is not part of the line."""
    best = None
    for i in range(len(want)):
        m = [b for b in difflib.SequenceMatcher(None, want[i:i + len(t) + 2], t, autojunk=False).get_matching_blocks() if b.size]
        hit = sum(b.size for b in m)
        if m and m[0].a == 0 and (best is None or hit > best[0]): best = (hit, i, i + m[-1].a + m[-1].size)
    return best


def last_tries(line, runs):
    """The stretches to keep: the chain, in order, that says most of the line without saying any part twice. The latest try wins a tie."""
    want = norm(line); w = [where(want, r["t"]) for r in runs]; chain = {}
    for i, x in enumerate(w):
        if not x: continue
        prev = max((j for j in chain if w[j][2] <= x[1] + 1), key=lambda j: (chain[j][0], j), default=None)
        chain[i] = (x[0] + (chain[prev][0] if prev is not None else 0), prev)
    i, keep = max(chain, key=lambda i: (chain[i][0], i), default=None), []
    while i is not None: keep.append(i); i = chain[i][1]
    return [runs[i] for i in sorted(keep)], [r for i, r in enumerate(runs) if i not in keep]


def pieces(x, a, b, st, ws=()):
    """Speech stretches between a and b seconds with every pause over st.gap cut down to st.breath."""
    on = loud(x, ws, TIGHT); n = len(on); lo, hi = int(a * 100), int(b * 100)
    i = max(0, lo - 12); hi2 = min(n, hi + 30)
    while i < min(lo + 25, n) and not on[i]: i += 1          # first sound of the first word
    j = min(hi, n - 1)
    while j < hi2 - 6 and on[j:j + 6].any(): j += 1          # let the last word ring out
    runs, k = [], i
    while k < j:
        if on[k]:
            e = k
            while e < j and on[e]: e += 1
            if runs and k - runs[-1][1] <= st["gap"] * 100 - 5: runs[-1][1] = e
            else: runs.append([k, e])
            k = e
        else: k += 1
    first = next((w for w in ws if abs(w["a"] - a) < 0.02), None)
    while first and len(runs) > 1 and runs[1][0] < first["b"] * 100 and runs[0][1] - runs[0][0] < 35: runs.pop(0)   # a noise before the first word
    pad = st["breath"] / 2
    return [(max(0, r[0] / 100 - pad), min(len(x) / SR, r[1] / 100 + pad)) for r in runs if r[1] - r[0] >= 4]


def strays(audio):
    """A piece with under 0.35 s of voice is a clipped false start or a noise; the transcriber folds it into the next word (a double "because", 2026-12-27)."""
    out, t = [], 0
    for x in audio:
        if loud(x).sum() < 35: out.append(f"a stray {len(x) / SR:.2f} s sound at {t:.1f} s: listen, then cut it or say why it stays")
        t += len(x) / SR
    return out


def build(a, parts, audio, st):
    """Picture parts + voice pieces -> cut.mp4. Returns its path and length."""
    hdr = {p: probe(p)["hdr"] for p in {c["file"] for c, _, _ in parts}}
    out = [os.path.join(a.out, f"part{i:03d}.mp4") for i in range(len(parts))]
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda x: render(dict(x[0][0], hdr=hdr[x[0][0]["file"]]), x[0][1], x[1], a.preset, x[0][2]), zip(parts, out)))
    pic, cut, raw = (os.path.join(a.out, n) for n in ("picture.mp4", "cut.mp4", "voice.raw"))
    join(out, pic); x = np.concatenate(audio); x.astype("<f4").tofile(raw)
    run("ffmpeg", "-v", "error", "-y", "-i", pic, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", raw, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
        "-af", f"highpass=f=70,loudnorm=I={st['lufs']}:TP=-1.5:LRA=11,aresample={SR}", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", cut)
    total = len(x) / SR
    return cut, total


def voice_piece(x, b, n):
    """n frames of sound from b seconds, with 5 ms fades so a cut never clicks."""
    x = x[int(b * SR):int(b * SR) + n * SR // 30].copy(); x = np.pad(x, (0, n * SR // 30 - len(x))); k = SR // 200
    x[:k] *= np.linspace(0, 1, k); x[-k:] *= np.linspace(1, 0, k)
    return x


def talk(a, rec, style):
    vo = rec.get("voice") == "vo"
    takes, use, missing = shot_takes(a, rec)
    st = style["talk"]
    voice_shot = next((s for s in use if s["frame"] == "voice"), None)
    if vo and not voice_shot:
        print("MISSING_SHOTS voiceover"); sys.exit(2)
    lines = [s for s in use if s.get("line") and s["frame"] != "voice"]
    files = sorted({f for s in ([voice_shot] if vo else lines) for f in takes[s["n"]]})
    ws = transcribe(files, os.path.join(a.out, "words.json"))
    snd = {f: sound(f) for f in files}
    told, best = [], {}   # told: every kept stretch, as heard on its own
    audio, parts, plan, zoom, weak, starved = [], [], [], False, [], []
    for s in lines:
        cand = []
        for f in takes[voice_shot["n"]] if vo else takes[s["n"]]:
            m = best_line(s["line"], ws[f])
            if m: cand.append((m[0], os.path.basename(f), f, m[1], m[2]))
        if not cand:
            weak.append(s["n"]); continue
        cand.sort(key=lambda c: (round(c[0], 2), c[1])); best[s["n"]] = cand[-1]
    if weak: print("LINE_NOT_SAID", *weak); sys.exit(2)
    apart = dict(zip(best, stretches([(f, t0, t1) for _, _, f, t0, t1 in best.values()], snd, a.out)))
    for s in lines:
        score, _, f, t0, t1 = best[s["n"]]
        keep, drop = last_tries(s["line"], apart[s["n"]]); used = []
        ps = [p for r in keep for p in pieces(snd[f], max(r["a"], t0 if r is keep[0] and t0 < r["b"] else r["a"]), min(r["b"], max(t1, r["a"] + 0.2)), st, ws[f])] or pieces(snd[f], t0, t1, st, ws[f])
        told += [n for r in keep for n in r["t"]]
        for r in drop: print(f"  left out S{s['n']:02d} {r['a']:.1f}-{r['b']:.1f} s: {' '.join(r['t']) or '(noise)'}")
        frames = [max(3, round((e - b) * 30)) for b, e in ps]
        for (b, e), n in zip(ps, frames):
            audio.append(voice_piece(snd[f], b, n))
            if not vo:
                parts.append(({"file": f, "start": round(b, 3), "hdr": None}, n / 30, st["punch"] if zoom else 1.0)); zoom = not zoom
        if vo:   # pictures: best stretches of this line's clips, about style.vo.shot seconds each
            total = sum(frames); k = max(1, round(total / 30 / style["vo"]["shot"]))
            sizes = [total // k + (i < total % k) for i in range(k)]
            pool = []
            for p in takes[s["n"]]:
                i = probe(p)
                if i["dur"] > max(sizes) / 30 + 0.1:
                    pool += [dict(w, hdr=i["hdr"]) for w in windows(p, i, measure(p), max(sizes) / 30)]
            pool.sort(key=lambda w: -w["score"])
            for w in pool:
                if len(used) < k and all(w["file"] != u["file"] or abs(w["start"] - u["start"]) >= max(sizes) / 30 for u in used): used.append(w)
            if len(used) < k: starved.append(s["n"]); continue
            used.sort(key=lambda w: (w["file"], w["start"]))
            parts += [(w, n / 30, 1.0) for w, n in zip(used, sizes)]
        plan.append({"n": s["n"], "line": s["line"], "take": os.path.basename(f), "said": round(score, 2), "from": round(t0, 2), "to": round(t1, 2)})
        print(f"S{s['n']:02d} {os.path.basename(f)} {t0:.1f}-{t1:.1f} s, words {score:.0%}")
    if starved: print("TOO_SHORT_SHOTS", *starved, "(film these a little longer)"); sys.exit(2)
    cut, total = build(a, parts, audio, st)
    said = [n for w in transcribe([cut], os.path.join(a.out, "check.json"))[cut] for n in norm(w["w"])]
    want = [n for s in lines for n in norm(s["line"])]
    ops = [o for o in difflib.SequenceMatcher(None, want, said, autojunk=False).get_opcodes() if o[0] != "equal"]
    diff = [f"'{' '.join(want[i1:i2])}' heard as '{' '.join(said[j1:j2])}'" for _, i1, i2, j1, j2 in ops]
    ratio = difflib.SequenceMatcher(None, want, said, autojunk=False).ratio(); pause = longest_pause(sound(cut))
    print(f"script match {ratio:.0%}, longest pause {pause:.2f} s"); [print("  check:", d) for d in diff[:12]]
    extra = [" ".join(told[j1:j2]) for _, i1, i2, j1, j2 in difflib.SequenceMatcher(None, want, told, autojunk=False).get_opcodes() if (j2 - j1) - (i2 - i1) >= 3]
    more = [f"extra words left in: '{e}'" for e in extra] + strays(audio)
    more += ([f"only {ratio:.0%} of the script heard"] if ratio < 0.9 else []) + ([f"a {pause:.2f} s pause"] if pause > 0.22 else [])
    finish(a, {"id": rec["id"], "length": round(total, 2), "missing": missing, "script_match": round(ratio, 3), "longest_pause": round(pause, 2), "differences": diff, "lines": plan}, cut, total, len(parts), False, more)


def sentences(ws):
    """Spoken words grouped into sentences: at end punctuation or a pause over 0.6 s."""
    out = []
    for w in ws:
        if not out or w["a"] - out[-1][-1]["b"] > 0.6 or re.search(r"[.!?]$", out[-1][-1]["w"]): out.append([])
        out[-1].append(w)
    return out


def drop_repeats(lines):
    """Several tries at one sentence: keep the one most like the others (a flub is the odd one out; the later wins a tie),
    and put it where that sentence was first said."""
    t = [norm(" ".join(w["w"] for w in l["ws"])) for l in lines]; group = list(range(len(lines)))
    main = [{x for x in y if len(x) > 2 and x not in COMMON} for y in t]   # compare the words that carry the meaning
    same = lambda x, y: sum(b.size for b in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks())
    for i in range(len(lines)):
        for j in range(i):
            small = min(len(main[i]), len(main[j]))
            if small >= 2 and len(main[i] & main[j]) / small >= 0.65:
                old, new = group[i], group[j]; group = [new if g == old else g for g in group]
    keep, drop = [], []
    for g in dict.fromkeys(group):
        ids = [i for i, x in enumerate(group) if x == g]
        if len(t[ids[0]]) <= 2 and set(t[ids[0]]) <= set(ONES) | {"take"}: drop.append(ids[0]); continue   # "take two"
        best = max(ids, key=lambda i: (round(sum(2 * same(t[i], t[j]) / (len(t[i]) + len(t[j])) for j in ids), 2), i))
        keep.append((min(ids), best)); drop += [i for i in ids if i != best]
    return [lines[b] for _, b in sorted(keep)], [lines[i] for i in sorted(drop)]


def free(a, rec, style):
    takes = find_takes(a.takes, rec["slug"])
    if not takes: print("NO_TAKES for", rec["slug"]); sys.exit(2)
    order = [(n, max(takes[n], key=lambda p: int(NAME.match(os.path.basename(p))[3]))) for n in sorted(takes)]   # last try of each clip
    info = {p: probe(p) for _, p in order}
    if rec.get("voice") == "none": return free_silent(a, rec, style, order, info)
    st = style["talk"]; files = [p for _, p in order if info[p]["audio"]]
    ws = transcribe(files, os.path.join(a.out, "words.json"), "--vad") if files else {}
    lines, cutaways = [], []
    for n, p in order:
        if len(ws.get(p, [])) < 3: cutaways.append((n, p, len(lines))); continue
        lines += [{"n": n, "file": p, "ws": s} for s in sentences(ws[p])]
    if not lines:
        print("NO_TALKING found, cut without sound"); return free_silent(a, rec, style, order, info)
    kept, dropped = drop_repeats(lines); at = {id(l): i for i, l in enumerate(lines)}
    snd = {p: sound(p) for p in {l["file"] for l in kept}}
    spans = []   # neighbours in the same clip stay one stretch, so nothing is cut that does not need to be
    for l in kept:
        b, e = l["ws"][0]["a"], l["ws"][-1]["b"]
        if spans and spans[-1]["file"] == l["file"] and at[id(l)] == spans[-1]["last"] + 1: spans[-1].update(e=e, last=at[id(l)])
        else: spans.append({"file": l["file"], "n": l["n"], "b": b, "e": e, "first": at[id(l)], "last": at[id(l)]})
    audio, parts, zoom = [], [], False
    for sp in spans:
        for b, e in pieces(snd[sp["file"]], sp["b"], sp["e"], st, ws[sp["file"]]):
            n = max(3, round((e - b) * 30)); audio.append(voice_piece(snd[sp["file"]], b, n))
            parts.append(({"file": sp["file"], "start": round(b, 3), "hdr": None, "line": sp["last"]}, n / 30, st["punch"] if zoom else 1.0)); zoom = not zoom
    used = []
    for n, p, i in cutaways:   # a clip with no talking covers part of what she says around the moment she filmed it
        fit = [k for k, (c, d, _) in enumerate(parts) if "line" in c and d >= 1.6 and k > 0]
        if not fit: break
        k = min(fit, key=lambda k: (abs(parts[k][0]["line"] - i), -parts[k][1])); c, d, z = parts[k]
        fr = round(d * 30); cover = min(fr, 48) if fr - 48 >= 15 else fr
        w = pick([p], cover / 30)
        if not w: continue
        rest = fr - cover; new = [(w[0], cover / 30, 1.0)]
        if rest: new = [(dict(c, start=c["start"]), rest / 30, z)] + new
        parts[k:k + 1] = new; used.append(n)
    cut, total = build(a, parts, audio, st); pause = longest_pause(sound(cut))
    text = lambda l: " ".join(w["w"] for w in l["ws"])
    want = [n for l in kept for n in norm(text(l))]; heard = [n for w in transcribe([cut], os.path.join(a.out, "check.json"))[cut] for n in norm(w["w"])]
    ratio = difflib.SequenceMatcher(None, want, heard, autojunk=False).ratio()
    for l in kept: print(f"  keep S{l['n']:02d}: {text(l)}")
    for l in dropped: print(f"  dropped repeat S{l['n']:02d}: {text(l)}")
    print(f"words kept {ratio:.0%}, longest pause {pause:.2f} s, cutaways {used}")
    for sp, runs in zip(spans, stretches([(sp["file"], sp["b"], sp["e"]) for sp in spans], snd, a.out)):   # false starts the whole-file pass skipped
        mine = " ".join(text(l) for l in kept if l["file"] == sp["file"] and sp["first"] <= at[id(l)] <= sp["last"])
        for r in last_tries(mine, runs)[1]: print(f"  check: maybe a false start, S{sp['n']:02d} {r['a']:.1f}-{r['b']:.1f} s: {' '.join(r['t']) or '(noise)'}")
    more = strays(audio) + ([f"only {ratio:.0%} of the kept words heard"] if ratio < 0.9 else []) + ([f"a {pause:.2f} s pause"] if pause > 0.22 else [])
    left = [n for n, _, _ in cutaways if n not in used]
    if left: print("  check: clips not used", left)
    finish(a, {"id": rec["id"], "length": round(total, 2), "missing": [], "kept": [text(l) for l in kept], "dropped": [text(l) for l in dropped], "cutaways": used}, cut, total, len(parts), False, more)


def free_silent(a, rec, style, order, info):
    length = a.length or rec.get("length") or style["quick"]["length"]; shot = 1.5
    with ThreadPoolExecutor(4) as ex:
        m = dict(zip((p for _, p in order), ex.map(lambda x: measure(x[1]), order)))
    k = max(1, round(length / shot)); need = round(length / k * 30) / 30
    pool = [sorted((dict(w, n=n, hdr=info[p]["hdr"]) for w in windows(p, info[p], m[p], need)), key=lambda w: -w["score"]) for n, p in order if info[p]["dur"] > need + 0.1]
    got = []
    def take(ws):
        w = next((w for w in ws if all(w["n"] != g["n"] or abs(w["start"] - g["start"]) >= need + 0.3 for g in got)), None)
        if w: got.append(w)
        return w
    for ws in sorted(pool, key=lambda ws: -ws[0]["score"])[:k]: take(ws)      # every clip gets a moment first
    every = sorted((w for ws in pool for w in ws), key=lambda w: -w["score"])
    while len(got) < k and take(every): pass
    if not got: print("TOO_SHORT_SHOTS every clip is under", round(need, 1), "s"); sys.exit(2)
    got.sort(key=lambda w: (w["n"], w["start"]))
    parts = [os.path.join(a.out, f"part{i:03d}.mp4") for i in range(len(got))]
    with ThreadPoolExecutor(2) as ex: list(ex.map(lambda x: render(x[0], need, x[1], a.preset), zip(got, parts)))
    cut = os.path.join(a.out, "cut.mp4"); join(parts, cut)
    for w in got: print(f"S{w['n']:02d} from {w['start']} s (light {w['light']}, motion {w['motion']})" + ("  DARK" if w["light"] < 60 else ""))
    if len(got) < k: print(f"  check: only {len(got)} good moments, {need * len(got):.1f} s instead of {length} s")
    finish(a, {"id": rec["id"], "length": round(need * len(got), 2), "missing": [], "shots": [dict(w, file=os.path.basename(w["file"])) for w in got]}, cut, need * len(got), len(got), True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("list"); ap.add_argument("takes"); ap.add_argument("out")
    ap.add_argument("--length", type=float); ap.add_argument("--preset", default="veryfast"); ap.add_argument("--allow-missing", action="store_true")
    a = ap.parse_args(); rec = json.load(open(a.list)); os.makedirs(a.out, exist_ok=True)
    who = (rec.get("by") or "grace").lower()
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "styles", re.sub(r"[^a-z]", "", who) + ".json")
    style = json.load(open(f if os.path.exists(f) else os.path.join(os.path.dirname(f), "grace.json")))
    (quick if rec["type"] == "quick" else free if rec["type"] == "free" else talk)(a, rec, style)
