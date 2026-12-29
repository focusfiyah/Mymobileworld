"""CurvLife nail glue (Grace's own footage, 2026-12-29): silent HD cut, remover-led (Ralph tap). Run: python3 cut.py v1 [preset]"""
import subprocess, sys, json, os
SRC = {"41":"orig/IMG_0241.MOV","43":"orig/IMG_0243.MOV","44":"orig/IMG_0244.MOV"}
SEGS = [
  ("41",0.0,1.8),     # hook: glossy finished nails
  ("43",4.3,6.0),     # pouch, brush-on glue bottle pulled up
  ("43",21.2,22.8),   # remover bottle out of the box
  ("43",51.5,53.0),   # remover label close
  ("43",85.0,86.8),   # needle tip on nail
  ("43",122.0,123.6), # remover on nail close
  ("44",168.9,170.1), # bare nails after
  ("44",172.3,173.8), # both hands after
]
TM = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
def seg(i,k,a,b,preset):
    out=f"out/seg_{i}.mkv"
    if os.path.exists(out) and open(f"out/seg_{i}.key").read()==str((k,a,b)) if os.path.exists(f"out/seg_{i}.key") else False: return out
    open(f"out/seg_{i}.key","w").write(str((k,a,b)))
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i",SRC[k],"-an","-vf",f"fps=30,{TM},scale=1080:1920:flags=lanczos,setsar=1","-c:v","libx264","-preset","veryfast","-crf","14","-pix_fmt","yuv420p",out],check=True); return out
def render(tag, preset="medium"):
    os.makedirs("out",exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex: files=list(ex.map(lambda t: seg(t[0],*t[1],preset), enumerate(SEGS)))
    open("out/list.txt","w").write("".join(f"file 'seg_{i}.mkv'\n" for i in range(len(files))))
    out=f"out/curvlife_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","out/list.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",out],check=True)
    json.dump({"segs":SEGS,"expected":round(sum(b-a for _,a,b in SEGS),2)},open(f"out/curvlife_{tag}.json","w")); print(out)
if __name__=="__main__": render(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else "medium")
