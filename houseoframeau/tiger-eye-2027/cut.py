"""Cut a Tiger Eye video from STS'd Flow clips. python3 cut.py A|B  -> cuts/<V>.mp4 (+ hook box printed for hook_check)
Per shot: word times from whisper on sts/<shot>.mp3; pauses > 0.3 s cut to 0.15 s; whole video then 1.1x (pace rule);
hook text + Fluent 3D emoji on screen 0-3 s (HofR keeps hook text, no captions); loudnorm -16; ai_finish last."""
import json, subprocess, sys, os, pathlib
from PIL import Image, ImageDraw, ImageFont
V = sys.argv[1]; R = pathlib.Path(".")
SHOTS = {"A": ["A1", "A2", "A3", "A4", "A5"], "B": ["B1", "B2", "B3", "B4", "B5", "B6"]}[V]
if len(sys.argv) > 2: SHOTS = sys.argv[2].split(",")
HOOK = {"A": ("your 2027 abundance era", "starts here", "sparkles.png"), "B": ("the gift that says", "“this is your year”", "gift.png")}[V]
CROP = {"B6": "crop=1080:1700:0:0,scale=1080:1920:flags=lanczos,setsar=1"}   # cart sticker at the bottom (1.13x, under 1.2x)
TRANS = "/home/user/Mymobileworld/.claude/skills/transcribe/scripts/transcribe.py"
def run(*a): subprocess.run(a, check=True)
def src(s): v2 = R / "raw" / f"{s}_v2.mp4"; return v2 if v2.exists() else R / "raw" / f"{s}.mp4"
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
for s in SHOTS:
    spans = speech(s)
    for i, (a, b) in enumerate(spans):
        p = R / "work" / f"{s}_{i}.mkv"; vf = CROP.get(s, "scale=1080:1920,setsar=1")
        run("ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(src(s)), "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}",
            "-i", str(R / "sts" / f"{s}.mp3"), "-map", "0:v", "-map", "1:a", "-vf", vf + ",fps=30", "-c:v", "libx264", "-preset", "veryfast",
            "-crf", "16", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2", str(p))
        parts.append(p)
lst = R / "work" / f"{V}_list.txt"; lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
joined = R / "work" / f"{V}_joined.mkv"
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined))
# hook card: one white pill per line, dark text, top of the 9:16 safe zone (y>=360); emoji (<=1.2x of 256 source) after line 2
img = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(img)
f = ImageFont.truetype("/home/user/Mymobileworld/ralph/twin-shorts/fonts/Figtree-800.ttf", 62)
y = 364; boxes = []
for i, t in enumerate(HOOK[:2]):
    ew = 84 if i == 1 else 0; tw = d.textlength(t, font=f); W = tw + ew + 48; x = (1080 - W) / 2
    d.rounded_rectangle((x, y, x + W, y + 86), radius=22, fill=(255, 255, 255, 245))
    d.text((x + 24, y + 9), t, font=f, fill=(18, 18, 18))
    if ew:
        e = Image.open(R / "overlay" / HOOK[2]).convert("RGBA").resize((72, 72), Image.LANCZOS); img.alpha_composite(e, (int(x + 24 + tw + 8), int(y + 7)))
    boxes.append((x, y, x + W, y + 86)); y += 96
img.save(R / "work" / f"hook_{V}.png")
bx = [int(min(b[0] for b in boxes)), int(min(b[1] for b in boxes)), int(max(b[2] for b in boxes)), int(max(b[3] for b in boxes))]
SP = float(os.environ.get("SPEED", "1.1"))   # pace rule 1.1x; target 170-200 wpm
pre = R / "work" / f"{V}_pre.mp4"
run("ffmpeg", "-v", "error", "-y", "-i", str(joined), "-i", str(R / "work" / f"hook_{V}.png"), "-filter_complex",
    f"[0:v]setpts=PTS/{SP}[v];[v][1:v]overlay=0:0:enable='lt(t,3)'[o];[0:a]atempo={SP},loudnorm=I=-16:TP=-1.5:LRA=11[a]",
    "-map", "[o]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(pre))
run("bash", "/home/user/Mymobileworld/.claude/skills/ugc-product-ad/scripts/ai_finish.sh", str(pre), f"cuts/{V}.mp4")
print("CUT", V, "hook box", f"{bx[0]},{bx[1]},{bx[2]-bx[0]},{bx[3]-bx[1]}")
