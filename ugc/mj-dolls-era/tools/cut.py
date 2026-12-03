"""Cut the era video: 7 shots (face-pasted clips) -> 1080x1920, on-screen text (HofR), 3 sound versions, AI finish.
Usage: python3 tools/cut.py [--only era|bm|silent]   (clips/<shot>_pasted.mp4 must exist; set WIN below)"""
import subprocess as sp, sys, os, json
JOB=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOCK="/tmp/claude-0/-home-user/8cd5c8d2-07a7-5d34-9af0-16d9b9be257f/scratchpad/mock/"
BM="/root/.claude/uploads/8cd5c8d2-07a7-5d34-9af0-16d9b9be257f/b88db32f-Looze_Cannon_-_Big_Michael_Michael.mp3"
FONT="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FIN=JOB+"/../../.claude/skills/ugc-product-ad/scripts/ai_finish.sh"
# shot, clip in-point (s), length (s), year, era song (file, start)
SH=json.load(open(JOB+"/cut_plan.json"))
def esc(t): return t.replace("'","’").replace(":","\\:").replace(",","\\,")
def txt(t,y,size):
    return (f"drawtext=fontfile={FONT}:text='{esc(t)}':fontsize={size}:fontcolor=white:borderw=7:bordercolor=black@0.55:"
            f"shadowcolor=black@0.5:shadowx=0:shadowy=4:x=(w-tw)/2:y={y}")
os.makedirs(JOB+"/cut",exist_ok=True); parts=[]
for i,s in enumerate(SH):
    vf=["scale=1080:1920:flags=lanczos","setsar=1","fps=30"]
    vf.append(txt(s["year"],s.get("yy",1170),s.get("ysize",150)))
    for j,l in enumerate(s.get("lines",[])): vf.append(txt(l,s.get("ly",400)+j*s.get("lgap",100),s.get("lsize",78)))
    o=f"{JOB}/cut/seg{i}.mp4"
    sp.run(["ffmpeg","-v","error","-y","-ss",str(s["in"]),"-t",str(s["len"]),"-i",f"{JOB}/clips/{s['shot']}_pasted.mp4",
            "-vf",",".join(vf),"-an","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",o],check=True)
    parts.append(o)
open(JOB+"/cut/list.txt","w").write("".join(f"file '{p}'\n" for p in parts))
sp.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",JOB+"/cut/list.txt","-c","copy",JOB+"/cut/picture.mp4"],check=True)
sp.run(["bash",FIN,JOB+"/cut/picture.mp4",JOB+"/cut/picture_fin.mp4"],check=True)
D=sum(s["len"] for s in SH); now=sum(s["len"] for s in SH[:-1])
# era songs (review only): one snippet per shot
ins=[];flt=[]
for i,s in enumerate(SH):
    f,st=s["song"]; ins+=["-ss",str(st),"-t",str(s["len"]),"-i",BM if f=="BM" else MOCK+f]
    flt.append(f"[{i+1}:a]loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.04,afade=t=out:st={s['len']-0.08}:d=0.08,aresample=48000,apad=whole_dur={s['len']}[a{i}]")
flt.append("".join(f"[a{i}]" for i in range(len(SH)))+f"concat=n={len(SH)}:v=0:a=1[a]")
V=JOB+"/cut/picture_fin.mp4"; enc=["-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart"]
sp.run(["ffmpeg","-v","error","-y","-i",V,*ins,"-filter_complex",";".join(flt),"-map","0:v","-map","[a]",*enc,"-t",str(D),JOB+"/cut/MJ_era_V1_era_songs_REVIEW_ONLY.mp4"],check=True)
# Big Michael all the way: the "big big big big Michael Michael" line (song 28.0) lands on the Now shot
st=round(28.0-now,2)
sp.run(["ffmpeg","-v","error","-y","-i",V,"-ss",str(st),"-t",str(D),"-i",BM,"-map","0:v","-map","1:a",
        "-af",f"loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.1,afade=t=out:st={D-0.5}:d=0.5",*enc,"-t",str(D),JOB+"/cut/MJ_era_V1_big_michael.mp4"],check=True)
sp.run(["ffmpeg","-v","error","-y","-i",V,"-an","-c:v","copy","-movflags","+faststart",JOB+"/cut/MJ_era_V1_silent.mp4"],check=True)
print("CUT_OK",D,"s; Big Michael starts at",st)
