"""Plush Heart Pillow (Grace edit, 2026-12-26): hard-cut Grace's real footage, 7-20 s, silent (she adds music), no text.
Sources: orig/IMG_0128/0129/0130.MOV (HEVC 1080x1920 after rotation). Run: python3 cut.py d1 [preset]"""
import subprocess, sys, json, os
S28,S29,S30="orig/IMG_0128.MOV","orig/IMG_0129.MOV","orig/IMG_0130.MOV"
# (file, start, end) in edit order; one product feature per shot
SEGS = [
  (S28,2.0,3.6),    # whole heart shape on the stool, wide
  (S28,13.2,14.8),  # hand presses the plush, soft fur
  (S29,16.0,17.5),  # side profile, thick shape
  (S30,3.0,4.5),    # front heart, leopard print
  (S30,7.0,8.5),    # hand sinks into pillow
  (S28,6.4,7.9),    # heart in the room, mirror behind
  (S29,21.0,22.5),  # close leopard fur
  (S29,24.8,26.3),  # closing wide heart
]
def clip(src,a,b,preset):
    os.makedirs("out/clips",exist_ok=True); p=f"out/clips/c_{os.path.basename(src)}_{a}_{b}_{preset}.mp4"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",src,"-t",str(round(b-a,3)),"-vf","fps=30,scale=1080:1920:flags=lanczos,setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-threads","4",p],check=True)
    return p
def render(tag,preset="medium"):
    ps=[clip(s,a,b,preset) for s,a,b in SEGS]
    open(f"out/list_{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    out=f"out/ph_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/list_{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"segs":[(a,b) for _,a,b in SEGS],"expected":round(sum(b-a for _,a,b in SEGS),2)},open(f"out/ph_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True); render(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else "medium")
