import sys,json,subprocess,os
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8")
for n in range(245,254):
    f=f"src/IMG_0{n}.MOV"; w=f"work/a{n}.wav"
    subprocess.run(["ffmpeg","-y","-v","error","-i",f,"-vn","-ac","1","-ar","16000",w])
    import numpy as np
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',w,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,dtype=np.float32)
    seg,_=m.transcribe(a,word_timestamps=True,vad_filter=False)
    out=[]
    for s in seg:
        out.append({"s":round(s.start,2),"e":round(s.end,2),"t":s.text.strip(),"w":[(x.word,round(x.start,2),round(x.end,2)) for x in s.words]})
    json.dump(out,open(f"work/tx{n}.json","w"))
    print(n,len(out),flush=True)
