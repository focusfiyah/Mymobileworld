# track phone screen corners in stock 9787494 from t=0.6 to 2.4 @30fps (LK + affine), output full-res quads
import cv2,numpy as np,subprocess,json
W,H=1080,1920
def rd(f,ss,t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-vf',f'fps=30,scale={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,H,W,3)
F=rd('stock/9787494.mp4',0.6,4.2);g=[cv2.cvtColor(x,cv2.COLOR_BGR2GRAY) for x in F]
q=np.float32([[490,377],[728,226],[1080,834],[850,925]]) # TL TR BR BL at t=.6
Q=[q]
m=np.zeros_like(g[0]);cv2.fillConvexPoly(m,q.astype(int),255);m=cv2.dilate(m,np.ones((41,41)))
p=cv2.goodFeaturesToTrack(g[0],300,0.004,8,mask=m)
for k in range(1,len(g)):
    n,s,_=cv2.calcOpticalFlowPyrLK(g[k-1],g[k],p,None,winSize=(31,31),maxLevel=4)
    a=s.ravel()==1;A,inl=cv2.estimateAffinePartial2D(p[a],n[a],ransacReprojThreshold=2)
    Q.append(cv2.transform(Q[-1][None],A)[0].astype(np.float32))
    m=np.zeros_like(g[0]);cv2.fillConvexPoly(m,Q[-1].astype(int),255);m=cv2.dilate(m,np.ones((41,41)))
    p=cv2.goodFeaturesToTrack(g[k],300,0.004,8,mask=m)
json.dump([x.tolist() for x in Q],open('cut/quad.json','w'))
o=[]
for k in (0,20,45,65,85,108):
    v=F[min(k,len(F)-1)].copy();cv2.polylines(v,[Q[min(k,len(Q)-1)].astype(int)],True,(0,255,255),4);o.append(cv2.resize(v[100:1100],(400,370)))
cv2.imwrite('work/track.png',np.hstack(o));print(len(F))
