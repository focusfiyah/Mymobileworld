import subprocess,sys,numpy as np
w,h=270,480
raw=subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-vf",f"fps=15,scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
f=np.frombuffer(raw,np.uint8).reshape(-1,h,w,3).astype(int)
b=(f[...,2]>170)&(f[...,0]<150)&(f[...,2]-f[...,1]>70)&(f[...,2]-f[...,0]>40)
c=b.sum((1,2)); bad=[round(i/15,2) for i,x in enumerate(c) if x>5]
print("ICON_OK" if not bad else f"ICON_FOUND {bad[:10]}")
