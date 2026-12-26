"""Ettika All the Chains Layered Necklace (Grace edit, 2026-12-26): hard cuts of Grace's real footage, 7-20 s, silent (she adds music).
Sources (Drive Originals 1tnZjhfiue-RdOn4vasrNLFRBSTSPWUZV): O=39e9...mov (1080x1920 60fps HEVC, 89.7 s), A=IMG_0136.MOV, B=IMG_0137.MOV.
Run: python3 cut.py d1 veryfast"""
import subprocess, sys, json, os
SRC={"O":"orig/39e9a1b2964040bb8ef40bf90782b39a.mov","A":"orig/IMG_0136.MOV","B":"orig/IMG_0137.MOV"}
SEGS=[("B",0.6,1.8),("A",1.0,2.2),("O",33.6,34.8),("O",38.0,39.2),("O",42.3,43.5),("A",10.2,11.4),("O",44.2,45.4),
      ("O",54.0,55.2),("O",45.6,46.8),("O",57.0,58.2),("A",13.0,14.2),("O",62.0,63.2),("B",4.8,6.0)]
def clip(k,a,b,preset):
    os.makedirs("out/clips",exist_ok=True); p=f"out/clips/c_{k}_{a}_{b}_{preset}.mp4"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",SRC[k],"-t",str(round(b-a,3)),"-vf","fps=30,scale=1080:1920:flags=lanczos,setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-threads","4",p],check=True)
    return p
def render(tag,preset="medium"):
    ps=[clip(*s,preset) for s in SEGS]
    open(f"out/list_{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    out=f"out/ett_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/list_{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"segs":[(a,b) for _,a,b in SEGS],"src":SEGS,"expected":round(sum(b-a for _,a,b in SEGS),2)},open(f"out/ett_{tag}.json","w")); print(out)
if __name__=="__main__": render(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else "medium")
