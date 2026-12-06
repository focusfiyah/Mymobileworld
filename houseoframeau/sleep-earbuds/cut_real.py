"""Cut Ralph's 4 phone shots from raw/ralph_orig.mp4 (822x1920 after rotation, 29.75 fps). Run: python3 cut_real.py [ID ...]"""
import subprocess, sys
G = "eq=gamma=1.12:brightness=0.02:contrast=1.04:saturation=0.96,colorbalance=rs=0.03:gs=-0.02:bs=-0.01:rm=0.02:gm=-0.02"
# id: (start, dur, crop w, x, y)  crop keeps 9:16
CUTS = {"A2": (9.3, 4.6, 822, 0, 200),      # lid flips open, all 4 buds
        "A5": (39.3, 4.6, 700, 10, 420),    # battery number 78 lit, tighter
        "B2": (27.3, 4.4, 660, 60, 500),     # second opening, lower framing
        "B5": (18.6, 3.4, 822, 0, 120)}     # closed case alone on the blanket
for k in (sys.argv[1:] or CUTS):
    s, d, w, x, y = CUTS[k]; h = round(w * 16 / 9)
    vf = f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,{G},fps=30,format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s),"-t",str(d),"-i","raw/ralph_orig.mp4","-vf",vf,"-an","-c:v","libx264","-preset","veryfast","-crf","17","-threads","4",f"real/{k}.mp4"], check=True)
    print("CUT", k, s, d, f"{1080/w:.2f}x")
