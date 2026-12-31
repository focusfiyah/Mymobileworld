"""One seamless 1080x1920 loop: lock the skyline (OpenCV), crossfade end into start, mute. loop.py NAME..."""
import cv2,json,sys,subprocess,numpy as np,os
W,H=1080,1920;FPS=30;XF=1.0
S=json.load(open("scenes.json"))
def frames(p,ss,n):
    vf=f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
    q=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-ss",str(ss),"-i",p,"-t",str(n/FPS+.2),"-vf",vf,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE)
    o=[]
    while len(o)<n:
        b=q.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        o.append(np.frombuffer(b,np.uint8).reshape(H,W,3))
    q.kill();return o
def lock(F,band):
    m=np.zeros((H,W),np.uint8);m[int(band[0]*H):int(band[1]*H)]=255
    g0=cv2.cvtColor(F[0],cv2.COLOR_BGR2GRAY);p0=cv2.goodFeaturesToTrack(g0,600,.01,12,mask=m)
    A=[np.eye(3)];pts=p0.copy();src=p0.copy();gp=g0
    for f in F[1:]:                       # follow the same points frame to frame (windows repeat, so never jump far)
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
        p,st,_=cv2.calcOpticalFlowPyrLK(gp,g,pts,None,winSize=(31,31),maxLevel=4)
        bk,s2,_=cv2.calcOpticalFlowPyrLK(g,gp,p,None,winSize=(31,31),maxLevel=4)
        ok=(st[:,0]==1)&(s2[:,0]==1)&(np.abs(bk-pts).reshape(-1,2).max(1)<.7)
        if ok.sum()>=40:pts,src=p[ok],src[ok]
        else:pts=p
        M,inl=cv2.estimateAffinePartial2D(src,pts,method=cv2.RANSAC,ransacReprojThreshold=3)
        A.append(np.vstack([M,[0,0,1]]));gp=g
    print("   tracked",len(src),"inliers",int(inl.sum()),"end shift px",np.round(A[-1][:2,2],1),"scale",round(float(np.hypot(A[-1][0,0],A[-1][1,0])),4))
    # centre: map to the median pose to waste least edge
    med=A[len(A)//2];mi=np.linalg.inv(med);T=[m@mi for m in A]   # median-pose -> frame
    # smallest zoom keeping every frame inside
    z=1.0
    for z in np.arange(1.0,1.6,.005):
        C=np.array([[1/z,0,W/2*(1-1/z)],[0,1/z,H/2*(1-1/z)],[0,0,1]])
        q=np.float32([[[0,0]],[[W-1,0]],[[0,H-1]],[[W-1,H-1]]])
        if all((lambda r:(r[...,0].min()>=-1 and r[...,1].min()>=-1 and r[...,0].max()<=W and r[...,1].max()<=H))(cv2.perspectiveTransform(q,t@C)) for t in T):break
    return [cv2.warpAffine(f,(t@C)[:2],(W,H),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE) for f,t in zip(F,T)],z
def run(k):
    s=S[k];x=int(XF*FPS);n=int(s["len"]*FPS)+x
    F=frames(f"stock/raw/{s['id']}.mp4",s["ss"],n);z=1
    if s["band"]:F,z=lock(F,s["band"])
    if s.get("crop"):                    # zoom toward a corner to drop something at the edge
        c,ax,ay=s["crop"];w,h=int(W/c),int(H/c);X,Y=int((W-w)*ax),int((H-h)*ay)
        F=[cv2.resize(f[Y:Y+h,X:X+w],(W,H),interpolation=cv2.INTER_LANCZOS4) for f in F]
    if s.get("snow"):                    # real falling-snow footage, screened on top
        N=frames(f"stock/raw/{s['snow']}.mp4",1.0,len(F));lo=float(np.median(N[0]))
        F=[(255-(255-f.astype(np.float32))*(255-np.clip((q.astype(np.float32)-lo-8)*1.5,0,235))/255).astype(np.uint8) for f,q in zip(F,N)]
    n=len(F)-x
    if s.get("moon"):
        import moon;F=moon.add(F,s["moon"])
    if s["band"]:                        # how far the skyline still moves between the two ends of the fade
        b0,b1=[int(v*H) for v in s["band"]];g=[cv2.cvtColor(F[i][b0:b1],cv2.COLOR_BGR2GRAY).astype(np.float32) for i in (0,n)]
        (dx,dy),r=cv2.phaseCorrelate(g[0],g[1],cv2.createHanningWindow(g[0].shape[::-1],cv2.CV_32F));print(f"   ghost offset {dx:.2f},{dy:.2f}px resp={r:.2f}")
    out=[]
    for i in range(n):
        f=F[i]
        if i<x:                      # frame i blends from the tail (n+i) into the head
            a=(i+.5)/x;f=cv2.addWeighted(F[n+i],1-a,f,a,0)
        if s.get("sway"):                # filmed from a boat: ease sky+buildings back and forth (no parallax ghost), water keeps looping
            yb,amp=int(s["sway"]*H),n*.45;u=amp*(1-np.cos(2*np.pi*i/n))/2;j=int(u);w=u-j
            up=cv2.addWeighted(F[j],1-w,F[j+1],w,0) if w>.01 else F[j]
            k_=np.clip((np.arange(H)-yb)/24+.5,0,1).astype(np.float32)[:,None,None];f=(up*(1-k_)+f*k_).astype(np.uint8)
        out.append(f)
    os.makedirs("loops",exist_ok=True)
    q=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-preset","slow","-crf",str(s.get("crf",25)),"-maxrate","4M","-bufsize","6M","-pix_fmt","yuv420p","-movflags","+faststart","-an",f"loops/{k}.mp4"],stdin=subprocess.PIPE)
    for f in out:q.stdin.write(f.tobytes())
    q.stdin.close();q.wait()
    d=[np.abs(out[i].astype(int)-out[(i+1)%n]).mean() for i in range(0,n)]
    print(f"{k} n={n} {n/FPS:.1f}s zoom={z:.3f} step median={np.median(d):.2f} max={max(d):.2f} seam={d[-1]:.2f} size={os.path.getsize(f'loops/{k}.mp4')/1e6:.2f}MB",flush=True)
if __name__=="__main__":
    for k in sys.argv[1:]:run(k)
