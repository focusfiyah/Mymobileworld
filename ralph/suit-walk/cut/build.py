"""Suit walk 8 s cut: B1 walk, B2 turn (trimmed past the orange-shirt start), B3 button. Silent, music only.
Cuts land on the beat of Mixkit "Deep Urban" (about 126 BPM, music starts on the beat at 15.274 s, beats from librosa).
run from the job folder: python3 cut/build.py [B3_START]"""
import subprocess, sys
B3S = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
SEG = [("clips/B1.mp4", 2.00, 3.390), ("clips/B2.mp4", 3.95, 2.415), ("clips/B3.mp4", B3S, 2.415)]  # cuts on librosa beats (123 BPM)
inp, f = [], []
for i, (c, s, d) in enumerate(SEG):
    inp += ["-ss", str(s), "-t", str(d), "-i", c]
    f.append(f"[{i}:v]scale=1080:1920,setsar=1,fps=30,eq=saturation=0.97[v{i}]")
n = len(SEG)
inp += ["-ss", "15.274", "-t", "8.22", "-i", "music/deep_urban_623.mp3"]
f.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]")
f.append(f"[{n}:a]afade=t=out:st=7.7:d=0.5,loudnorm=I=-14:TP=-2,alimiter=limit=0.79:level=false[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(f), "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                "-shortest", "cut/cut_v1_raw.mp4"], check=True)
subprocess.run(["bash", "../../.claude/skills/ugc-product-ad/scripts/ai_finish.sh", "cut/cut_v1_raw.mp4", "cut/suit_walk_v1.mp4"], check=True)
print("CUT_OK cut/suit_walk_v1.mp4")
