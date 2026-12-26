"""C Ronaldo Size 5 Football (Grace edit, 2026-12-26): hard cuts of Grace's real footage, silent, $0.
Sources orig/IMG_0177.MOV (45 s) and IMG_0178.MOV (34 s): hevc 1920x1080 rot -90 = 1080x1920 portrait.
Features: RONALDO hexagon, Ronaldo signature, R7 logo, gold graphic panels, 'Flight' script, valve, black textured shell.
Run: python3 cut.py d1 [preset]"""
import subprocess, sys, json, os
PLANS = {"d1": {"segs": [
  ("0177", 2.2, 4.2),    # RONALDO hexagon
  ("0178", 8.0, 9.6),    # RONALDO hex, hand
  ("0177", 8.0, 9.6),    # Ronaldo signature on panel
  ("0177", 15.0, 16.6),  # R7 logo
  ("0178", 0.1, 2.6),    # gold graphic + valve close-up
  ("0177", 36.9, 38.2),  # gold print texture close
  ("0178", 22.2, 23.8),  # R7 + signatures
  ("0178", 17.0, 18.6),  # Ronaldo script
  ("0178", 20.0, 21.6),  # whole ball
]}}
def render(tag, preset="medium"):
    segs = PLANS[tag]["segs"]; ins = []; f = ""
    for i, (s, a, b) in enumerate(segs):
        ins += ["-ss", str(a), "-t", str(round(b - a, 3)), "-i", f"orig/IMG_{s}.MOV"]
        f += f"[{i}:v]setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[v{i}];"
    f += "".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[out]"
    out = f"out/ronaldo_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset",preset,
                    "-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out], check=True)
    durs = [b - a for _, a, b in segs]
    json.dump({"segs": [[0, round(d, 3)] for d in durs], "src": segs, "expected": round(sum(durs), 2)}, open(f"out/ronaldo_{tag}.json", "w"))
    print(out)
if __name__ == "__main__":
    os.makedirs("out", exist_ok=True); render(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "medium")
