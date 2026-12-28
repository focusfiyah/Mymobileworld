"""App files: phone videos for the website folder, one moon per night (30, glow baked in), posters, the asset map."""
import moon,cv2,numpy as np,datetime as D,shutil,os
K="sunny cloudy afternoon sunset moon night cloudynight rainday rainnight storm snowday snownight fog".split()
for k in K:
    s="moonsky" if k=="moon" else k
    shutil.copy(f"page/bg/{s}.mp4",f"app/assets/sky/{k}.mp4");shutil.copy(f"page/bg/{s}.jpg",f"app/assets/sky/{k}.jpg")
N=30;d=130;W=d*5;yy,xx=np.mgrid[0:W,0:W];r=np.hypot(xx-W/2+.5,yy-W/2+.5)/d
for i in range(N):
    t=moon.FULL+D.timedelta(days=(((i+.5)/N+.5)%1)*moon.SYN);l=float(moon.lit(t));m,a=moon.disc(t,d)
    g=(np.exp(-(r/1.1)**2)*.2+np.exp(-(r/1.5)**2)*.08)*l*np.clip((2.45-r)/.5,0,1)
    A=g.astype(np.float32);C=np.repeat(g[...,None],3,2).astype(np.float32)*np.float32([.98,.95,.92]);s=slice(W//2-d//2,W//2-d//2+d)
    k=np.clip(m.max(2),0,1);C[s,s]=m+C[s,s]*(1-k[...,None]);A[s,s]=k+A[s,s]*(1-k)
    c=np.where(A[...,None]>.002,C/np.maximum(A[...,None],.002),1)
    cv2.imwrite(f"app/assets/sky/moon{i:02d}.png",np.dstack([np.clip(c*255,0,255),A*255]).astype(np.uint8))
b="// Made by appmedia.py. Everything ships inside the app: no downloads, works offline.\n"
b+="export const VIDEOS = {\n"+"".join(f"  {k}: require('../../assets/sky/{k}.mp4'),\n" for k in K)+"} as const;\n\nexport const POSTERS = {\n"+"".join(f"  {k}: require('../../assets/sky/{k}.jpg'),\n" for k in K)+"} as const;\n\n// 30 nights, new moon first.\nexport const MOONS = [\n"+"".join(f"  require('../../assets/sky/moon{i:02d}.png'),\n" for i in range(N))+"];\n"
open("app/src/sky/skyAssets.ts","w").write(b)
