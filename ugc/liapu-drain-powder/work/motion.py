import subprocess,numpy as np,cv2,json
O='/tmp/claude-0/s/325667813103/scratchpad/liapu/orig.mp4';w,h,f=180,320,15
b=subprocess.run(["ffmpeg","-v","error","-i",O,"-vf",f"fps={f},scale={w}:{h}","-pix_fmt","gray","-f","rawvideo","-"],capture_output=True).stdout
F=np.frombuffer(b,np.uint8).reshape(-1,h,w);R=[]
for a,c in zip(F,F[1:]):
    p=cv2.goodFeaturesToTrack(a,150,.01,6);m=(99,9,0)
    if p is not None and len(p)>8:
        q,s,_=cv2.calcOpticalFlowPyrLK(a,c,p,None);g=s.ravel()==1
        M,_=cv2.estimateAffinePartial2D(p[g],q[g],ransacReprojThreshold=1.5) if g.sum()>6 else (None,None)
        if M is not None:
            cx=M@np.array([w/2,h/2,1]);m=(float(np.hypot(cx[0]-w/2,cx[1]-h/2)),float(abs(np.hypot(M[0,0],M[1,0])-1)*100),float(cv2.Laplacian(c,cv2.CV_64F).var()))
    R.append(m)
R=np.array(R);np.save('work/mot.npy',R)
# speed in px/s at 1080 wide; list steady runs
sp=np.convolve(R[:,0],np.ones(3)/3,'same')*f*6
i=0
while i<len(sp):
    j=i
    while j<len(sp) and sp[j]<110 and R[j,1]<1.2: j+=1
    if j-i>=0.7*f: print(f"{i/f:6.1f}-{j/f:6.1f}  {(j-i)/f:4.1f}s speed {sp[i:j].mean():4.0f} drift {abs(R[i:j,0].sum())*6:4.0f} sharp {R[i:j,2].mean():.0f}")
    i=max(j,i+1)
print("V1 windows:",[(a,round(float(sp[int(a*f):int(z*f)].mean()))) for a,z in((23.6,27.3),(32.8,35.3),(91.2,94),(102.6,103.7),(138.55,140.3),(12,15.4),(18.4,20.8),(73,75),(77,80.1),(7.8,10))])
