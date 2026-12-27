"""Hand-set ranges for the VIVA CARE cut; pause trimming, render, join and checks come from tools/shotcam/autocut.py."""
import sys,json,os,types,difflib
sys.path.insert(0,"/home/user/Mymobileworld/tools/shotcam"); import autocut as A
B="takes/viva-care-walking-stick-with-l-2516-own "
R=[(1,"S01 take2",1.24,5.06),(2,"S02 take1",0.05,5.72),(2,"S02 take1",11.8,15.6),(2,"S02 take1",25.88,29.17),(3,"S03 take1",1.7,6.33),(4,"S04 take1",1.14,5.63),(5,"S05 take1",1.52,4.68)]
st=json.load(open("/home/user/Mymobileworld/tools/shotcam/styles/grace.json"))["talk"]
a=types.SimpleNamespace(out="out2",preset="veryfast"); W=json.load(open("out/words.json")); W={os.path.basename(k):v for k,v in W.items()}
parts,audio,plan=[],[],[]; t=0; names=[]
for n,k,s,e in R:
    f=B+k+".mp4"; x=A.sound(f); on=A.loud(x,W[os.path.basename(f)])
    runs=[]; i=int(s*100)
    while i<int(e*100):
        if on[i]:
            j=i
            while j<int(e*100) and on[j]: j+=1
            if runs and i-runs[-1][1]<=st["gap"]*100-5: runs[-1][1]=j
            else: runs.append([i,j])
            i=j
        else: i+=1
    runs=[r for r in runs if r[1]-r[0]>=4]; runs[-1][1]=int(e*100)
    for b,c in runs:
        b=b/100-st["breath"]/2; c=c/100+st["breath"]/2; m=round((c-b)*30)
        audio.append(A.voice_piece(x,b,m)); parts.append(({"file":f,"start":round(b,3),"hdr":None},m/30,1.0))
        plan.append({"shot":n,"take":k,"from":round(b,2),"to":round(b+m/30,2),"cut_at":round(t,2)}); t+=m/30
cut,total=A.build(a,parts,audio,st)
json.dump(plan,open("out2/plan.json","w"),indent=1); [print(p) for p in plan]
errs,d=A.check(cut,total,False); print("pause",A.longest_pause(A.sound(cut)),"len",d,errs or "CHECK_OK")
