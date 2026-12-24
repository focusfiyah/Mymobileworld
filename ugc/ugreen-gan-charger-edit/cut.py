"""UGREEN GaN charger (Grace edit, 2026-12-16): hard-cut Grace's HD original (1080x1920 HEVC 60 fps), silent (she adds music).
python3 cut.py [draft|final]  -> out/ugreen_<tag>.mp4"""
import subprocess, sys, json, os
SRC="orig/orig.mov"
SEGS=[  # (start,end) s of her 49.8 s video, edit order
 (23.5,24.9),  # hook: the 3 ports (2 USB-C + 1 USB-A)
 (0.5,1.55),    # box front: N Series GaN Fast Charger 30W
 (3.0,4.2),    # box close-up, 300% faster / 8-layer safe charging text
 (7.0,8.2),    # opening the box
 (13.0,14.2),  # charger out of the wrap
 (21.6,22.8),  # UGREEN logo front
 (28.3,29.5),  # ports, second angle
 (33.8,35.0),  # compact cube in hand
 (38.0,39.2),  # fold-out plug prongs
 (41.0,42.2),  # back label: ratings/certifications
 (46.8,47.75),  # turning to the side port
]
def render(tag,preset):
    f="".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,setsar=1[v{i}];" for i,(a,b) in enumerate(SEGS))
    f+="".join(f"[v{i}]" for i in range(len(SEGS)))+f"concat=n={len(SEGS)}:v=1:a=0[out]"
    out=f"out/ugreen_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",SRC,"-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"src":SRC,"segs":SEGS,"expected":round(sum(b-a for a,b in SEGS),2)},open(f"out/ugreen_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True); t=sys.argv[1] if len(sys.argv)>1 else "draft"
    render(t,"veryfast" if t=="draft" else "medium")
