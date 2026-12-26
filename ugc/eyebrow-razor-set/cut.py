"""Eyebrow Razor Set (Grace edit, 2026-12-26): hard-cut Grace's 4 real HD originals, 7-20 s, silent (she adds music).
Sources: orig/IMG_0143/0144/0146/0147.MOV (HEVC 1920x1080 + rotation -90 = portrait 1080x1920). IMG_0145 not uploaded.
Run: python3 cut.py v1 [preset]"""
import subprocess, sys, json, os
S = lambda n: f"orig/IMG_{n}.MOV"
SEGS = [  # (file, start, end)
  ("0147", 0.2, 2.0),   # hook: tube tipped, razors spill out (all pieces, 3 colours)
  ("0147", 5.4, 6.7),   # handful of razors held up
  ("0144", 0.2, 1.6),   # pulling razors out of the tube
  ("0144", 2.6, 5.0),   # three razors held, covered blades
  ("0146", 7.4, 10.4),  # one razor turned, blade side + blade close-up
  ("0143", 2.6, 4.1),   # close on the full tube
]
def render(tag, preset="medium"):
    ins=[]; 
    for n in sorted({s[0] for s in SEGS}): ins += ["-i", S(n)]
    idx={n:i for i,n in enumerate(sorted({s[0] for s in SEGS}))}
    f = "".join(f"[{idx[n]}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v{i}];" for i,(n,a,b) in enumerate(SEGS))
    f += "".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[out]"
    out=f"out/brow_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"segs":[(a,b) for _,a,b in SEGS],"expected":round(sum(b-a for _,a,b in SEGS),2)},open(f"out/brow_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True); render(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else "medium")
