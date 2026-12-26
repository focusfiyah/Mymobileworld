"""Ocean Wave Projector Light edit (2026-12-26): hard-cut Grace's 4 originals, silent (she adds music). Run: python3 cut.py [ORIG_DIR]"""
import subprocess, sys, json, os
D = sys.argv[1] if len(sys.argv) > 1 else "orig"
# (file, start, end, what it shows)
SEGS = [("0134",0.0,1.8,"hand taps the base, warm ripple light on"),
        ("0134",3.0,5.0,"lamp tilted: water-ripple light moving on the wall"),
        ("0133",2.2,4.7,"tap: colour switches warm to cyan to purple"),
        ("0133",6.5,8.0,"light off: clear ripple-glass body"),
        ("0131",4.0,6.0,"purple ripple wash up the wall and flower ceiling"),
        ("0134",31.0,32.8,"blue ripples on wall"),
        ("0134",34.5,36.1,"purple ripples"),
        ("0134",39.5,41.0,"green ripples"),
        ("0134",43.2,44.5,"blue-violet ripples"),
        ("0134",47.0,48.5,"pink ripples")]
def render(name="owp", w=1080, h=1920):
    f = "".join(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1[v{i}];" for i,(s,a,b,_) in enumerate(SEGS))
    f += "".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[out]"
    cmd = ["ffmpeg","-v","error","-y"]
    for s,_,_,_ in SEGS: cmd += ["-i", f"{D}/IMG_{s}.MOV"]
    os.makedirs("out",exist_ok=True); out=f"out/{name}_v1.mp4"
    cmd += ["-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset","medium","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out]
    subprocess.run(cmd,check=True)
    json.dump({"segs":SEGS,"expected":round(sum(b-a for _,a,b,_ in SEGS),2)},open(f"out/{name}_v1.json","w")); print(out)
if __name__=="__main__": render()
