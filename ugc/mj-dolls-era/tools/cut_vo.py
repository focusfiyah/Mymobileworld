"""Video 4: the era cut with Ralph's Chatterbox voiceover, no music (Ralph 2026-12-03 "No music").
Its own look so it is not the same footage with a new VO: longer windows fitted to each spoken line,
a 1.08x punch-in and a slightly brighter, cooler grade. Shots from cut_plan_vo.json, voice vo/ralph.wav.
Usage: python3 tools/cut_vo.py  -> cut/MJ_era_V4_voiceover.mp4"""
import subprocess as sp, os, json
JOB=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FIN=JOB+"/../../.claude/skills/ugc-product-ad/scripts/ai_finish.sh"
SH=json.load(open(JOB+"/cut_plan_vo.json"))
def esc(t): return t.replace("'","’").replace(":","\\:").replace(",","\\,")
def txt(t,y,size):
    return (f"drawtext=fontfile={FONT}:text='{esc(t)}':fontsize={size}:fontcolor=white:borderw=7:bordercolor=black@0.55:"
            f"shadowcolor=black@0.5:shadowx=0:shadowy=4:x=(w-tw)/2:y={y}")
LOOK="scale=1166:2074:flags=lanczos,crop=1080:1920,eq=brightness=0.02:saturation=0.97,colorbalance=bm=0.02:rm=-0.01"
os.makedirs(JOB+"/cut/v4",exist_ok=True); parts=[]
for i,s in enumerate(SH):
    vf=["scale=1080:1920:flags=lanczos","setsar=1",LOOK,"fps=30",txt(s["year"],s.get("yy",1170),s.get("ysize",150))]
    for j,l in enumerate(s.get("lines",[])): vf.append(txt(l,s.get("ly",400)+j*s.get("lgap",100),s.get("lsize",78)))
    o=f"{JOB}/cut/v4/seg{i}.mp4"
    sp.run(["ffmpeg","-v","error","-y","-ss",str(s["in"]),"-t",str(s["len"]),"-i",f"{JOB}/clips/{s['shot']}_pasted.mp4",
            "-vf",",".join(vf),"-an","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",o],check=True)
    parts.append(o)
open(JOB+"/cut/v4/list.txt","w").write("".join(f"file '{p}'\n" for p in parts))
sp.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",JOB+"/cut/v4/list.txt","-c","copy",JOB+"/cut/v4/picture.mp4"],check=True)
sp.run(["bash",FIN,JOB+"/cut/v4/picture.mp4",JOB+"/cut/v4/picture_fin.mp4"],check=True)
D=round(sum(s["len"] for s in SH),2)
sp.run(["ffmpeg","-v","error","-y","-i",JOB+"/cut/v4/picture_fin.mp4","-i",JOB+"/vo/ralph.wav","-map","0:v","-map","1:a",
        "-af",f"loudnorm=I=-14:TP=-1.5,apad=whole_dur={D}","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","-t",str(D),
        JOB+"/cut/MJ_era_V4_voiceover.mp4"],check=True)
print("CUT_VO_OK",D,"s")
