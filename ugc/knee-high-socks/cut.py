"""Knee-High Socks V1: edit of Grace's original (orig/orig.mov). Muted for her music. No text. Crop x<930 (1.16x) removes the phone power icon at x~945-1000,y~750-810."""
import subprocess, sys
SRC = "orig/orig.mov"
SEGS = [
    (0.0, 1.5, "cream pattern macro"),
    (3.0, 4.8, "four colours fanned"),
    (12.0, 13.6, "black knit pattern"),
    (18.6, 20.0, "black sock stretched, 3/4 length"),
    (27.2, 28.6, "grey knit pattern"),
    (28.4, 29.6, "grey sock stretch"),
    (37.0, 38.8, "inside of cuff, soft ribbed lining"),
    (47.3, 48.3, "grey length + cuff"),
    (50.0, 51.0, "texture macro"),
    (56.0, 57.4, "four pairs stacked"),
    (62.0, 63.2, "stack in hands"),
    (64.5, 66.3, "hero stack"),
]
def render(out, preset="slow", crf="17"):
    vf = "crop=930:1653:0:133,scale=1080:1920:flags=lanczos,fps=30,setsar=1"
    parts, inputs = [], []
    for i,(a,b,_) in enumerate(SEGS):
        inputs += ["-ss",str(a),"-t",f"{b-a:.3f}","-i",SRC]
        parts.append(f"[{i}:v]{vf},setpts=PTS-STARTPTS[v{i}]")
    n=len(SEGS); dur=sum(b-a for a,b,_ in SEGS)
    fc=";".join(parts)+";"+"".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0[v]"
    subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-f","lavfi","-t",f"{dur:.3f}","-i","anullsrc=r=48000:cl=stereo","-filter_complex",fc,"-map","[v]","-map",f"{n}:a","-c:v","libx264","-preset",preset,"-crf",crf,"-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-threads","4","-movflags","+faststart","-shortest",out],check=True)
    print(out,round(dur,2),"s")
if __name__=="__main__":
    render(sys.argv[1] if len(sys.argv)>1 else "out/KneeHigh_V1.mp4", *(["veryfast","22"] if "--fast" in sys.argv else []))
