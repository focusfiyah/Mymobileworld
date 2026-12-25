import subprocess,numpy as np,cv2,json
from concurrent.futures import ThreadPoolExecutor
O='/tmp/claude-0/s/325667813103/scratchpad/liapu/orig.mp4';w,h,f=270,480,30
b=subprocess.run(["ffmpeg","-v","error","-i",O,"-vf",f"fps={f},scale={w}:{h}","-pix_fmt","gray","-f","rawvideo","-"],capture_output=True).stdout
F=np.frombuffer(b,np.uint8).reshape(-1,h,w);cv2.setNumThreads(1)
def aff(i):
    a,c=F[i],F[i+1];p=cv2.goodFeaturesToTrack(a,200,.01,6);I=np.eye(3)
    if p is None or len(p)<8: return I*np.nan
    q,s,_=cv2.calcOpticalFlowPyrLK(a,c,p,None);g=s.ravel()==1
    if g.sum()<8: return I*np.nan
    M,_=cv2.estimateAffinePartial2D(p[g],q[g],ransacReprojThreshold=1.0)
    if M is None: return I*np.nan
    I[:2]=M;return I
with ThreadPoolExecutor(4) as e: A=np.array(list(e.map(aff,range(len(F)-1))))
np.save('work/aff.npy',A);L=np.array([cv2.Laplacian(x,cv2.CV_64F).var() for x in F]);np.save('work/lap.npy',L)
C=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]]).T.astype(float)
def need(s,n):
    m=s+n//2;D=0;T=np.eye(3)
    for i in range(m,s+n-1):
        T=A[i]@T;P=np.linalg.inv(T)@C if np.isfinite(T).all() else np.full((3,4),np.nan);D=max(D,np.abs(P-C)[:2].max(1)[0]/w,np.abs(P-C)[1].max()/h) if np.isfinite(P).all() else 9
    T=np.eye(3)
    for i in range(m-1,s-1,-1):
        if not np.isfinite(A[i]).all(): return 9
        T=np.linalg.inv(A[i])@T;P=np.linalg.inv(T)@C;D=max(D,np.abs(P-C)[0].max()/w,np.abs(P-C)[1].max()/h)
    return D
for name,a,z in [("tap wide",23.4,25.2),("tap close",25.2,28),("water B",28,31.6),("drain water",31.9,34.5),("drain water close",34.5,37.8),("bottle A",6.5,9.5),("bottle B",9.5,12.5),("bottle C",12.5,15),("bottle D",15,17.6),("tub+tap 18",17.8,22.6),("tub knob",58.8,62),("tub 70",68.9,75),("tub 76",75.5,82),("drain dry",83.4,88),("label",90.8,94.5),("powder",94.7,101.7),("water on powder",101.9,108),("foam",108,137),("rinse",138.2,141.1)]:
    n=int(.95*f);C2=[(need(s,n),round(s/f,2),round(L[s:s+n].mean())) for s in range(int(a*f),int(z*f)-n,3)]
    C2.sort();o=[]
    for x in C2:
        if all(abs(x[1]-y[1])>=.95 for y in o): o.append(x)
        if len(o)==4: break
    print(f"{name:18s}",[(t,f"{1/(1-2*d):.2f}x" if d<.3 else 'bad',l) for d,t,l in o])
