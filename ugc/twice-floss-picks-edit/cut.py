"""Twice Floss Picks (Grace edit, 2026-12-16): hard-cut Grace's real HD footage, 7-20 s, silent (she adds music).
Source: her original cab6949c...mov (Drive 1yCp5LiBI_7uKrQlZPvqX0yLcgkFYErlS, HEVC 1080x1920 30 fps, 31 s) -> orig/floss_orig.mov.
Run: python3 cut.py v1 [preset]"""
import subprocess, sys, json, os
SEGS = [
  (8.6,10.4),   # hook: three picks close, floss strands strung across each
  (2.6,4.4),    # pouch front: Strong Mint, coated with baking soda, easy-gliding waxed floss
  (0.2,1.6),    # pouch open, full of picks (300 count)
  (12.2,13.8),  # picks held up, three strands
  (5.4,6.6),    # label close-up
  (17.6,19.2),  # picks turned, strands side view
  (20.4,22.0),  # picks tilted, floss visible
  (26.2,27.6),  # pouch window full of picks
  (29.4,30.8),  # pouch + picks, 300 badge, end
]
def render(tag, src="orig/floss_orig.mov", preset="medium"):
    f = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v{i}];" for i,(a,b) in enumerate(SEGS))
    f += "".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[out]"
    out=f"out/floss_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"src":src,"segs":SEGS,"expected":round(sum(b-a for a,b in SEGS),2)},open(f"out/floss_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True); render(sys.argv[1], preset=sys.argv[2] if len(sys.argv)>2 else "medium")
