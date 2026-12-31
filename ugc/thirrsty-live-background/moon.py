"""Real moon phase: NASA LROC colour map on a lit sphere (public domain, NASA SVS CGI Moon Kit)."""
import cv2,numpy as np,datetime as D
FULL=D.datetime(2026,12,24,1,28,tzinfo=D.timezone.utc);SYN=29.530588
def phase(t):  # degrees after full: 0 full, 180 new
    return ((t-FULL).total_seconds()/86400/SYN*360)%360
def lit(t):return (1+np.cos(np.radians(phase(t))))/2
def disc(t,d):
    ss=4;n=d*ss;tex=cv2.imread("work/moontex.jpg").astype(np.float32)/255;h,w=tex.shape[:2]
    y,x=np.mgrid[0:n,0:n].astype(np.float32);x=(x+.5)/n*2-1;y=1-(y+.5)/n*2;r2=x*x+y*y;z=np.sqrt(np.clip(1-r2,0,1))
    lon=np.arctan2(x,z);lat=np.arcsin(np.clip(y,-1,1))
    c=cv2.remap(tex,((lon/np.pi/2+.5)*w).astype(np.float32),((.5-lat/np.pi)*h).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP)
    p=np.radians(phase(t));L=(-np.sin(p),0.12,np.cos(p))           # after full the right edge goes dark (northern sky)
    s=np.clip((x*L[0]+y*L[1]+z*L[2])*3,0,1)
    img=np.clip(c*1.25,0,1)*s[...,None];a=(r2<=1).astype(np.float32)
    return cv2.resize(img*a[...,None],(d,d),interpolation=cv2.INTER_AREA),cv2.resize(a,(d,d),interpolation=cv2.INTER_AREA)
def add(F,o,t=D.datetime(2026,12,29,0,0,tzinfo=D.timezone.utc)):
    H,W=F[0].shape[:2];d=o["d"];m,a=disc(t,d);cx,cy=int(o["x"]*W),int(o["y"]*H);x,y=cx-d//2,cy-d//2
    yy,xx=np.mgrid[0:H,0:W];r=np.hypot(xx-cx,yy-cy)/d
    glow=(np.exp(-(r/1.1)**2)*.16+np.exp(-(r/3.2)**2)*.09)[...,None].astype(np.float32)*np.float32([235,232,225])
    L=glow.copy();
    out=[]
    for f in F:
        g=f.astype(np.float32);g=g+L*(1-g/255)
        reg=g[y:y+d,x:x+d];g[y:y+d,x:x+d]=np.maximum(reg,reg*.0+m*np.float32([250,250,252])+reg*(1-m.max(2,keepdims=True))*1.0)
        out.append(np.clip(g,0,255).astype(np.uint8))
    return out
if __name__=="__main__":
    t=D.datetime(2026,12,29,0,0,tzinfo=D.timezone.utc);print("lit",round(float(lit(t))*100),"%")
