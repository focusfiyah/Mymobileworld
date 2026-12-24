import subprocess,json,re,difflib,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=4)
L=json.load(open('vo/V3_lines.json'))['lines'];SR=44100
def rd(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","atempo=1.08","-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
def tr(x):
    y=np.interp(np.arange(0,len(x),SR/16000),np.arange(len(x)),x).astype(np.float32)
    s=list(m.transcribe(y,word_timestamps=True,language="en")[0]);return " ".join(a.text.strip() for a in s)
def tight(x,keep=.13):
    h=int(.01*SR);e=np.array([np.sqrt((x[i:i+h]**2).mean()+1e-12) for i in range(0,len(x)-h,h)]);q=e<10**(-38/20)
    out=[];i=0
    while i<len(q):
        j=i
        while j<len(q) and q[j]==q[i]: j+=1
        seg=x[i*h:j*h]
        if q[i]:
            if i==0: seg=seg[-int(.04*SR):]
            elif j==len(q): seg=seg[:int(.12*SR)]
            elif len(seg)>int(.2*SR): k=int(keep*SR/2);seg=np.concatenate([seg[:k],seg[-k:]])
        out.append(seg);i=j
    y=np.concatenate(out).copy();f=int(.008*SR);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f);return y
for t in 'ab': print('L7'+t,tr(rd(f'vo/L7_{t}.wav')))
import sys
pick=sys.argv[1] if len(sys.argv)>1 else 'b'
t=0;P=[];W=[]
for i,l in enumerate(L):
    x=tight(rd(f'vo/L7_{pick}.wav' if i==7 else f'vo/L{i}.wav'));P+=[x,np.zeros(int(.08*SR),np.float32)]
    W.append({"text":l,"start":round(t,3),"end":round(t+len(x)/SR,3)});t+=len(x)/SR+.08
y=np.concatenate(P[:-1]);subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i","-","-af","loudnorm=I=-16:TP=-1.5","-ar",str(SR),"vo/ralph_tight.wav"],input=y.astype(np.float32).tobytes(),check=True)
json.dump(W,open('vo/timing.json','w'),indent=1);print("TOTAL",round(len(y)/SR,2),round(sum(len(l.split()) for l in L)/(len(y)/SR),2),"w/s");print(tr(rd('vo/ralph_tight.wav')))
