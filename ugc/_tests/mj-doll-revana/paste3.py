import cv2, numpy as np, sys
from track import frames, track
from head import head
k=0.675
big=cv2.imread("2_doll_face.jpg").astype(np.float32)
b,g,r=[big[...,i] for i in range(3)]
m=((r>b+10)&(r>38)).astype(np.uint8)*255; m[int((440-41)/k+60):]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8)); m=cv2.dilate(m,np.ones((9,9),np.uint8))
a=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7),np.uint8)),(31,31),0).astype(np.float32)/255
S=head(cv2.imread("blank_front.jpg")); scx=(S["l"]+S["r"])/2; sw=S["r"]-S["l"]
Bm=np.array([[k,0,216-150*k],[0,k,41-60*k],[0,0,1]])
clip=sys.argv[1]; out_p=sys.argv[2]; n=int(sys.argv[3]); dy=float(sys.argv[4]) if len(sys.argv)>4 else 0
F=frames(clip)[:n]; A,_=track(F)
h0=head(F[0]); s0=(h0["r"]-h0["l"])/sw; cx=(h0["l"]+h0["r"])/2
M0=np.array([[s0,0,cx-s0*scx],[0,s0,h0["top"]+dy-s0*S["top"]],[0,0,1]])@Bm
W,H=F[0].shape[1],F[0].shape[0]; out=cv2.VideoWriter(out_p,cv2.VideoWriter_fourcc(*"mp4v"),24,(W,H)); mx=0
for i,f in enumerate(F):
    M=A[i]@M0; mx=max(mx,M[0,0])
    w=cv2.warpAffine(big,M[:2],(W,H),flags=cv2.INTER_AREA if M[0,0]<1 else cv2.INTER_CUBIC)
    aa=cv2.warpAffine(a,M[:2],(W,H))[...,None]
    ff=f.astype(np.float32)
    w=cv2.GaussianBlur(w,(0,0),0.8)                    # match the clip's softness
    hp=ff-cv2.GaussianBlur(ff,(0,0),2.0)               # the clip's own fabric grain on the head
    w=w+0.8*hp
    out.write((ff*(1-aa)+w*aa).clip(0,255).astype(np.uint8))
out.release(); print("max enlargement",round(mx,2),"frames",len(F))
