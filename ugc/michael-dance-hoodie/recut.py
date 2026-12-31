import sys, os, json
sys.path.insert(0, "/home/user/Mymobileworld/tools/shotcam")
import autocut as A
base="unisex-kids-michael-dance-move-7398-quick "
T={1:"S01 take2",2:"S02 take2",3:"S03 take1",4:"S04 take1",5:"S05 take1",6:"S06 take1"}
# (shot, start s, frames) : print close-up hook, walk-in, spin, hood, over-shoulder, arms out
E=[(2,0.20,39),(4,0.90,36),(1,0.75,33),(5,0.45,33),(6,1.00,33),(2,2.05,36)]
parts=[]
for i,(s,st,f) in enumerate(E):
    out=f"v2/p{i}.mp4"
    A.render({"file":"takes/"+base+T[s]+".mp4","start":st,"hdr":False},f/30,out,"veryfast"); parts.append(out)
A.join(parts,"v2/raw.mp4")
# one grade for all shots: less yellow, a touch brighter
A.run("ffmpeg","-v","error","-y","-i","v2/raw.mp4","-vf","colortemperature=temperature=8000:mix=0.8:pl=1,eq=gamma=1.06:saturation=0.97","-an","-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","v2/cut.mp4")
print(A.check("v2/cut.mp4",sum(e[2] for e in E)/30))
A.run("ffmpeg","-v","error","-y","-i","v2/cut.mp4","-vf","fps=5,scale=270:480,tile=7x5","-frames:v","1","-q:v","3","v2/sheet.jpg")
json.dump([{"take":T[s],"start":st,"frames":f} for s,st,f in E],open("v2/plan.json","w"))
