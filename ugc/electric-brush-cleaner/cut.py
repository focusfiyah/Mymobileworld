"""Electric USB brush cleaner (Grace edit, 2026-12-29): hard-cut Grace's HD originals (1080x1920 HEVC HLG, rotated), silent (she adds music).
python3 cut.py [draft|final] -> out/brush_<tag>.mp4"""
import subprocess, sys, json, os
SEGS=[  # (file,start,end) s, edit order
 ("0254",82.4,83.7),   # hook: brush spins in the water, blue light on
 ("0254",4.6,5.8),     # pour water into the cup
 ("0257",5.0,6.2),     # grey silicone lid / pad rack
 ("0257",9.4,10.6),    # brushes stand in the lid, cup base in hand
 ("0254",37.0,38.2),   # black brush spinning, blue glow
 ("0256",92.4,93.6),   # grey cleaning pad rinsed under the tap
 ("0257",43.9,44.9),   # power button, brushes in the cleaner
 ("0254",152.0,153.0), # dirty water: what came off the brush
 ("0255",29.9,30.9),   # clean fluffy brush
 ("0257",56.3,57.4),   # all brushes stored on the counter, cable to the wall
]
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=saturation=0.96"
def render(tag,preset):
    ins=[];f=""
    for i,(n,a,b) in enumerate(SEGS):
        ins+=["-ss",str(a),"-t",str(round(b-a,3)),"-i",f"orig/{n}.mov"]
        f+=f"[{i}:v]fps=30,{TM},scale=1080:1920:flags=lanczos,setsar=1,setpts=PTS-STARTPTS[v{i}];"
    f+="".join(f"[v{i}]" for i in range(len(SEGS)))+f"concat=n={len(SEGS)}:v=1:a=0[out]"
    out=f"out/brush_{tag}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",f,"-map","[out]","-an","-c:v","libx264","-preset",preset,"-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-threads","4",out],check=True)
    json.dump({"segs":[(a,b) for _,a,b in SEGS],"files":[n for n,_,_ in SEGS],"expected":round(sum(b-a for _,a,b in SEGS),2)},open(f"out/brush_{tag}.json","w")); print(out)
if __name__=="__main__":
    os.makedirs("out",exist_ok=True); t=sys.argv[1] if len(sys.argv)>1 else "draft"
    render(t,"veryfast" if t=="draft" else "medium")
