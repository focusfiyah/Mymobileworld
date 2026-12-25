"""Cuban Link Necklace (Grace edit, 2026-12-16): hard-cut Grace's real footage, 7-20 s, silent (she adds music).
Source: Drive 1NiRqhnPePOfMB4bzs7FxjN4iGwtz71Wn (dup 11E4grCf...) -> orig/cuban.mov. Run: python3 cut.py d1 orig/cuban.mov veryfast"""
import subprocess, sys, json, os
# (start, end) in seconds of Grace's 52 s video, in edit order; one product feature per shot
SEGS = [
  (2.2, 3.4),
  (10.2, 11.4),
  (26.0, 27.2),
  (31.2, 32.4),
  (38.2, 39.4),
  (41.0, 42.2),
  (45.6, 46.8),
  (52.0, 53.2),
  (54.5, 55.7),
  (59.0, 60.2),
  (62.8, 64.0),
  (67.0, 68.2),
  (73.0, 74.2),
]
def clip(src, a, b, preset):
    os.makedirs("out/clips",exist_ok=True)
    p=f"out/clips/c_{a}_{b}_{preset}.mp4"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",src,"-t",str(round(b-a,3)),"-vf","fps=30,scale=1080:1920:flags=lanczos,setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-threads","2",p],check=True)
    return p
def render(tag, src, preset="medium"):
    ps=[clip(src,a,b,preset) for a,b in SEGS]
    open(f"out/list_{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    out=f"out/cub_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/list_{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","2",out],check=True)
    json.dump({"src":src,"segs":SEGS,"expected":round(sum(b-a for a,b in SEGS),2)},open(f"out/cub_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True)
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else "medium")
