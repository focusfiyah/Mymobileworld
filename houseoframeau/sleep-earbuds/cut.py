"""Cut a Sleep Earbuds video (HofR). python3 cut.py A|B -> cuts/<V>.mp4 (prints the hook box for hook_check --white).
Twin shots: clips/<s>.mkv (prep.py) + voice/<s>.mp3 (STS, same timing); voice muted outside first word-0.1 .. last word+0.12,
picture trimmed to first word-0.12 .. last word+TAIL. Real phone shots: real/<s>.mp4 under the TTS line.
Whole video 1.1x (pace rule), hook text (white, black outline, Fluent 3D emoji) 0-3 s, loudnorm -14, ai_finish last."""
import json, subprocess, sys, os, pathlib
from PIL import Image, ImageDraw, ImageFont
V = sys.argv[1]; R = pathlib.Path(".")
SHOTS = [f"{V}{i}" for i in range(1, 7)]
HOOK = {"A": ("stop sleeping in", "big earbuds", "sleeping_face_3d.png"),
        "B": ("don't gift big earbuds", "this Christmas", "wrapped_gift_3d.png")}[V]
REAL = {"A2", "A5", "B2", "B5"}
TAIL = {"A3": 0.12, "B3": 0.2, "A4": 0.25, "B4": 0.15}
KEEP_HEAD = set()   # B4 hand-to-ear beat dropped 2026-12-06: 1.2 s with no voice and no bud visible
import re
TR = "/tmp/claude-0/s/983977340669/scratchpad/tw.py"
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
def words(s):
    j = R / "work" / f"w_{s}.json"
    if not j.exists() or j.stat().st_mtime < (R / "voice" / f"{s}.mp3").stat().st_mtime:
        w = R / "work" / f"{s}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(R / "voice" / f"{s}.mp3"), "-ac", "1", "-ar", "16000", str(w)], check=True)
        code = ("import sys,json,soundfile as sf\nfrom faster_whisper import WhisperModel\nm=WhisperModel('small',device='cpu',compute_type='int8')\n"
                "a,_=sf.read(sys.argv[1],dtype='float32');s,_=m.transcribe(a,word_timestamps=True,language='en')\n"
                "json.dump([[x.word.strip(),x.start,x.end] for g in s for x in g.words],open(sys.argv[2],'w'))")
        subprocess.run(["python3", "-I", "-c", code, str(w), str(j)], check=True, capture_output=True)
    return json.load(open(j))
os.makedirs("work", exist_ok=True); os.makedirs("cuts", exist_ok=True)
def bounds(f):
    e = subprocess.run(["ffmpeg", "-i", str(f), "-af", "silencedetect=n=-35dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = list(map(float, re.findall(r"silence_start: ([\d.]+)", e))); en = list(map(float, re.findall(r"silence_end: ([\d.]+)", e))); T = dur(f)
    ws = en[0] if st and st[0] < 0.02 and en else 0.0
    we = st[-1] if st and (len(en) < len(st) or en[-1] > T - 0.05) else T
    return ws, we
def pauses(f, a0, a1):
    """silences over 0.3 s inside the voice between a0 and a1 (local times)"""
    e = subprocess.run(["ffmpeg", "-i", str(f), "-af", "silencedetect=n=-35dB:d=0.3", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = list(map(float, re.findall(r"silence_start: ([\d.]+)", e))); en = list(map(float, re.findall(r"silence_end: ([\d.]+)", e)))
    return [(x, y) for x, y in zip(st, en) if x > a0 + 0.05 and y < a1 - 0.05]
ins, fl, k = [], [], 0
for i, s in enumerate(SHOTS):
    w = words(s); vo = R / "voice" / f"{s}.mp3"; ws, we = bounds(vo)   # measured voice start/end (whisper times drift at the edges)
    if s in REAL:
        pic = R / "real" / f"{s}.mp4"; a0, a1 = max(0, ws - 0.08), we + 0.18; off = -a0   # picture starts at 0 under the voice
        assert dur(pic) >= a1 - a0 - 0.05, (s, dur(pic), a1 - a0)
        vf = "scale=1080:1920,setsar=1,fps=24"
    else:
        pic = R / "clips" / f"{s}.mkv"; a0 = 0.0 if s in KEEP_HEAD else max(0, ws - 0.12); a1 = min(dur(pic), we + TAIL.get(s, 0.15)); off = 0.0
        vf = "setsar=1,fps=24"
    # speech pieces: every pause over 0.3 s inside the line becomes 0.15 s (0.075 kept each side), picture and voice cut together
    pieces, cur = [], a0
    for x, y in pauses(vo, max(a0, ws), min(a1, we)):
        pieces.append((cur, x + 0.075)); cur = y - 0.075
    pieces.append((cur, a1))
    ins += ["-i", str(pic), "-i", str(vo)]
    for (p0, p1) in pieces:
        L = p1 - p0; v0 = p0 + off
        g0, g1 = ws - 0.1 - p0, we + 0.12 - p0
        fl.append(f"[{2*i}:v]trim={v0:.4f}:{v0+L:.4f},setpts=PTS-STARTPTS,{vf}[v{k}];"
                  f"[{2*i+1}:a]atrim={p0:.4f}:{p1:.4f},asetpts=PTS-STARTPTS,aresample=48000,volume=enable='lt(t,{g0:.3f})+gt(t,{g1:.3f})':volume=0,"
                  f"apad,atrim=0:{L:.4f}[a{k}]")
        k += 1
    print(s, f"{a1-a0:.2f}s", len(pieces), "pieces", " ".join(x[0] for x in w))
n = k
g = ";".join(fl) + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
joined = R / "work" / f"{V}_joined.mkv"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", g, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "16", "-threads", "4", "-c:a", "pcm_s16le", "-ac", "2", str(joined)], check=True)
img = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(img)
f = ImageFont.truetype("/home/user/Mymobileworld/ralph/twin-shorts/fonts/Figtree-800.ttf", 76)
y = 1040; boxes = []
for i, t in enumerate(HOOK[:2]):
    ew = 90 if i == 1 else 0; tw = d.textlength(t, font=f); W = tw + ew; x = (1080 - W) / 2
    d.text((x, y), t, font=f, fill=(255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0))
    if ew:
        e = Image.open(R / "overlay" / HOOK[2]).convert("RGBA").resize((78, 78), Image.LANCZOS); img.alpha_composite(e, (int(x + tw + 12), int(y + 6)))
    boxes.append((x - 10, y - 10, x + W + 10, y + 98)); y += 98
img.save(R / "work" / f"hook_{V}.png")
bx = [int(min(b[0] for b in boxes)), int(min(b[1] for b in boxes)), int(max(b[2] for b in boxes)), int(max(b[3] for b in boxes))]
SP = 1.1; pre = R / "work" / f"{V}_pre.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(joined), "-i", str(R / "work" / f"hook_{V}.png"), "-filter_complex",
                f"[0:v]setpts=PTS/{SP}[v];[v][1:v]overlay=0:0:enable='lt(t,3)'[o];[0:a]atempo={SP},loudnorm=I=-14:TP=-1.0:LRA=11[a]",
                "-map", "[o]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-threads", "4", "-c:a", "aac", "-b:a", "192k",
                "-ar", "48000", str(pre)], check=True)
subprocess.run(["bash", "/home/user/Mymobileworld/.claude/skills/ugc-product-ad/scripts/ai_finish.sh", str(pre), f"cuts/{V}.mp4"], check=True)
print("CUT", V, f"{dur(f'cuts/{V}.mp4'):.2f}s", "hook box", f"{bx[0]},{bx[1]},{bx[2]-bx[0]},{bx[3]-bx[1]}")
