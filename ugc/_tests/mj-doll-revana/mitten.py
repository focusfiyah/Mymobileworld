"""Free fix: turn the AI's finger bumps into rounded mitten hands. Per frame: skin blobs low in the frame ->
smoothed outline (closing + convex-ish rounding) -> fill the gaps with the hand's own skin colour and shading."""
import cv2, numpy as np, sys
from track import frames
def fix(f):
    b,g,r=[f[...,i].astype(int) for i in range(3)]
    H,W=f.shape[:2]
    skin=((r>110)&(r>b+30)&(r>g+8)).astype(np.uint8); skin[:int(H*0.35)]=0
    n,lab,st,cen=cv2.connectedComponentsWithStats(skin); out=f.astype(np.float32)
    dark=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)<70
    for side in (0,1):
        ids=[i for i in range(1,n) if st[i,4]>200 and ((cen[i][0]<W/2)==(side==0))]
        if not ids: continue
        hand=np.isin(lab,ids).astype(np.uint8)
        ys,xs=np.nonzero(hand); w=xs.max()-xs.min()+1
        kk=int(w*0.45)|1
        reg=cv2.morphologyEx(hand,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(kk,kk)))
        reg=(cv2.GaussianBlur(reg.astype(np.float32),(0,0),w*0.08)>0.5)&~dark
        gap=(reg&(hand==0)).astype(np.uint8)*255
        base=cv2.inpaint(f,gap,7,cv2.INPAINT_TELEA) if gap.any() else f
        m=reg.astype(np.float32); sg=max(3.0,w*0.07)                # normalized blur inside the hand only
        bf=base.astype(np.float32)
        smooth=cv2.GaussianBlur(bf*m[...,None],(0,0),sg)/np.maximum(cv2.GaussianBlur(m,(0,0),sg),1e-3)[...,None]
        grain=f.astype(np.float32)-cv2.GaussianBlur(f.astype(np.float32),(0,0),0.7)
        fill=smooth+0.5*grain*(reg[...,None]>0)
        a=cv2.GaussianBlur(reg.astype(np.float32),(7,7),0)[...,None]
        out=out*(1-a)+fill*a
    return out.clip(0,255).astype(np.uint8)
if __name__=="__main__":
    F=frames(sys.argv[1]); W,H=F[0].shape[1],F[0].shape[0]
    o=cv2.VideoWriter(sys.argv[2],cv2.VideoWriter_fourcc(*"mp4v"),24,(W,H))
    for f in F: o.write(fix(f))
    o.release()
