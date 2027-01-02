"""Ettika Crystal Luxe Mini Studs (Grace edit, 2026-12-26): hard-cut Grace's real footage, silent (she adds music), HD from the original.
Run: python3 cut.py d1 orig/studs.mov veryfast"""
import subprocess, sys, json, os
SEGS = [  # (start,end) s in Grace's 104 s original, edit order
  (1.2, 3.0),    # clear marquise studs held up, close
  (25.4, 27.0),  # stud on ear, profile pinch
  (28.2, 29.6),  # three-quarter face, stud on ear
  (4.0, 5.6),    # studs held up beside face
  (33.6, 35.0),  # stud on ear, hand
  (30.0, 31.4),  # front view, stud at ear
  (35.2, 36.6),  # close profile, stud
]
def clip(src,a,b,preset):
    os.makedirs("out/clips",exist_ok=True); p=f"out/clips/c_{a}_{b}_{preset}.mp4"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",src,"-t",str(round(b-a,3)),"-vf","fps=30,scale=1080:1920:flags=lanczos,setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","16","-pix_fmt","yuv420p","-threads","8",p],check=True)
    return p
def render(tag,src,preset):
    ps=[clip(src,a,b,preset) for a,b in SEGS]
    open(f"out/list_{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    out=f"out/ett_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/list_{tag}.txt","-an","-vf","eq=gamma=1.10:brightness=0.01","-c:v","libx264","-preset",preset,"-crf","16","-pix_fmt","yuv420p","-movflags","+faststart","-threads","8",out],check=True)
    json.dump({"src":src,"segs":SEGS,"expected":round(sum(b-a for a,b in SEGS),2)},open(f"out/ett_{tag}.json","w")); print(out)
render(sys.argv[1],sys.argv[2],sys.argv[3] if len(sys.argv)>3 else "veryfast")
