"""Free: blank-face reference of a doll for Revana (its likeness filter refuses the printed face): the whole head becomes
plain black fabric, like the back of the real doll's head; the real printed face is pasted back after the clip. Legs are
stretched toward the real long floppy ones.
  python3 tools/blank.py SHEET.jpg NAME [leg_stretch]  -> refs/front_NAME.jpg face_NAME.jpg blank_NAME.jpg mask_NAME.png"""
import cv2, numpy as np, sys
sheet=cv2.imread(sys.argv[1]); sheet=cv2.resize(sheet,(2752,int(sheet.shape[0]*2752/sheet.shape[1])),interpolation=cv2.INTER_CUBIC) if sheet.shape[1]!=2752 else sheet; name=sys.argv[2]; st=float(sys.argv[3]) if len(sys.argv)>3 else 1.8
P=sheet[:,0:688]; gp=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY).astype(float)
cand=[y for y in range(380,800) if gp[y].min()>150 and gp[y].std()<12]
split=cand[len(cand)//2] if cand else 545
front=P[split:].copy(); face=P[:split].copy()
cv2.imwrite(f"refs/front_{name}.jpg",front); cv2.imwrite(f"refs/face_{name}.jpg",face)
H,W=front.shape[:2]; f=front.astype(np.float32)
bgc=np.median(np.concatenate([f[:20,:20].reshape(-1,3),f[:20,-20:].reshape(-1,3)]),0)
doll=(np.linalg.norm(f-bgc,axis=2)>38).astype(np.uint8)
doll=cv2.morphologyEx(doll,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); doll=cv2.morphologyEx(doll,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
n,lab,s,_=cv2.connectedComponentsWithStats(doll); doll=(lab==1+np.argmax(s[1:,4])).astype(np.uint8)
rows=np.nonzero(doll.any(1))[0]; top,bot=int(rows[0]),int(rows[-1])
wid=np.array([doll[y].sum() for y in range(H)])
ref=np.median(wid[top+20:top+90])
neck=next((y for y in range(top+110,bot) if wid[y]>ref*1.55),None)
if neck is not None:
    head=np.zeros_like(doll); head[top:neck]=doll[top:neck]
else:   # light outfit (white doll): the body is too close to the backdrop, so the head = dark hair + face skin blob
    fb0=f.astype(int); hs=((cv2.cvtColor(front,cv2.COLOR_BGR2GRAY)<90)|((fb0[...,2]>fb0[...,0]+18)&(fb0[...,2]>70))).astype(np.uint8)
    hs[top+int((bot-top)*0.35):]=0; hs=cv2.morphologyEx(hs,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)))
    n3,l3,s3,_=cv2.connectedComponentsWithStats(hs); head=(l3==1+np.argmax(s3[1:,4])).astype(np.uint8)
    neck=int(np.nonzero(head.any(1))[0].max()); doll=np.maximum(doll,head)
xs=np.nonzero(doll[top+20:top+90].any(0))[0]; cxh=(xs.min()+xs.max())//2
band=np.zeros_like(head); band[:,max(0,int(cxh-ref*0.62)):int(cxh+ref*0.62)]=1; head=head*band
cnt,_=cv2.findContours(head,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); head=np.zeros_like(head); cv2.drawContours(head,cnt,-1,1,-1)   # fill face holes
# keep the collar/neckline of the outfit: stop the fill where the outfit colour starts in the centre column
cv2.imwrite(f"refs/mask_{name}.png",head*255)
g=cv2.cvtColor(front,cv2.COLOR_BGR2GRAY)
hp=f[(head>0)&(g<np.percentile(g[head>0],15))]; col=np.median(hp,0); col=col.mean()*0.35+col*0.65
fill=np.ones_like(f)*col
yy=(np.arange(H)[:,None]-top)/max(1,neck-top); fill*=(1.12-0.25*yy)[...,None].clip(0.85,1.12)   # soft top-lit shading
best=None
for y in range(top,neck-40,4):
    for x in range(0,W-40,4):
        p=g[y:y+40,x:x+40]
        if head[y:y+40,x:x+40].all():
            sc=p.mean()+3*p.std()
            if best is None or sc<best[0]: best=(sc,y,x)
pf=f[best[1]:best[1]+40,best[2]:best[2]+40]; grain=pf-cv2.GaussianBlur(pf,(0,0),1.2)
gt=np.tile(grain,(H//40+1,W//40+1,1))[:H,:W]; fill+=0.0*gt+np.random.default_rng(2).normal(0,2.0,fill.shape)
a=cv2.GaussianBlur(head.astype(np.float32),(0,0),1.5)
# below the head: also cover leftover skin (chin/neck print) in the centre, fading out by 45 px under the neck
fb=f.astype(int); sk=((fb[...,2]>fb[...,0]+18)&(fb[...,2]>70)&(fb[...,1]>0.62*fb[...,2])).astype(np.uint8)
sk=cv2.morphologyEx(sk,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))).astype(np.float32)
sk[:neck]=0; sk[neck+45:]=0; sk[:, :W//2-90]=0; sk[:, W//2+90:]=0
a=np.maximum(a,cv2.GaussianBlur(sk,(0,0),4))
a=(a*np.maximum(doll,cv2.erode(head,np.ones((3,3),np.uint8))))[...,None]
blank=np.clip(f*(1-a)+fill*a,0,255).astype(np.uint8)
gap=[y for y in range(top+int((bot-top)*0.5),top+int((bot-top)*0.8)) if not doll[y,W//2-4:W//2+4].any()]
crotch=gap[0] if gap else top+int((bot-top)*0.60)
import os
if os.environ.get('CROTCH'): crotch=int(os.environ['CROTCH']); bot=int(os.environ.get('BOT',bot))
last=min(bot-crotch+6,H-crotch)
legs2=cv2.resize(blank[crotch:crotch+last],(W,int(last*st)),interpolation=cv2.INTER_CUBIC)
bg=np.full((60,W,3),bgc,np.uint8)
out=np.vstack([blank[:crotch],legs2,bg]); cv2.imwrite(f"refs/blank_{name}.jpg",out,[cv2.IMWRITE_JPEG_QUALITY,95])
print(name,"split",split,"top",top,"neck",neck,"crotch",crotch,"out",out.shape)
