"""Cut one LoozeCannon LIVE moment into a 1080x1920 HofR clip for the TikTok clipping challenge (Dec 2-9 2026).

  python3 cut.py SRC START END "HOOK TEXT" OUT.mp4 [--cta "Your turn: tap Go LIVE"]

Hook text (HofR keeps on-screen hook text, no captions) sits whole from frame 0 in the safe zone box
60,380,960x300 and stays the whole clip. The last 3 s add the CTA box 60,1060,960x200 pointing viewers to the
challenge's "Go LIVE" link (the link pays per 1K taps). Fast review render: veryfast, all cores.
"""
import argparse, subprocess, textwrap, os, tempfile
from PIL import Image, ImageDraw, ImageFont
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"

def card(text, w, h, size, path):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT, size)
    lines = textwrap.wrap(text, 22)
    while size > 40 and (len(lines) * size * 1.15 > h or max(d.textlength(l, font=f) for l in lines) > w - 20):
        size -= 4; f = ImageFont.truetype(FONT, size)
    y = (h - len(lines) * size * 1.15) / 2
    for l in lines:
        x = (w - d.textlength(l, font=f)) / 2
        d.text((x, y), l, font=f, fill="white", stroke_width=max(4, size // 12), stroke_fill="black")
        y += size * 1.15
    im.save(path)

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("start", type=float); ap.add_argument("end", type=float)
ap.add_argument("hook"); ap.add_argument("out"); ap.add_argument("--cta", default="Your turn: tap Go LIVE")
a = ap.parse_args()
dur = a.end - a.start
tmp = tempfile.mkdtemp()
card(a.hook, 960, 300, 84, f"{tmp}/hook.png"); card(a.cta, 960, 200, 76, f"{tmp}/cta.png")
vf = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v];"
      f"[v][1:v]overlay=60:380[h];[h][2:v]overlay=60:1060:enable='gte(t,{max(0, dur-3):.2f})'[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(a.start), "-t", f"{dur:.2f}", "-i", a.src,
                "-i", f"{tmp}/hook.png", "-i", f"{tmp}/cta.png", "-filter_complex", vf, "-map", "[o]", "-map", "0:a?",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-threads", "0", "-r", "30",
                "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-movflags", "+faststart", a.out],
               check=True)
print("CUT_OK", a.out, f"{dur:.1f}s")
