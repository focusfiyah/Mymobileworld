"""Finds a leftover false start: a sound under 0.35 s with a cut or silence on both sides. Prints NO_STRAYS or the times."""
import json,sys,subprocess,numpy as np
def strays(cut,plan):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",cut,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(float)/32768
    n=len(x)//160; db=np.array([20*np.log10(np.sqrt((x[i*160:i*160+160]**2).mean())+1e-6) for i in range(n)]); on=db>-30
    out=[]
    for p in json.load(open(plan)):
        a,b=round(p["cut_at"]*100),round((p["cut_at"]+p["to"]-p["from"])*100); s=on[a:b]
        runs=[];k=0
        while k<len(s):
            if s[k]:
                e=k
                while e<len(s) and (s[e] or s[e:e+10].any()): e+=1   # 0.1 s of quiet ends a stretch
                runs.append((k,e)); k=e
            else: k+=1
        if b-a<60: out.append(f"piece at {a/100:.2f} is only {(b-a)/100:.2f} s")
        if len(runs)>1 and runs[0][1]-runs[0][0]<35: out.append(f"short sound opens the piece at {a/100:.2f}")
    return out
if __name__=="__main__":
    r=strays(*sys.argv[1:3]); print("STRAYS "+"; ".join(r) if r else "NO_STRAYS"); sys.exit(bool(r))
