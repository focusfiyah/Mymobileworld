"""Luxury Diamond-Set Royal Style Unisex Quartz Watch (Grace edit, 2026-12-24): hard-cut Grace's real HDR (HLG) footage, silent, tone-mapped to SDR.
Run: python3 cut.py d1 veryfast   (originals in orig/IMG_00xx.MOV, from Drive folder 168CI-uNQtjVtKsiCXrdoXWOYl-Z_Wp50)"""
import subprocess, sys, json, os
S=lambda n:f"orig/IMG_00{n}.MOV"
# (file, start, end): one feature per shot; box -> reveal -> dial -> on wrist -> strap/buckle
SEGS=[("36",9.6,12.0),("38",7.0,8.2),("38",10.4,11.6),("40",3.0,4.2),("40",5.5,6.7),
      ("40",8.0,9.2),("40",12.0,13.2),("41",0.0,1.2),("41",3.4,4.6),("41",7.2,9.6),("41",12.0,14.3)]
TM="zscale=t=linear:npl=100,format=gbrpf32le,tonemap=hable:desat=2,zscale=p=bt709:t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.92,fps=30,scale=1080:1920:flags=lanczos,setsar=1"
def clip(f,a,b,preset):
    os.makedirs("out/clips",exist_ok=True); p=f"out/clips/c_{f}_{a}_{b}_{preset}.mp4"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",S(f),"-t",str(round(b-a,3)),"-vf",TM,"-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-threads","2",p],check=True)
    return p
def render(tag,preset="medium"):
    ps=[clip(f,a,b,preset) for f,a,b in SEGS]
    open(f"out/list_{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    out=f"out/lux_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/list_{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","2",out],check=True)
    json.dump({"segs":[[a,b] for _,a,b in SEGS],"expected":round(sum(b-a for _,a,b in SEGS),2)},open(f"out/lux_{tag}.json","w")); print(out)
if __name__=="__main__": render(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else "medium")
