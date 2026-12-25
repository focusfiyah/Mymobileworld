import cv2, numpy as np, sys
def head(img, dark=70):
    g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY); h,w=g.shape
    m=(g<dark).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m); i=1+np.argmax(st[1:,4]); m=(lab==i)
    rows=np.nonzero(m.any(1))[0]; top=rows[0]
    widths=[(m[y].nonzero()[0].min(),m[y].nonzero()[0].max()) for y in range(top,top+int(h*0.5))]
    W=[b-a for a,b in widths]
    ref=np.median(W[5:int(len(W)*0.15)+6])
    neck=next(i for i in range(10,len(W)) if W[i]>ref*1.6)
    mid=[widths[i] for i in range(int(neck*0.3),int(neck*0.7))]
    l=np.median([a for a,b in mid]); r=np.median([b for a,b in mid])
    return dict(top=int(top),neck=int(top+neck),l=float(l),r=float(r))
if __name__=="__main__":
    print("src",head(cv2.imread("blank_front.jpg")))
    cap=cv2.VideoCapture("S_bad_blank.mp4"); i=0
    while True:
        ok,f=cap.read()
        if not ok: break
        if i%24==0: print(i,head(f))
        i+=1
