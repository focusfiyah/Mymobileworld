"""HofR version of Suit twin V1 (Ralph 2026-12-17: "Just add a hook text to the House of Ramo version. The cut is fine.").
Same approved cut; only a hook card on 0-3 s, white Figtree 800 with black outline, above his head, inside the safe zone.
No captions (HofR rule). V1 already carries the AI finish, so it is not applied twice."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
SRC = "ralph/suit-twin/cut/suit_twin_v1_final.mp4"
OUT = "ralph/suit-twin/hofr/suit_twin_v1_hofr.mp4"
HOOK = ["One suit,", "three different nights"]
img = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(img)
f = ImageFont.truetype("ralph/twin-shorts/fonts/Figtree-800.ttf", 74)
y = 390; boxes = []
for t in HOOK:
    w = d.textlength(t, font=f); x = (1080 - w) / 2
    d.text((x, y), t, font=f, fill=(255, 255, 255), stroke_width=7, stroke_fill=(0, 0, 0))
    boxes.append((x - 8, y - 8, x + w + 8, y + 96)); y += 96
img.save("ralph/suit-twin/hofr/hook.png")
bx = [int(min(b[0] for b in boxes)), int(min(b[1] for b in boxes)), int(max(b[2] for b in boxes)), int(max(b[3] for b in boxes))]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", "ralph/suit-twin/hofr/hook.png", "-filter_complex",
                "[0:v][1:v]overlay=0:0:enable='lt(t,3)'[o]", "-map", "[o]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "17", "-threads", "4", "-c:a", "copy", "-movflags", "+faststart", OUT], check=True)
print("HOOK BOX", f"{bx[0]},{bx[1]},{bx[2]-bx[0]},{bx[3]-bx[1]}")
