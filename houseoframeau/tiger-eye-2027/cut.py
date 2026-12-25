"""Cut a Tiger Eye video from STS'd Flow clips. python3 cut.py A|B  -> cuts/<V>.mp4 (+ hook box printed for hook_check)
Per shot: word times from whisper on sts/<shot>.mp3; pauses > 0.3 s cut to 0.15 s; whole video then 1.1x (pace rule);
hook text + Fluent 3D emoji on screen 0-3 s (HofR keeps hook text, no captions); loudnorm -16; ai_finish last."""
import json, subprocess, sys, os, pathlib
from PIL import Image, ImageDraw, ImageFont
V = sys.argv[1]; R = pathlib.Path(".")
SHOTS = {"A": ["A1", "A2", "A3", "A4", "A5"], "B": ["B1", "B2", "B3", "B4", "B5", "B6"]}[V]
if len(sys.argv) > 2: SHOTS = sys.argv[2].split(",")
HOOK = {"A": ("your 2027 abundance era", "starts here", "sparkles.png"), "B": ("the gift that says", "“this is your year”", "gift.png")}[V]
CROP = {}   # B6 crop dropped 2026-12-05: B6_v2 has no cart sticker
TRANS = "/home/user/Mymobileworld/.claude/skills/transcribe/scripts/transcribe.py"
def run(*a): subprocess.run(a, check=True)
def src(s):
    for v in ("_v4", "_v3", "_v2", ""):
        p = R / "raw" / f"{s}{v}.mp4"
        if p.exists(): return p
def words(s):
    o = R / "work" / f"w_{s}"
    if not (o / "transcript_words.json").exists():
        subprocess.run(["python3", TRANS, str(R / "sts" / f"{s}.mp3"), "--out", str(o)], capture_output=True)
    return [w for w in json.load(open(o / "transcript_words.json"))["words"] if w.get("type", "word") == "word"]
os.makedirs("work", exist_ok=True); os.makedirs("cuts", exist_ok=True)
parts = []
import re
def speech(s):
    """speech spans from silence in the STS audio: pauses > 0.3 s become 0.15 s"""
    f = str(R / "sts" / f"{s}.mp3")
    T = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    e = subprocess.run(["ffmpeg", "-i", f, "-af", "silencedetect=n=-32dB:d=0.3", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", e)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
    sil = list(zip(st, en + [T] * (len(st) - len(en))))
    spans, cur = [], 0.0
    for a, b in sil:
        if a <= 0.05: cur = max(0, b - 0.06); continue
        spans.append([cur, a + 0.075]); cur = b - 0.075
    if cur < T - 0.1: spans.append([cur, T])
    if sil and sil[-1][1] >= T - 0.05: spans[-1][1] = min(spans[-1][1], sil[-1][0] + 0.12)
    return [x for x in spans if x[1] - x[0] > 0.1]
FPS = 24   # Flow clips are 24 fps; spans snap to whole frames so picture and voice stay the same length
# Speech spans: Silero VAD on the STS voice (vad_spans.py -> work/vad.json); gaps between spans become ~80 ms (2026-12-05, Ralph: "no awkward pauses")
VAD = json.load(open(R / "work" / "vad.json"))
# Picture starts later than the voice on these shots; the gap is filled by the end of the shot before (an L-cut), lips stay synced
VSTART = {"B6": 1.125}   # B6_v2 0.5-1.0 s: hands lift the strand over his head (Ralph 2026-12-05)
# Camera action on video A (Ralph 2026-12-05: "zoom in a little bit ... camera action"): (zoom at shot start, zoom at shot end, y focus 0-1)
ZOOM = {"A1": (1.00, 1.10, .40), "A2": (1.10, 1.02, .35), "A3": (1.02, 1.14, .45), "A4": (1.12, 1.04, .35), "A5": (1.00, 1.10, .40)}
pieces = []
for s in SHOTS:
    sp = [[round(x * FPS) / FPS, round(y * FPS) / FPS] for x, y in VAD[s]]
    v0 = VSTART.get(s, 0); sp = [x for x in sp if x[1] > v0 + 0.1]
    for j, (a, b) in enumerate(sp):
        va = max(a, v0)
        if va > a and pieces: pieces[-1]["vext"] = va - a   # previous shot's picture runs on under the first words
        pieces.append({"s": s, "a": a, "b": b, "va": va, "vext": 0})
ins, fl, idx = [], [], {}
for s in SHOTS:
    idx[s] = len(ins) // 2; ins += ["-i", str(src(s)), "-i", str(src(s) if os.environ.get("REFAUDIO") else R / "sts" / f"{s}.mp3")]
for s in SHOTS:
    ps = [p for p in pieces if p["s"] == s]; k = idx[s]; m = len(ps)
    fl.append(f"[{k}:v]split={m}" + "".join(f"[sv{k}_{j}]" for j in range(m)) + f";[{k+1}:a]asplit={m}" + "".join(f"[sa{k}_{j}]" for j in range(m)))
    tot = sum(p["b"] + p["vext"] - p["va"] for p in ps); done = 0.0
    for j, p in enumerate(ps):
        n = pieces.index(p); vb = p["b"] + p["vext"]; dur = vb - p["va"]
        vf = CROP.get(s, "scale=1080:1920,setsar=1")
        if s in ZOOM:
            z0, z1, fy = ZOOM[s]; za = z0 + (z1 - z0) * done / tot; zb = z0 + (z1 - z0) * (done + dur) / tot; nf = max(1, round(dur * FPS))
            T = f"(t/{dur:.4f})"   # 0..1 across this piece (after setpts reset)
            Z = f"({za:.4f}+({zb - za:.4f})*{T})"
            vf += (f",scale=w='2*trunc(540*{Z})':h='2*trunc(960*{Z})':eval=frame:flags=bicubic,"
                   f"crop=1080:1920:'(iw-1080)/2':'(ih-1920)*{fy}',setsar=1")
        done += dur
        fl.append(f"[sv{k}_{j}]trim=start={p['va']:.5f}:end={vb:.5f},setpts=PTS-STARTPTS,{vf},fps={FPS}[v{n}];"
                  f"[sa{k}_{j}]atrim=start={p['a']:.5f}:end={p['b']:.5f},asetpts=PTS-STARTPTS,aresample=48000,apad,atrim=end={p['b'] - p['a']:.5f}[a{n}]")
n = len(pieces)
graph = ";".join(fl) + ";" + "".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v];" + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[a]"   # separate so an L-cut can move picture between pieces
joined = R / "work" / (f"{V}_ref.mkv" if os.environ.get("REFAUDIO") else f"{V}_joined.mkv")
run("ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast",
    "-crf", "16", "-c:a", "pcm_s16le", "-ac", "2", str(joined))
if os.environ.get("REFAUDIO"): sys.exit(0)   # sync test: same cut with the clips' own audio
# hook card: classic white text, black outline, on the chest between the beard and the pendant (y ~980), inside the safe zone
img = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(img)
f = ImageFont.truetype("/home/user/Mymobileworld/ralph/twin-shorts/fonts/Figtree-800.ttf", 70)
y = 980; boxes = []
for i, t in enumerate(HOOK[:2]):
    ew = 84 if i == 1 else 0; tw = d.textlength(t, font=f); W = tw + ew; x = (1080 - W) / 2
    d.text((x, y), t, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
    if ew:
        e = Image.open(R / "overlay" / HOOK[2]).convert("RGBA").resize((72, 72), Image.LANCZOS); img.alpha_composite(e, (int(x + tw + 12), int(y + 4)))
    boxes.append((x - 8, y - 8, x + W + 8, y + 90)); y += 92
img.save(R / "work" / f"hook_{V}.png")
bx = [int(min(b[0] for b in boxes)), int(min(b[1] for b in boxes)), int(max(b[2] for b in boxes)), int(max(b[3] for b in boxes))]
SP = float(os.environ.get("SPEED", "1.1"))   # pace rule 1.1x; target 170-200 wpm
pre = R / "work" / f"{V}_pre.mp4"
run("ffmpeg", "-v", "error", "-y", "-i", str(joined), "-i", str(R / "work" / f"hook_{V}.png"), "-filter_complex",
    f"[0:v]setpts=PTS/{SP}[v];[v][1:v]overlay=0:0:enable='lt(t,3)'[o];[0:a]atempo={SP},loudnorm=I=-14:TP=-1.0:LRA=11[a]",
    "-map", "[o]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(pre))
run("bash", "/home/user/Mymobileworld/.claude/skills/ugc-product-ad/scripts/ai_finish.sh", str(pre), f"cuts/{V}.mp4")
print("CUT", V, "hook box", f"{bx[0]},{bx[1]},{bx[2]-bx[0]},{bx[3]-bx[1]}")
