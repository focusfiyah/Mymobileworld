"""Women's Plush-Lined Winter Snow Boots (Grace edit, 2026-12-24): hard-cut Grace's real footage, silent (she adds music).
Source: her HD original IMG_0049.MOV (Drive 1zfVLKpO_cWfAK6dOokX-Xhtpz17AeZ1b, HEVC HLG 1920x1080 rot -90 = 1080x1920, 102 s) -> orig/boots_orig.mov.
Run: python3 cut.py v1 orig/boots_orig.mov [preset]"""
import subprocess, sys, json, os
SEGS = [
  (6.0,7.9),    # hook: the pair from the front, held up
  (21.6,24.0),  # fur lining inside the shaft
  (33.2,35.4),  # side with the buckle strap
  (44.0,46.5),  # sole up: grip tread
  (62.0,64.5),  # fingers press the soft fur
  (75.0,77.2),  # pair side/back with buckle
  (97.0,99.5),  # close on the pair of soles
]
TM = "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
def render(tag, src, preset="medium"):
    os.makedirs("out/clips",exist_ok=True); parts=[]
    for i,(a,b) in enumerate(SEGS):
        c=f"out/clips/{tag}_{i}.mp4"; parts.append(c)
        if not os.path.exists(c):
            subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(round(b-a,3)),"-i",src,"-vf",f"fps=30,scale=1080:1920:flags=lanczos,{TM},setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","14","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-threads","2",c],check=True)
    open(f"out/clips/{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    out=f"out/boots_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/clips/{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart","-threads","2",out],check=True)
    json.dump({"src":src,"segs":SEGS,"expected":round(sum(b-a for a,b in SEGS),2)},open(f"out/boots_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True)
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else "medium")
