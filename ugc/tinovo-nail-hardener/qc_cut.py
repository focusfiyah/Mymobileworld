import subprocess,sys,json,re
f,mode=sys.argv[1],sys.argv[2]
def pr(*a): return subprocess.run(list(a),capture_output=True,text=True)
if mode=="spec":
    j=json.loads(pr("ffprobe","-v","error","-show_entries","stream=width,height,codec_type:format=duration","-of","json",f).stdout)
    t=[s["codec_type"] for s in j["streams"]]; s=j["streams"][0]; d=float(j["format"]["duration"])
    print("SPEC_OK" if (s["width"],s["height"])==(1080,1920) and "audio" not in t and 7<=d<=20 else f"SPEC_FAIL {s} {t} {d}")
elif mode=="freeze":
    r=pr("ffmpeg","-v","info","-i",f,"-vf","freezedetect=n=-60dB:d=0.4,blackdetect=d=0.1:pix_th=0.05","-f","null","-")
    print("FREEZE_OK" if "freeze_start" not in r.stderr and "black_start" not in r.stderr else "FREEZE_FAIL\n"+"\n".join(l for l in r.stderr.splitlines() if "freeze_s" in l or "black_s" in l))
elif mode=="luma":
    r=pr("ffmpeg","-v","info","-i",f,"-vf","fps=2,signalstats,metadata=print:key=lavfi.signalstats.YAVG","-f","null","-")
    v=[float(x) for x in re.findall(r"YAVG=([\d.]+)",r.stderr)]
    print("LUMA_OK" if v and 80<=min(v) and max(v)<=210 else f"LUMA_FAIL {min(v):.0f}-{max(v):.0f}")
