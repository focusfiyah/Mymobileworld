"""26-Letter Alphabet Flashcards (Grace edit, 2026-12-26): hard-cut Grace's real footage, silent (she adds music), $0.
Sources orig/IMG_0179/0180/0181.MOV (HEVC 1920x1080 + rotation -90 = 1080x1920 portrait, 30 fps). Run: python3 cut.py d1 [preset]"""
import subprocess, sys, json, os
S={"79":"orig/IMG_0179.MOV","80":"orig/IMG_0180.MOV","81":"orig/IMG_0181.MOV"}
# (source, start, end) in edit order; one product feature per shot
SEGS=[
 ("81",10.2,11.3),  # cover, ring, in hand
 ("80",6.6,7.9),    # Aa ambulance (big letter + picture)
 ("80",13.1,14.4),  # back: Letter Aa six words
 ("81",2.9,4.2),    # stack thickness (26 cards) on ring
 ("80",20.0,21.4),  # Ee egg, flipping through
 ("80",24.0,25.2),  # back: Letter Ee words
 ("81",1.0,2.3),    # fanned colored edges
 ("80",30.0,31.3),  # Qq queen
 ("80",33.75,34.2),  # Letter Qq + Rr rabbit
 ("79",3.1,4.4),    # cover, soft close
]
def clip(k,a,b,preset):
    os.makedirs("out/clips",exist_ok=True); p=f"out/clips/c_{k}_{a}_{b}_{preset}.mp4"
    if not os.path.exists(p):
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-i",S[k],"-t",str(round(b-a,3)),"-vf","fps=30,scale=1080:1920:flags=lanczos,setsar=1","-an","-c:v","libx264","-preset",preset,"-crf","16","-pix_fmt","yuv420p","-threads","4",p],check=True)
    return p
def render(tag,preset="medium"):
    ps=[clip(k,a,b,preset) for k,a,b in SEGS]
    open(f"out/list_{tag}.txt","w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in ps))
    out=f"out/alpha_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"out/list_{tag}.txt","-an","-c:v","libx264","-preset",preset,"-crf","16","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"segs":[[a,b] for k,a,b in SEGS],"expected":round(sum(b-a for k,a,b in SEGS),2)},open(f"out/alpha_{tag}.json","w")); print(out)
if __name__=="__main__":
    render(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else "medium")
