"""Liapu HofR V1: Ralph's footage + 3 AI clips over his Chatterbox VO. python3 cut.py [music.mp3|none] OUT [--final]
AI clips get the AI finish (grain, sharpness, saturation); real shots only a light neutral lift. All clips 1.0x."""
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFilter,ImageFont
O='/tmp/claude-0/s/325667813103/scratchpad/liapu/orig.mp4';mus,out=sys.argv[1:3];final='--final' in sys.argv
END=32.6;import os,json;ONLY=os.environ.get('ONLY','')
# real shots come pre-cut and locked from stab.py (work/rNN.mp4); AI clips as in V1; water sound: V1's exact mix
R=json.load(open('work/real.json'));AI=[(6.29,'clips/pipe_clogged.mp4',.1,1),(12.85,'clips/pour.mp4',.3,0),(15.02,'clips/pipe_working.mp4',1.15,1)]
S=sorted([(t,s,a,0,g) for t,s,a,g in AI]+[(r[0],f'work/r{k:02d}.mp4',0,0,0) for k,r in enumerate(R)])
WATER=[(0,23.6,3.74),(3.74,32.8,2.55),(13.88,102.6,1.14),(17.54,138.55,1.81)]
F='../../.claude/skills/ugc-product-ad/scripts/OpenSans-SemiBold.ttf'
def card(lines,size,x,y,w,h,p):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,size);d.rounded_rectangle((x,y,x+w,y+h),radius=min(36,h//3),fill=(255,255,255,240))
    st=size*1.33;y0=y+h/2-st*(len(lines)-1)/2
    for k,l in enumerate(lines):
        q=(x+w/2,y0+k*st);d.text(q,l,font=f,fill=(20,40,70),anchor='mm');bb=d.textbbox(q,l,font=f,anchor='mm');assert bb[0]>=x+15 and bb[2]<=x+w-15,(l,bb)
    im.save(p)
card(["why is the water","up to my ankles?"],68,110,380,780,250,"work/hook.png");card(["illustration"],44,80,400,330,84,"work/tag.png")
def seg(i):
    t,src,a,w,tag=S[i];n=round(((S[i+1][0] if i+1<len(S) else END))*30)-round(t*30)
    vf="scale=1080:1920:force_original_aspect_ratio=increase:flags=bicubic,crop=1080:1920,fps=30,"+("eq=saturation=0.92,unsharp=5:5:0.6:5:5:0,noise=alls=6:allf=t" if src.startswith('clips') else "null")+",format=yuv420p,setsar=1"
    subprocess.run(["ffmpeg","-y","-v","error","-ss",str(a),"-i",src,"-i","work/tag.png","-filter_complex",f"[0:v]{vf}[a];[a][1:v]overlay=enable={tag}[v]","-map","[v]","-frames:v",str(n),"-an","-c:v","libx264","-preset","medium" if final else "veryfast","-crf","16","-threads","2",f"work/s{i:02d}.mp4"],check=True)
with ThreadPoolExecutor(2) as e: list(e.map(seg,[int(x) for x in ONLY.split(',')] if ONLY else range(len(S))))
open('work/segs.txt','w').write("".join(f"file 's{i:02d}.mp4'\n" for i in range(len(S))))
inp=["-f","concat","-safe","0","-i","work/segs.txt","-i","work/hook.png","-i","vo/ralph_tight.wav"];fa="";mix="[vo]";k=3;c=1
for t,a,d in WATER:
    if 1:
        inp+=["-ss",str(a),"-t",f"{d:.3f}","-i",O]
        fa+=f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.16,afade=t=in:d=0.05,afade=t=out:st={d-.12:.3f}:d=0.12,adelay={int(t*1000)}:all=1[w{k}];";mix+=f"[w{k}]";k+=1;c+=1
if mus!='none': inp+=["-i",mus];fa+=f"[{k}:a]aresample=44100,loudnorm=I=-33:TP=-6,aresample=44100,atrim=0:{END},afade=t=out:st={END-1}:d=1[m];";mix+="[m]";c+=1
fc=f"[0:v][1:v]overlay=enable='lt(t,3.74)'[v];[2:a]aresample=44100,aformat=channel_layouts=stereo[vo];{fa}{mix}amix=inputs={c}:duration=longest:normalize=0,alimiter=limit=0.84,apad,atrim=0:{END}[a]"
subprocess.run(["ffmpeg","-y","-v","error",*inp,"-filter_complex",fc,"-map","[v]","-map","[a]","-t",str(END),"-c:v","libx264","-preset","medium" if final else "veryfast","-crf","18","-maxrate","20M","-bufsize","40M","-c:a","aac","-b:a","192k","-movflags","+faststart",out],check=True);print("CUT",out)
