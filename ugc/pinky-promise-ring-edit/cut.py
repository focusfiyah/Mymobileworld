"""Pinky Promise Ring, engraved inside (Grace edit, 2026-12-16): hard-cut Grace's real footage, 7-20 s, silent
(she adds music herself: group msg 559 "I will have music in the background ensure all aspects of product features show").
Source: her HD original a39f5312...mov (Drive 19PUmQ5_DOLYWnxNPXNSEVSC6CNso08Bz, HEVC 1080x1920 60 fps, 52 s) -> orig/ring_orig.mov.
Run: python3 cut.py v1 orig/ring_orig.mov"""
import subprocess, sys, json, os
# (start, end) in seconds of Grace's 52 s video, in edit order; one product feature per shot
SEGS = [
  (8.0,10.0),    # hook: ring pinched in two fingertips, engraving inside
  (22.6,24.6),   # ring turned so the engraved words show inside the band
  (30.0,32.0),   # slides onto the pinky
  (36.0,38.0),   # worn on the pinky, hand turns
  (48.0,49.6),   # close on the thin gold band
  (51.0,52.6),   # open hand, rings on fingers
  (99.6,101.2),  # pinky out wearing it
  (104.5,106.3), # pinky-promise pose to close
]
def clip(src, a, b, preset):
    os.makedirs("out/clips",exist_ok=True)
    p=f"out/clips/c_{a}_{b}_{preset}.mp4"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",src,"-t",str(round(b-a,3)),"-vf","fps=30,scale=1080:1920:flags=lanczos,setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-threads","2",p],check=True)
    return p
def render(tag, src, preset="medium"):
    ps=[clip(src,a,b,preset) for a,b in SEGS]
    open(f"out/list_{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    out=f"out/ring_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/list_{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","2",out],check=True)
    json.dump({"src":src,"segs":SEGS,"expected":round(sum(b-a for a,b in SEGS),2)},open(f"out/ring_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True)
    render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else "medium")
