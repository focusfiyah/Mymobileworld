"""Michael Jackson Women's Pajama Set (Grace edit, 2026-12-16): hard-cut Grace's real footage, 7-20 s, silent (she adds music).
Source: her HD original 5030dc76...mov (Drive 1SXcBOwzA1oawXlf8CHNY_9VI-iJC6Pc5, HEVC 1080x1920 30 fps, 49.3 s) -> orig/mj.mov.
Run: python3 cut.py v1 orig/mj.mov"""
import subprocess, sys, json, os
# (start, end, punch) one feature per shot; punch 1.0 = native, >1 = crop of native frame (alternates)
SEGS = [
  (0.0,1.8,1.0),    # hook: back print close (MJ prints, stars), turns
  (5.4,7.0,1.0),    # front reveal, full set
  (8.9,10.3,1.12),  # full length: wide-leg pants + top
  (17.2,18.8,1.0),  # waistband stretch (elastic, roomy fit)
  (23.6,25.4,1.0),  # sleeve print close, soft fabric under her hand
  (28.0,30.0,1.0),  # cuff pulled open: contrast piping + lining
  (32.8,34.0,1.12), # chest print close, front buttons
  (41.2,42.2,1.0),  # side turn (head-whip blur trimmed)
  (44.2,45.8,1.12), # walks to camera, pants print
]
def render(tag, src, preset="medium"):
    f=""
    for i,(a,b,p) in enumerate(SEGS):
        z = f"crop=iw/{p}:ih/{p},scale=1080:1920:flags=lanczos," if p>1 else "scale=1080:1920:flags=lanczos,"
        f += f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,{z}setsar=1[v{i}];"
    f += "".join(f"[v{i}]" for i in range(len(SEGS))) + f"concat=n={len(SEGS)}:v=1:a=0[out]"
    out=f"out/mj_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"src":src,"segs":[(a,b) for a,b,_ in SEGS],"expected":round(sum(b-a for a,b,_ in SEGS),2)},open(f"out/mj_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True); render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv)>3 else "medium")
