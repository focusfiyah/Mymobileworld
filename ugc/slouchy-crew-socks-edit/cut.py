"""6 Pairs Women's Slouchy Crew Socks (Grace edit, 2026-12-16): hard-cut Grace's real footage, 7-20 s, silent
(she adds music herself: group msg 559 "I will have music in the background ensure all aspects of product features show").
Source: her HD original b91c144b...mov (Drive 1L6rzSVF19P5vFJaCuBQ3xY7z88zaN908, HEVC 1080x1920 60 fps, 75 s) -> orig/socks_orig.mov.
Run: python3 cut.py v1 orig/socks_orig.mov"""
import subprocess, sys, json, os
# (start, end) in seconds of Grace's 52 s video, in edit order; one product feature per shot
SEGS = [
  (3.95,5.2),    # hook: the six-pair colour stack in her hands
  (13.6,15.0),  # taupe thick ribbed cable knit
  (16.4,17.8),  # black / white / taupe layered, textures side by side
  (21.8,23.2),  # brown / white / black colours
  (25.4,26.8),  # grey / brown / white colours
  (38.2,39.8),  # taupe sock full length (tall slouchy crew)
  (42.2,43.6),  # sock standing: heel and foot
  (52.0,53.6),  # white cuff folded: the slouch
  (1.0*60+0.8,1.0*60+2.4),  # brown cuff fold, thick rib
  (69.2,70.6),  # grey pair close
]
def render(tag, src, preset="medium"):
    os.makedirs("out/seg",exist_ok=True); lst=[]
    for i,(a,b) in enumerate(SEGS):
        o=f"out/seg/{tag}_{i}.mp4"; lst.append(o)
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",src,"-t",str(round(b-a,3)),"-vf","fps=30,scale=1080:1920:flags=lanczos,setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","16","-pix_fmt","yuv420p","-threads","2",o],check=True)
    open(f"out/seg/{tag}.txt","w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in lst))
    out=f"out/socks_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/seg/{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","2",out],check=True)
    json.dump({"src":src,"segs":SEGS,"expected":round(sum(b-a for a,b in SEGS),2)},open(f"out/socks_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True)
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else "medium")
