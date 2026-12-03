"""Per-frame head box for a dark blank-head doll on a locked-off clip. Writes JSON [{cx,top,w,h,ang}] per frame."""
import cv2, numpy as np, json, sys, os
MINY=float(os.environ.get("MINY","0.15")); MAXW=float(os.environ.get("MAXW","0.45"))
def frames(p):
    cap=cv2.VideoCapture(p); F=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        F.append(f)
    return F
def head(f, prev=None, thr=40):
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); v=hsv[...,2]
    dark=(v<thr).astype(np.uint8)*255
    dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    H,W=v.shape
    # body seed: darkest big blob around the frame centre-bottom band
    win=np.zeros_like(dark)
    if prev is None: win[int(H*MINY):int(H*0.75),int(W*0.25):int(W*0.75)]=1
    else:
        y0=max(0,prev["top"]-60); x0=max(0,int(prev["cx"]-prev["w"]*2.5)); x1=int(prev["cx"]+prev["w"]*2.5)
        win[y0:y0+int(prev["h"]*3.5),x0:x1]=1
    dark=dark*win
    n,lab,st,cen=cv2.connectedComponentsWithStats(dark)
    best=None
    for i in range(1,n):
        x,y,w,h,a=st[i]
        if a<400 or w>W*MAXW or y<H*MINY: continue
        cx=x+w/2; ref=W/2 if prev is None else prev["cx"]
        if abs(cx-ref)>(W*0.3 if prev is None else max(60,prev["w"]*1.2)): continue
        if prev is not None and abs(y-prev["top"])>max(80,prev["h"]): continue
        score=-y   # topmost dark blob near the doll = the head
        if best is None or score>best[0]: best=(score,i)
    if best is None: return None
    m=(lab==best[1]).astype(np.uint8)
    ys=np.where(m.any(1))[0]; top=ys[0]
    # walk down: head = rows until width shrinks to a neck then grows (shoulders)
    widths=[]; cols=[]
    for y in range(top,min(top+260,H)):
        xs=np.where(m[y])[0]
        if len(xs)==0: widths.append(0); cols.append((0,0)); continue
        # take the run that contains the previous centre
        runs=np.split(xs,np.where(np.diff(xs)>1)[0]+1)
        c=cols[-1] if cols and cols[-1][1]>0 else (xs.mean(),1)
        r=min(runs,key=lambda r:abs(r.mean()-c[0]))
        widths.append(len(r)); cols.append((r.mean(),len(r)))
    widths=np.array(widths,float)
    hw=widths[:80].max()
    neck=None
    for k in range(30,len(widths)):
        if widths[k]>1.45*hw: neck=k; break
    if neck is None: neck=int(hw*1.45)
    hh=max(12,min(neck,len(cols)))
    region=m[top:top+hh]
    pts=np.column_stack(np.where(region))
    cy,cxp=pts.mean(0)
    # tilt: centre of the top third vs centre of the middle third of the head rows (arms excluded by the run walk)
    c=np.array([cols[k][0] for k in range(hh)])
    a3=c[:max(3,hh//3)].mean(); b3=c[hh//3:2*hh//3].mean()
    ang=float(np.degrees(np.arctan2(a3-b3,hh/3)))
    cxp=float(c[:2*hh//3].mean())
    return {"cx":float(cxp),"cy":float(top+cy),"top":int(top),"w":float(hw),"h":int(hh),"ang":float(ang)}
if __name__=="__main__":
    F=frames(sys.argv[1]); out=[]; prev=None
    for f in F:
        h=head(f,prev); out.append(h); prev=h or prev
    json.dump(out,open(sys.argv[2],"w"))
    print(len(out),"frames;",sum(o is None for o in out),"missing")
