import subprocess as sp
FONT="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
import os
if not os.path.exists(FONT): FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R="/home/user/Mymobileworld/ugc/mj-dolls-era/rooms/"
BM="/root/.claude/uploads/8cd5c8d2-07a7-5d34-9af0-16d9b9be257f/b88db32f-Looze_Cannon_-_Big_Michael_Michael.mp3"
# (year, song label, audio file, start, dur, picture, is_video)
S=[("1982","Billie Jean","e1_billiejean.m4a",4.4,4.0,R+"e1_80s/cand/px_36160442.jpg",0),
   ("1984","Beat It","e2_beatit.m4a",0.0,3.6,R+"e2b/cand/px_11718581.jpg",0),
   ("1987","Bad","e3_bad.m4a",21.0,3.6,"/home/user/Mymobileworld/ugc/_tests/mj-doll-revana/S_bad_v2_final.mp4",1),
   ("1988","Smooth Criminal","e35_smoothcriminal.m4a",3.0,3.4,R+"e7_1988/cand/pb_398845.jpg",0),
   ("1992","Remember the Time","e4_rememberthetime.m4a",5.1,3.9,None,0),
   ("2000s","You Rock My World","e5_yourockmyworld.m4a",25.6,4.0,R+"e5_studio/cand/pb_1290088.jpg",0),
   ("Now","Big Michael Michael","",135.0,6.0,R+"e6_now/cand/px_13131066.jpg",0)]
def esc(t): return t.replace("'","’").replace(":","\\:")
parts=[]
for i,(yr,song,a,st,d,pic,isv) in enumerate(S):
    v=f"seg{i}.mp4"
    txt=f"drawtext=fontfile={FONT}:text='{esc(yr)}':fontsize=120:fontcolor=white:borderw=6:bordercolor=black@0.6:x=(w-tw)/2:y=420"
    txt+=f",drawtext=fontfile={FONT}:text='{esc(song)} (review only)':fontsize=34:fontcolor=white:borderw=3:bordercolor=black@0.6:x=(w-tw)/2:y=560"
    if i==0: txt+=f",drawtext=fontfile={FONT}:text='I already know exactly':fontsize=52:fontcolor=white:borderw=5:bordercolor=black@0.7:x=(w-tw)/2:y=700,drawtext=fontfile={FONT}:text='who would love this':fontsize=52:fontcolor=white:borderw=5:bordercolor=black@0.7:x=(w-tw)/2:y=770"
    if yr=="Now": txt+=f",drawtext=fontfile={FONT}:text='Get all six.':fontsize=52:fontcolor=white:borderw=5:bordercolor=black@0.7:x=(w-tw)/2:y=700,drawtext=fontfile={FONT}:text='It’s in the orange cart.':fontsize=52:fontcolor=white:borderw=5:bordercolor=black@0.7:x=(w-tw)/2:y=770"
    base="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1,fps=24"
    if pic is None:
        inp=["-f","lavfi","-i",f"color=c=0x15121c:s=720x1280:d={d}:r=24"]; vf="drawtext=fontfile="+FONT+":text='(AI stadium shot to come)':fontsize=30:fontcolor=gray:x=(w-tw)/2:y=900,"+txt
    elif isv: inp=["-stream_loop","-1","-i",pic]; vf=base+","+txt
    else: inp=["-loop","1","-i",pic]; vf=base+","+txt
    ain=["-ss",str(st),"-t",str(d),"-i",BM if not a else a]
    sp.run(["ffmpeg","-loglevel","error","-y",*inp,*ain,"-t",str(d),"-map","0:v","-map","1:a","-vf",vf,
            "-af",f"loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.04,afade=t=out:st={d-0.08}:d=0.08,aresample=48000","-ac","2",
            "-c:v","libx264","-preset","veryfast","-crf","22","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k",v],check=True)
    parts.append(v)
open("list.txt","w").write("".join(f"file '{p}'\n" for p in parts))
sp.run(["ffmpeg","-loglevel","error","-y","-f","concat","-safe","0","-i","list.txt","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart","era_audio_mock.mp4"],check=True)
