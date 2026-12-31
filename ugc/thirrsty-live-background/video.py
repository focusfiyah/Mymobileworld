"""Preview video: each scene 1.3 s clean, then the app fades in on top. One part per scene (parallel), then joined."""
import subprocess as S,os
from concurrent.futures import ThreadPoolExecutor as P
from playwright.sync_api import sync_playwright
K="sunny cloudy afternoon sunset moon night cloudynight rainday rainnight storm snowday snownight fog".split()
import json;L={k:v["label"] for k,v in json.load(open("scenes.json")).items()}
os.makedirs("work/ov",exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium");g=b.new_page(viewport=dict(width=1080,height=1920));g.goto("file://"+os.path.abspath("overlay.html"))
    for k in K:g.evaluate("k=>{document.getElementById('u').innerHTML=appUI(k)}",k);g.wait_for_timeout(120);g.screenshot(path=f"work/ov/{k}.png",omit_background=True)
    b.close()
D=3.3;F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def r(k):
    f=f"[1]format=rgba,fade=in:st=1.35:d=0.35:alpha=1[u];[0]drawtext=fontfile={F}:text='{L[k]}':fontsize=58:fontcolor=white:borderw=3:bordercolor=black@0.55:x=(w-tw)/2:y=h*0.72:enable='lt(t,1.35)'[v];[v][u]overlay=shortest=1,format=yuv420p"
    S.run(["ffmpeg","-nostdin","-v","error","-y","-stream_loop","-1","-i",f"loops/{k}.mp4","-loop","1","-framerate","30","-i",f"work/ov/{k}.png","-filter_complex",f,"-t",str(D),"-r","30","-c:v","libx264","-threads","1","-preset","veryfast","-crf","24","-an",f"work/ov/{k}.mp4"],check=True)
with P(4) as p:list(p.map(r,K))
open("work/ov/l.txt","w").write("".join(f"file '{k}.mp4'\n" for k in K))
S.run("ffmpeg -nostdin -v error -y -f concat -safe 0 -i work/ov/l.txt -c copy -movflags +faststart page/preview.mp4",shell=True,check=True)
print(os.path.getsize("page/preview.mp4")/1e6,"MB")
