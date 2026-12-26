"""Girls' 8-Piece Cartoon Underwear Set (Grace edit, 2026-12-26): hard cuts of Grace's real footage, silent, $0.
Sources orig/IMG_0167-0169.MOV (hevc 1920x1080 with -90 rotation = 1080x1920 portrait, 30 fps).
0167 bag + strawberry brief, 0168 flat lay of all 8 pieces (4 prints: strawberry-heart, white strawberry, cherry, flower), 0169 stretch/waistband/lining close-ups.
Run: python3 cut.py d1 [preset]"""
import subprocess, sys, json, os
PLANS = {"d1": {"segs": [
  ("0168", 1.5, 3.7),    # all 8 pieces flat, 4 prints (hand-free)
  ("0167", 0.2, 2.4),    # they come in one pack
  ("0167", 28.2, 30.2),  # strawberry brief front, waistband
  ("0169", 14.2, 16.2),  # cherry print
  ("0169", 0.1, 2.1),    # flower print, stretched long
  ("0169", 43.5, 46.0),  # hearts cami stretched
  ("0169", 7.2, 9.0),    # waistband stretched wide
  ("0169", 31.5, 33.5),  # soft cotton lining inside
  ("0168", 8.8, 10.1),   # all 8 again, steady (hand-free)
]},
"d2": {"segs": [   # Grace msg 1558: ~20 s, the bag-opening part, every design (panty and bralette) at least once
  ("0168", 1.5, 3.7),    # all 8 pieces flat, 4 prints
  ("0167", 0.3, 1.5),    # the pack
  ("0167", 6.0, 8.4),    # she opens the bag (zip, pieces inside)
  ("0167", 28.2, 29.8),  # B white-strawberry brief
  ("0168", 6.8, 8.3),    # B white-strawberry cami + C cherry cami/brief
  ("0169", 14.2, 15.8),  # C cherry brief
  ("0169", 0.1, 1.7),    # D flower brief stretched
  ("0168", 12.6, 13.6),  # D flower cami + A hearts brief
  ("0167", 43.4, 45.0),  # A pink-hearts brief
  ("0169", 43.5, 45.5),  # A pink-hearts cami stretched
  ("0169", 7.2, 8.4),    # waistband stretched wide
  ("0169", 31.5, 32.7),  # soft cotton lining inside
  ("0168", 8.8, 9.6),    # all 8 again, steady
]}}
def render(tag, preset="medium"):
    segs = PLANS[tag]["segs"]; ins = []; f = ""
    for i, (s, a, b) in enumerate(segs):
        ins += ["-ss", str(a), "-t", str(round(b - a, 3)), "-i", f"orig/IMG_{s}.MOV"]
        f += f"[{i}:v]setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[v{i}];"
    f += "".join(f"[v{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[out]"
    out = f"out/girls_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset",preset,
                    "-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out], check=True)
    durs = [b - a for _, a, b in segs]
    json.dump({"segs": [[0, round(d, 3)] for d in durs], "src": segs, "expected": round(sum(durs), 2)}, open(f"out/girls_{tag}.json", "w"))
    print(out)
if __name__ == "__main__":
    os.makedirs("out", exist_ok=True); render(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "medium")
