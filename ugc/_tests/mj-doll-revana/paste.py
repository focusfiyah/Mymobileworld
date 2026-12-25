import cv2, numpy as np
from head import head
src=cv2.imread("1_doll_front.jpg").astype(np.float32); m=cv2.imread("face_mask.png",0)
a=cv2.GaussianBlur(cv2.erode(m,np.ones((5,5),np.uint8)),(21,21),0).astype(np.float32)/255
S=head(cv2.imread("blank_front.jpg")); scx=(S["l"]+S["r"])/2; sw=S["r"]-S["l"]
cap=cv2.VideoCapture("S_bad_blank.mp4"); F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
H=[head(f) for f in F]
def sm(k,r=6): v=np.array([h[k] for h in H],float); return np.array([v[max(0,i-r):i+r+1].mean() for i in range(len(v))])
T,L,R=sm("top"),sm("l"),sm("r")
out=cv2.VideoWriter("pasted.mp4",cv2.VideoWriter_fourcc(*"mp4v"),24,(F[0].shape[1],F[0].shape[0]))
for i,f in enumerate(F):
    s=(R[i]-L[i])/sw; cx=(L[i]+R[i])/2
    M=np.float32([[s,0,cx-s*scx],[0,s,T[i]-s*S["top"]]])
    w=cv2.warpAffine(src,M,(f.shape[1],f.shape[0])); aa=cv2.warpAffine(a,M,(f.shape[1],f.shape[0]))[...,None]
    # match brightness of the clip's fabric
    out.write((f*(1-aa)+w*aa).clip(0,255).astype(np.uint8))
out.release()
