import cv2, numpy as np
from head import head
# source = the face close-up (1.48x the pixels of the full-body crop); big->small: xs=216+(x-150)*k, ys=41+(y-60)*k
k=0.675
big=cv2.imread("2_doll_face.jpg").astype(np.float32)
b,g,r=[big[...,i] for i in range(3)]
m=((r>b+10)&(r>38)).astype(np.uint8)*255; m[int((440-41)/k+60):]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8)); m=cv2.dilate(m,np.ones((9,9),np.uint8))
a=cv2.GaussianBlur(cv2.erode(m,np.ones((7,7),np.uint8)),(31,31),0).astype(np.float32)/255
S=head(cv2.imread("blank_front.jpg")); scx=(S["l"]+S["r"])/2; sw=S["r"]-S["l"]
Bm=np.array([[k,0,216-150*k],[0,k,41-60*k],[0,0,1]])
cap=cv2.VideoCapture("S_bad_blank.mp4"); F=[]
while True:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
F=F[:84]   # stop at 3.5 s: past this the face would be enlarged more than 1.2x
H=[head(f) for f in F]
def sm(key,rad=6): v=np.array([h[key] for h in H],float); return np.array([v[max(0,i-rad):i+rad+1].mean() for i in range(len(v))])
T,L,R=sm("top"),sm("l"),sm("r"); mx=0
out=cv2.VideoWriter("pasted2.mp4",cv2.VideoWriter_fourcc(*"mp4v"),24,(F[0].shape[1],F[0].shape[0]))
for i,f in enumerate(F):
    s=(R[i]-L[i])/sw; cx=(L[i]+R[i])/2
    M=np.array([[s,0,cx-s*scx],[0,s,T[i]-s*S["top"]],[0,0,1]])@Bm; mx=max(mx,M[0,0])
    w=cv2.warpAffine(big,M[:2],(f.shape[1],f.shape[0]),flags=cv2.INTER_AREA if M[0,0]<1 else cv2.INTER_CUBIC)
    w=cv2.GaussianBlur(w,(0,0),0.6)
    aa=cv2.warpAffine(a,M[:2],(f.shape[1],f.shape[0]))[...,None]
    out.write((f*(1-aa)+w*aa).clip(0,255).astype(np.uint8))
out.release(); print("max enlargement",round(mx,2))
