import subprocess,sys,os
from PIL import Image,ImageDraw
f,step=sys.argv[1],float(sys.argv[2]); 
d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"orig/{f}.mov"],capture_output=True,text=True).stdout)
os.makedirs(f"qc/{f}",exist_ok=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"orig/{f}.mov","-vf",f"fps=1/{step},scale=180:320,zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" if False else f"fps=1/{step},scale=180:320","-q:v","4",f"qc/{f}/t_%04d.jpg"],check=True)
fs=sorted(x for x in os.listdir(f"qc/{f}") if x.startswith("t_"))
per=36;cols=9
for s in range(0,len(fs),per):
    ch=fs[s:s+per];rows=(len(ch)+cols-1)//cols
    im=Image.new("RGB",(cols*184,rows*324),"black");dr=ImageDraw.Draw(im)
    for i,n in enumerate(ch):
        x,y=(i%cols)*184,(i//cols)*324;im.paste(Image.open(f"qc/{f}/{n}"),(x,y));dr.text((x+4,y+4),f"{(s+i)*step:.0f}s",fill="yellow")
    im.save(f"qc/{f}_sheet{s//per+1}.jpg",quality=80)
print(f,d,len(fs))
