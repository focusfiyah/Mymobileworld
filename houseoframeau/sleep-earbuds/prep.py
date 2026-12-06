"""Prep the laptop clips (2026-12-06): pick the usable window(s) of each clip from whisper word times, TAAFT clips brightened
(TAAFT brain note recipe) + lanczos 1080x1920, all to 24 fps, own audio kept for STS. -> clips/<shot>.mp4
Windows: A1 drops "Storny" + the tee logo frames (0-1 s); A4 ends before the wrist strap (5.5 s+); A6 drops the repeated first line;
B6 drops the repeated "and one for you" (jump cut, small punch-in on the last piece); B4 keeps the hand-to-ear before the line."""
import subprocess, sys, os
TAAFT = {"A1", "A6", "B1", "B6"}
BRIGHT = "eq=gamma=1.18:brightness=0.03:contrast=1.03,curves=master='0/0 0.5/0.56 1/1'"
WIN = {"A1": [(2.82, 5.42), (5.92, 8.00)], "A3": [(0.80, 6.60)], "A4": [(0.0, 1.62), (2.42, 4.55)],
       "A6": [(2.90, 4.92), (5.20, 7.78)], "B1": [(0.85, 4.16), (4.68, 6.14)], "B3": [(0.0, 5.60)],
       "B4": [(1.55, 2.85), (3.78, 7.32)], "B6": [(0.0, 1.56), (1.92, 3.30), (5.16, 7.72)]}
PUNCH = {("B6", 2): 1.08}
FAST = {("B4", 0): 2.0}   # B4 hand-to-ear beat before the line, 2x (never slower than 1x), voice muted there
os.makedirs("clips", exist_ok=True)
for s in (sys.argv[1:] or WIN):
    src = next(p for p in (f"laptop_out/{s}_v2.mp4", f"laptop_out/{s}.mp4") if os.path.exists(p))
    fl, n = [], len(WIN[s])
    for j, (a, b) in enumerate(WIN[s]):
        vf = (BRIGHT + "," if s in TAAFT else "") + "scale=1080:1920:flags=lanczos,setsar=1"
        z = PUNCH.get((s, j))
        if z: vf += f",scale={int(1080*z)//2*2}:{int(1920*z)//2*2},crop=1080:1920,setsar=1"
        k = FAST.get((s, j), 1)
        aud = (f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=44100,volume=0,atrim=0:{(b-a)/k:.4f}[a{j}]" if k != 1
               else f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=44100[a{j}]")
        fl.append(f"[0:v]trim={a}:{b},setpts=(PTS-STARTPTS)/{k},{vf},fps=24[v{j}];" + aud)
    g = ";".join(fl) + ";" + "".join(f"[v{j}][a{j}]" for j in range(n)) + f"concat=n={n}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", g, "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "16", "-threads", "4", "-c:a", "pcm_s16le", f"clips/{s}.mkv"], check=True)
    print(s, src)
