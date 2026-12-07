import cv2,json,numpy as np,sys
sys.path.insert(0,sys.path[0]); from headbox import frames
F=frames(sys.argv[1]); B=json.load(open(sys.argv[2])); t=[]
for i in range(0,len(F),12):
    f=F[i].copy(); b=B[i]
    if b: cv2.rectangle(f,(int(b["cx"]-b["w"]/2),b["top"]),(int(b["cx"]+b["w"]/2),b["top"]+b["h"]),(0,255,0),3)
    t.append(cv2.resize(f,(180,320)))
cv2.imwrite(sys.argv[3],np.hstack(t))
