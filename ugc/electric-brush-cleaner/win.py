import subprocess,sys
from PIL import Image,ImageDraw
# python3 win.py out.jpg file:start-end[,file:start-end...] step
out,specs,step=sys.argv[1],sys.argv[2].split(","),float(sys.argv[3])
ims=[]
for sp in specs:
    f,r=sp.split(":");a,b=map(float,r.split("-"));t=a
    while t<=b+1e-6:
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t}","-i",f"orig/{f}.mov","-frames:v","1","-vf","scale=200:356","qc/_w.png"],check=True)
        im=Image.open("qc/_w.png").convert("RGB");ImageDraw.Draw(im).text((4,4),f"{f} {t:.1f}",fill="yellow");ims.append(im);t+=step
cols=9;rows=(len(ims)+cols-1)//cols
S=Image.new("RGB",(cols*202,rows*358));[S.paste(m,((i%cols)*202,(i//cols)*358)) for i,m in enumerate(ims)];S.save(out,quality=80);print(len(ims))
