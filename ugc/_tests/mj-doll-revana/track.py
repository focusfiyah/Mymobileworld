"""Camera-move tracking for the face paste: features on the doll's body + head outline, frame to frame
optical flow, chained similarity transforms, then a smooth polynomial fit over time (a push-in is smooth)."""
import cv2, numpy as np
def frames(p):
    cap=cv2.VideoCapture(p); F=[]
    while True:
        ok,f=cap.read()
        if not ok: return F
        F.append(f)
def doll_mask(f):
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); m=(g<70).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(m); i=1+np.argmax(st[1:,4])
    return cv2.dilate((lab==i).astype(np.uint8)*255,np.ones((25,25),np.uint8))
def track(F,deg=3):
    A=[np.eye(3)]; prev=cv2.cvtColor(F[0],cv2.COLOR_BGR2GRAY)
    for f in F[1:]:
        cur=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
        p0=cv2.goodFeaturesToTrack(prev,600,0.01,6,mask=doll_mask(F[len(A)-1]))
        p1,st,_=cv2.calcOpticalFlowPyrLK(prev,cur,p0,None,winSize=(31,31),maxLevel=4)
        ok=st[:,0]==1
        M,inl=cv2.estimateAffinePartial2D(p0[ok],p1[ok],method=cv2.RANSAC,ransacReprojThreshold=2)
        A.append(np.vstack([M,[0,0,1]])@A[-1]); prev=cur
    # params: scale, tx, ty (rotation ~0 for a push-in) -> smooth fit
    s=np.array([np.sqrt(a[0,0]**2+a[1,0]**2) for a in A]); tx=np.array([a[0,2] for a in A]); ty=np.array([a[1,2] for a in A])
    t=np.arange(len(A)); fit=lambda v: np.polyval(np.polyfit(t,v,deg),t)
    S,TX,TY=fit(s),fit(tx),fit(ty)
    return [np.array([[S[i],0,TX[i]],[0,S[i],TY[i]],[0,0,1]]) for i in range(len(A))], (s,tx,ty)
