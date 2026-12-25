"""Real shots for cut V2: calmest window per slot, camera locked by per-frame affine (work/aff.npy, 270x480 @30), short cuts. -> work/r*.mp4 + work/real.json"""
import subprocess,numpy as np,cv2,json,sys
from concurrent.futures import ThreadPoolExecutor
O='/tmp/claude-0/s/325667813103/scratchpad/liapu/orig.mp4';A=np.load('work/aff.npy');Lp=np.load('work/lap.npy');w,h=270,480;cv2.setNumThreads(1)
# start, end, [search ranges], extra punch-in, slow push
P=[(0,.93,[(24.6,27.4)],1,0),(.93,1.87,[(28,31)],1,0),(1.87,2.8,[(35,36.8)],1,0),(2.8,3.74,[(33.6,35.2)],1,0),
(3.74,4.6,[(18.9,20.2)],1,.05),(4.6,5.45,[(84,88)],1,.06),(5.45,6.29,[(31.9,33.4)],1,0),
(9.98,11.35,[(12.9,15)],1,0),(11.35,12.85,[(93.0,94.52)],1,.06),
(13.88,15.02,[(101.85,103.1)],1,0),
(17.54,18.45,[(139.0,140.1)],1,0),(18.45,19.35,[(140.1,141.15)],1,0),
(19.35,20.3,[(15.9,17.6)],1,0),(20.3,21.15,[(105,108)],1,0),(21.15,21.95,[(9.4,10.9)],1,0),(21.95,22.8,[(98,101)],1,.05),
(22.8,23.75,[(20.2,21.6)],1,.05),(23.75,24.6,[(79.6,81.5)],1,.05),(24.6,25.45,[(111,115)],1,0),(25.45,26.3,[(59.6,61.2)],1,0),(26.3,27.18,[(78.2,79.5)],1,.05),
(27.18,28.2,[(8.0,9.4)],1,0),(28.2,29.05,[(18.35,19.25)],1,.05),(29.05,30.33,[(103.4,105)],1,0),
(30.33,31.6,[(11.1,12.9)],1,.03),(31.6,32.6,[(91.95,92.98)],1,.04)]
C=np.array([[0,0,1],[w,0,1],[0,h,1],[w,h,1]]).T.astype(float)
def chain(s,n):
    m=s+n//2;T={m:np.eye(3)}
    for i in range(m,s+n-1): T[i+1]=A[i]@T[i]
    for i in range(m-1,s-1,-1): T[i]=np.linalg.inv(A[i])@T[i+1]
    return [np.linalg.inv(T[i]) for i in range(s,s+n)]     # frame -> mid frame
def zoom(ts):
    d=0
    for t in ts:
        if not np.isfinite(t).all(): return 9
        P_=t@C;d=max(d,(np.abs(P_-C)[0]/w).max(),(np.abs(P_-C)[1]/h).max())
    return 1/(1-2*d) if d<.45 else 9
def plan(k):
    a,z,R,p,push=P[k];n=round(z*30)-round(a*30);best=(99,)
    for lo,hi in R:
        for s in range(int(lo*30),max(int(lo*30)+1,int(hi*30)-n+1)):
            if s+n>=len(A): continue
            q=zoom(chain(s,n));q2=q+(.3 if Lp[s:s+n].min()<20 else 0)
            if q2<best[0]: best=(q2,s,n,q)
    return best
def render(k):
    _,s,n,q=PL[k];a,z,R,p,push=P[k];ts=chain(s,n)
    if k==10: ts=[np.eye(3)]*n;q=1.03
    q=max(q,1.02)*p;K=4
    r=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{s/30:.4f}","-i",O,"-vf","fps=30,scale=1080:1920","-frames:v",str(n),"-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
    o=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","eq=brightness=0.02:contrast=1.03,format=yuv420p,setsar=1","-c:v","libx264","-preset","veryfast","-crf","15","-threads","2",f"work/r{k:02d}.mp4"],stdin=subprocess.PIPE)
    S=np.diag([K,K,1.]);Si=np.diag([1/K,1/K,1.]);cy=960-(140 if p>1 else 0);cx=540-(110 if p>1 else 0)
    for i in range(n):
        f=np.frombuffer(r.stdout.read(1080*1920*3),np.uint8).reshape(1920,1080,3)
        zz=q*(1+push*i/n);Z=np.array([[zz,0,540-zz*cx],[0,zz,960-zz*cy],[0,0,1]])
        o.stdin.write(cv2.warpAffine(f,(Z@S@ts[i]@Si)[:2],(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).tobytes())
    o.stdin.close();o.wait();r.wait()
with ThreadPoolExecutor(4) as e: PL=list(e.map(plan,range(len(P))))
for k,x in enumerate(PL): print(k,P[k][0],f"src {x[1]/30:.2f}-{(x[1]+x[2])/30:.2f} zoom {x[3]:.2f}")
sel=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else range(len(P))
if sel!=[-1]:
    with ThreadPoolExecutor(3) as e: list(e.map(render,sel))
json.dump([[P[k][0],P[k][1],PL[k][1]/30,(PL[k][1]+PL[k][2])/30] for k in range(len(P))],open('work/real.json','w'))
