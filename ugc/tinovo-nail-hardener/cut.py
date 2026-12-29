#!/usr/bin/env python3
# Tinovo Uno nail hardener: Grace's own footage, silent review cut. usage: cut.py V1 [--final]
import subprocess,sys,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
# (file, start, dur, zoom, beat)
SHOTS={"V1":[
 (248,2.0,2.0,1.0,"pain: thumb nail peeling, thin edge"),
 (245,6.0,1.6,1.12,"pain: ridged, uneven nails"),
 (251,1.0,2.2,1.0,"label: Tinovo Uno KERATIN bottle"),
 (251,3.4,1.6,1.12,"open bottle, brush comes out"),
 (251,8.0,2.2,1.0,"brush on nail, close"),
 (252,4.0,2.4,1.12,"brush on nail, wide with bottle"),
 (252,104.0,2.6,1.0,"after: nails together, bottle behind"),
 (252,110.0,2.4,1.12,"after: hand spread, nails"),
 (252,117.0,2.4,1.0,"bottle held, end"),
]}
v=sys.argv[1]; final="--final" in sys.argv
preset=("medium","17") if final else ("veryfast","22")
os.makedirs("out/seg",exist_ok=True); segs=[]
for i,(n,ss,d,z,b) in enumerate(SHOTS[v]):
    o=f"out/seg/{v}_{i}.mp4"; segs.append(o)
    crop=f",crop=iw/{z}:ih/{z},scale=1080:1920:flags=lanczos,unsharp=3:3:0.3" if z>1 else ",scale=1080:1920:flags=lanczos"
    subprocess.run(["ffmpeg","-y","-v","error","-ss",str(ss),"-t",str(d),"-i",f"src/IMG_0{n}.MOV","-an",
      "-vf",f"{TM}{crop},fps=30,setsar=1","-c:v","libx264","-preset",preset[0],"-crf",preset[1],"-pix_fmt","yuv420p",o],check=True)
open(f"out/seg/{v}.txt","w").write("".join(f"file '{os.path.abspath(s)}'\n" for s in segs))
out=f"out/tinovo_{v.lower()}_{'final' if final else 'review'}.mp4"
subprocess.run(["ffmpeg","-y","-v","error","-f","concat","-safe","0","-i",f"out/seg/{v}.txt","-c","copy","-an",out],check=True)
print(out)
