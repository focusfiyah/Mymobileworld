import subprocess,sys,json
f=f"out/curvlife_{sys.argv[1]}.mp4"; lo,hi=float(sys.argv[2]),float(sys.argv[3])
p=json.loads(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_type,width,height:format=duration","-of","json",f],capture_output=True,text=True).stdout)
st=p["streams"]; d=float(p["format"]["duration"]); v=[s for s in st if s["codec_type"]=="video"][0]
assert len(st)==1 and (v["width"],v["height"])==(1080,1920), "shape/audio"
assert lo<=d<=hi, f"duration {d}"
r=subprocess.run(["ffmpeg","-v","info","-i",f,"-vf","blackdetect=d=0.05:pix_th=0.1,freezedetect=n=0.001:d=0.4","-an","-f","null","-"],capture_output=True,text=True).stderr
assert "black_start" not in r and "freeze_start" not in r, "black/freeze"
print(f"CUT_OK {sys.argv[1]} {d:.2f}s")
