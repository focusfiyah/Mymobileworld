import subprocess,numpy as np,cv2,json,sys
def run(f):
    b=subprocess.run(["ffmpeg","-v","error","-i",f,"-vf","scale=270:480","-pix_fmt","gray","-f","rawvideo","-"],capture_output=True).stdout;F=np.frombuffer(b,np.uint8).reshape(-1,480,270);v=[]
    for a,c in zip(F,F[1:]):
        if np.abs(a.astype(int)-c).mean()>18: v.append(np.nan);continue
        p=cv2.goodFeaturesToTrack(a,150,.01,6);q,s,_=cv2.calcOpticalFlowPyrLK(a,c,p,None);g=s.ravel()==1;M,_=cv2.estimateAffinePartial2D(p[g],q[g],ransacReprojThreshold=1.);P=M@np.array([135,240,1]);v.append(np.hypot(P[0]-135,P[1]-240)*4*30)
    return np.array(v)
AI=[(6.29,9.98),(12.85,13.88),(15.02,17.54)]
for f in sys.argv[1:]:
    v=run(f);t=np.arange(len(v))/30;m=np.ones(len(v),bool)
    for a,z in AI: m&=~((t>=a-.05)&(t<z))
    r=v[m];print(f,"real shots: median px/s",round(np.nanmedian(r)),"p90",round(np.nanpercentile(r,90)),"share over 150:",f"{np.nanmean(r>150):.0%}")
