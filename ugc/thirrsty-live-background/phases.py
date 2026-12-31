"""Moon-free night loop + one see-through picture per moon phase (the app lays the right one on top)."""
import loop,moon,cv2,numpy as np,datetime as D,subprocess,os
s=dict(loop.S["moon"]);s.pop("moon");loop.S["moonsky"]=s;loop.run("moonsky")
subprocess.run("ffmpeg -nostdin -v error -y -i loops/moonsky.mp4 -vf scale=720:-2:flags=lanczos -c:v libx264 -crf 25 -maxrate 1800k -bufsize 3600k -pix_fmt yuv420p -movflags +faststart -an page/bg/moonsky.mp4 && ffmpeg -nostdin -v error -y -i page/bg/moonsky.mp4 -frames:v 1 -q:v 3 page/bg/moonsky.jpg",shell=True,check=True)
N=["new","waxcres","first","waxgib","full","wangib","last","wancres"];deg=[180,225,270,315,0,45,90,135]
for n,g in zip(N,deg):
    t=moon.FULL+D.timedelta(days=g/360*moon.SYN);m,a=moon.disc(t,256);al=np.clip(m.max(2),0,1)
    c=np.where(al[...,None]>.004,m/np.maximum(al[...,None],.004),0)
    cv2.imwrite(f"page/bg/m_{n}.png",np.dstack([np.clip(c*255,0,255),al*255]).astype(np.uint8));print(n,round(float(moon.lit(t))*100),"% lit",os.path.getsize(f"page/bg/m_{n}.png")//1024,"KB")
t=D.datetime(2026,12,29,0,tzinfo=D.timezone.utc);print("tonight",round(moon.phase(t)))
