"""HofR version of Suit walk 8s V1 (Ralph 2026-12-18: "the 8-second video to House of Ramo").
Same approved cut; only a hook card on 0-3 s in the style Ralph picked on 2026-12-17 for the suit twin HofR:
TikTok Sans 600, 38 px, white, no outline, soft shadow, low, over the trousers (his head rises into y 300-500 as he walks closer). No captions. AI finish already in V1."""
import subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC = "ralph/suit-walk/cut/suit_walk_v1.mp4"
OUT = "ralph/suit-walk/hofr/suit_walk_v1_hofr.mp4"
HOOK = ["Walk in like", "you own the room"]
img = Image.new("RGBA", (1080, 1920)); d = ImageDraw.Draw(img)
sh = Image.new("RGBA", (1080, 1920)); sd = ImageDraw.Draw(sh)
f = ImageFont.truetype("ralph/twin-shorts/fonts/TikTokSans-600.ttf", 38)
y = 1190; boxes = []
for t in HOOK:
    w = d.textlength(t, font=f); x = (1080 - w) / 2
    sd.text((x + 2, y + 3), t, font=f, fill=(0, 0, 0, 150)); d.text((x, y), t, font=f, fill=(255, 255, 255))
    boxes.append((x - 8, y - 8, x + w + 8, y + 52)); y += 50
sh = sh.filter(ImageFilter.GaussianBlur(3)); sh.alpha_composite(img); img = sh
img.save("ralph/suit-walk/hofr/hook.png")
bx = [int(min(b[0] for b in boxes)), int(min(b[1] for b in boxes)), int(max(b[2] for b in boxes)), int(max(b[3] for b in boxes))]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-i", "ralph/suit-walk/hofr/hook.png", "-filter_complex",
                "[0:v][1:v]overlay=0:0:enable='lt(t,3)'[o]", "-map", "[o]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "17", "-threads", "4", "-c:a", "copy", "-movflags", "+faststart", OUT], check=True)
print("HOOK BOX", f"{bx[0]},{bx[1]},{bx[2]-bx[0]},{bx[3]-bx[1]}")
