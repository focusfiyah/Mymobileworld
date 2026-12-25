"""Thirrsty ad rough cut. build.py SCENE... renders cut/seg/<scene>.mp4 ; free, no paid calls."""
import cv2,numpy as np,subprocess,sys,json,os
W,H,FPS=1080,1920,30
cv2.setNumThreads(1)
def rd(f,ss,t,vf=None,w=W,h=H,sp=1.0):
    vf=vf or f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h}"
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(ss),'-t',str(t*sp+.2),'-i',f,'-vf',f"setpts=PTS/{sp},fps={FPS},{vf}",'-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True)
    a=np.frombuffer(r.stdout,np.uint8).reshape(-1,h,w,3); n=int(round(t*FPS)); assert len(a)>=n-1,(f,len(a),n)
    return a[:n] if len(a)>=n else np.concatenate([a,a[-1:]])
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def zoom(im,z,cx=.5,cy=.5):
    M=np.float32([[z,0,W*cx*(1-z)],[0,z,H*cy*(1-z)]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR)
def crop169(cx,h=1080,w=1920):  # vertical crop centred at cx (0..1)
    cw=int(h*9/16)//2*2; x=int(np.clip(cx*w-cw/2,0,w-cw)); return f"crop={cw}:{h}:{x}:0,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.5"
def grade(im,b=1.0,g=1.0,s=1.0):
    x=im.astype(np.float32)/255; x=np.power(x,1/g)*b
    if s!=1: l=x.mean(2,keepdims=True); x=l+(x-l)*s
    return np.clip(x*255,0,255).astype(np.uint8)
def write(name,frames):
    os.makedirs('cut/seg',exist_ok=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',f'cut/seg/{name}.mp4'],stdin=subprocess.PIPE)
    n=0; N=round(T[name][1]*FPS)-round(T[name][0]*FPS)
    for f in frames:
        if n<N: p.stdin.write(f.tobytes());n+=1
    while n<N: p.stdin.write(f.tobytes());n+=1
    p.stdin.close();p.wait();print(name,n,flush=True)
# ---- app screen: crop the status bar, sharpen, hide private bits
REC='ref/app_rec_hd.mp4'; SW,SH=680,1388  # Drive original 592x1280; 2x the 340x694 units used below
def app(ss,t,sp=1.0): return rd(REC,ss,t,f"crop=592:1208:0:70,scale={SW}:{SH}:flags=lanczos",SW,SH,sp)
def rr(w,h,r):
    m=np.zeros((h*2,w*2),np.uint8); r*=2
    cv2.rectangle(m,(r,0),(w*2-r,h*2),255,-1);cv2.rectangle(m,(0,r),(w*2,h*2-r),255,-1)
    for c in((r,r),(w*2-r-1,r),(r,h*2-r-1),(w*2-r-1,h*2-r-1)): cv2.circle(m,c,r,255,-1)
    return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def device(scr,pw):
    ph=int(pw*SH/SW); b=int(pw*.028); s=cv2.resize(scr,(pw,ph),interpolation=cv2.INTER_LANCZOS4)
    s=np.clip(s.astype(np.float32)*1.3-cv2.GaussianBlur(s,(0,0),1.3).astype(np.float32)*.3,0,255)
    s=np.clip((s/255)**.88*255*1.06,0,255)
    ow,oh=pw+2*b,ph+2*b; r=int(pw*.13)
    out=np.zeros((oh,ow,3),np.float32); out[:]=(70,112,148); rim=rr(ow-6,oh-6,r+b-3)[...,None]; out[3:-3,3:-3]=out[3:-3,3:-3]*(1-rim)+np.float32((12,10,10))*rim
    m=rr(pw,ph,r)[...,None]; out[b:b+ph,b:b+pw]=out[b:b+ph,b:b+pw]*(1-m)+s*m
    return out,rr(ow,oh,r+b)
def place(bg,dev,a,cx,cy,ang=0,sc=1.0,tilt=0.0):
    h,w=a.shape; src=np.float32([[0,0],[w,0],[w,h],[0,h]]); q=(src-[w/2,h/2])*sc
    q[:,0]*=np.cos(tilt); d=1+np.sin(tilt)*(src[:,0]-w/2)/w*.35; q=q*d[:,None]
    c,s=np.cos(ang),np.sin(ang); q=q@np.float32([[c,s],[-s,c]])+[cx,cy]
    M=cv2.getPerspectiveTransform(src,q.astype(np.float32))
    A=cv2.warpPerspective(a,M,(W,H),flags=cv2.INTER_AREA)[...,None]; D=cv2.warpPerspective(dev*a[...,None],M,(W,H),flags=cv2.INTER_LINEAR)
    sh=cv2.GaussianBlur(cv2.resize(A[...,0],(W//4,H//4)),(0,0),14); sh=cv2.resize(np.roll(sh,10,0),(W,H))[...,None]*.6
    return np.clip(bg.astype(np.float32)*(1-sh)*(1-A)+D,0,255).astype(np.uint8)
def blur(im,s=16,d=.55):
    x=cv2.resize(im,(W//6,H//6),interpolation=cv2.INTER_AREA); x=cv2.GaussianBlur(x,(0,0),s/6); return np.clip(cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC)*d,0,255).astype(np.uint8)
def whip(im,p):  # motion blur 0..1 (vertical)
    k=int(p*160)|1
    return im if k<3 else cv2.blur(im,(1,k))
B='ref/promo_beach.mp4';C='ref/promo_couple.mp4'; b=lambda ss,t,cx,sp=1:rd(B,ss,t,crop169(cx),sp=sp); c=lambda ss,t,cx,sp=1:rd(C,ss,t,crop169(cx,720,1280),sp=sp)
# ---- scenes: (name, start, end)
T=json.load(open('cut/times.json'))
D=lambda n:T[n][1]-T[n][0]
def hook():
    n=int(round(D('hook')*FPS)); F=rd('stock/9787494.mp4',.6,D('hook')); Q=np.float32(json.load(open('cut/quad.json')))
    Q=np.stack([cv2.GaussianBlur(Q[:,i,:].astype(np.float32),(1,5),0) for i in range(4)],1)
    cw,ch=1080,1920; S=np.float32([[0,0],[cw,0],[cw,ch],[0,ch]])
    # fake "feed": soft anonymous cards, cold light
    rng=np.random.default_rng(4); feed=np.zeros((ch*4,cw,3),np.float32); feed[:]=(62,48,40)
    y=40
    while y<ch*4-700:
        hh=int(rng.integers(420,820)); col=np.float32([1.12,1.0,.92])*float(rng.uniform(85,175)); cv2.rectangle(feed,(50,y),(cw-50,y+hh),col.tolist(),-1); cv2.circle(feed,(130,y+hh+70),40,(170,150,140),-1); cv2.rectangle(feed,(200,y+hh+50),(700,y+hh+90),(150,130,120),-1); y+=hh+170
    feed=cv2.GaussianBlur(feed,(0,0),16)
    land=b(4.84,1.0,.5)
    out=[]; ts=np.arange(n)/FPS
    steps=[.25,.95,1.55]  # thumb flicks
    for k in range(n):
        t=ts[k]; q=Q[min(k,len(Q)-1)]; f=F[k]
        g=sm((t-T['glow'])/.45); p=float(np.clip((t-T['dive'])/(D('hook')-.2-T['dive']),0,1))**2.4
        off=int(sum(sm((t-s)/.4) for s in steps)*760); scr=feed[off:off+ch].copy()
        if t>=T['glow']:
            jf=min((t-T['glow'])/(D('hook')-T['glow'])*28,28); j=int(jf); a_=jf-j; L=land[j].astype(np.float32)*(1-a_)+land[j+1].astype(np.float32)*a_
            gold=np.float32((70,170,255)); L2=L*(1-.55*(1-p)*0)+gold*.35*np.exp(-((t-T['glow']-.25)/.22)**2); scr=scr*(1-g)+L2*g
        # night grade of the room, screen light spill
        x=f.astype(np.float32)/255; skin=np.clip(((x[...,2]-x[...,0])*255-10)/12,0,1)*np.clip((x[...,2]*255-78)/16,0,1)
        room=x*np.float32((.62,.50,.42))*.72
        cx,cy=q.mean(0); yy,xx=np.ogrid[:H,:W]; r2=((xx-cx)**2+(yy-cy)**2)/(520.**2); sp=np.exp(-r2)[...,None].astype(np.float32)
        lc=np.float32((.60,.50,.44))*(1-g)+np.float32((.30,.72,1.15))*g; room=room+x*sp*lc*(.75+1.3*g)
        room=np.clip(room*255,0,255)
        # dive: map quad -> growing quad that ends past the frame edges
        full=np.float32([[-40,-70],[W+40,-70],[W+40,H+70],[-40,H+70]]); 
        # keep it a camera move: scale about phone centre, unrotate as it grows
        z=1.42+.16*sm(t/T['dive']); q=q.astype(np.float32); qz=q*z-np.float32([.90*W,.10*H])*(z-1); qi=(qz+(full-qz)*p).astype(np.float32)
        Hm=cv2.getPerspectiveTransform(q,qi); R=cv2.warpPerspective(room,Hm,(W,H),borderMode=cv2.BORDER_REPLICATE) 
        sk=cv2.warpPerspective(skin.astype(np.float32),Hm,(W,H))
        Hs=cv2.getPerspectiveTransform(S,qi); C_=cv2.warpPerspective(scr,Hs,(W,H),flags=cv2.INTER_LINEAR)
        mk=rr(270,480,34); mk=cv2.resize(mk,(cw,ch)); A=cv2.warpPerspective(mk,Hs,(W,H)); 
        sk=cv2.GaussianBlur(sk,(0,0),1.6)*(1-sm(p*3)); A=(A*(1-sk))[...,None]
        o=R*(1-A)+C_*A*(.92+.08*g)
        if g>0:  # bloom around the screen
            bl=cv2.resize(A[...,0],(W//8,H//8)); bl=cv2.resize(cv2.GaussianBlur(bl,(0,0),16),(W,H))[...,None]; o=o+bl*np.float32((40,125,215))*.55*g*(1-p)*(1-A*.6)
        out.append(np.clip(o,0,255).astype(np.uint8))
    return out
def simple(F,z0=1.0,z1=1.06,cx=.5,cy=.5,win=0,**g):
    n=len(F)
    for k,f in enumerate(F):
        o=zoom(f,z0+(z1-z0)*k/max(n-1,1),cx,cy)
        if g:o=grade(o,**g)
        if win and k<win: o=whip(o,1-(k+1)/win)
        yield o
def beach():
    n1=.62
    yield from simple(b(6.45,D('beach')*.5,.52),1.0,1.08); yield from simple(b(9.25,D('beach')*.5,.62),1.0,1.10,g=1.25,b=1.1)
def roof(): yield from simple(rd('stock/7502833.mp4',12.35,D('roof')),1.75,1.83,.45,.07,win=4,s=1.05)
def lounge():
    d=D('lounge'); yield from simple(rd('stock/6395970.mp4',2,d*.5),1.0,1.07,win=4,g=1.15); yield from simple(rd('stock/6174610.mp4',11.0,d*.5),1.02,1.10,.5,.35,g=1.2)
def disc1():  # app: city chips
    n=int(round(D('disc1')*FPS)); bg=rd('stock/41412854.mp4',6.0,D('disc1')); a=app(178.5,D('disc1'),0.9)
    for k in range(n):
        t=k/FPS; e=1-(1-min(t/.5,1))**3; dv,m=device(a[k],690)
        yield place(blur(bg[k],14,.62),dv,m,W/2,H/2+30+(1-e)*1270,ang=.02*(1-e)-.01+.006*t,tilt=.30-.12*t,sc=.94+.03*t)
def clubs():
    d=D('clubs'); yield from simple(rd('stock/41412854.mp4',6.05,d),1.0,1.08,win=4,g=1.12)
def disc2():
    n=int(round(D('disc2')*FPS)); bg=c(30.4,D('disc2'),.42); a=app(181.0,D('disc2'),1.05)
    for k in range(n):
        t=k/FPS; dv,m=device(a[k],720); yield place(blur(bg[k],14,.62),dv,m,W/2,H/2+30,ang=.0,tilt=-.28+.14*t,sc=.96+.03*t)
def mic():  # push in on the gold mic
    d=D('mic'); n=int(round(d*FPS)); bg=rd('stock/6395970.mp4',8,d); a=app(191.3,d,0.8)
    for k in range(n):
        t=k/FPS; dv,m=device(a[k],700); e=sm(t/1.1); sc=.96+.62*e
        # Discover mic at screen (300,206): keep it drifting to centre
        ox=(300/340-.5)*700*sc; oy=(206/694-.5)*700*694/340*sc
        cx=W/2*(1-e)+(W*.70-ox)*e; cy=(H/2+30)*(1-e)+(H*.40-oy)*e
        o=place(blur(bg[k],14,.7),dv,m,cx,cy,tilt=.22*(1-e),sc=sc); 
        r=(t-.95)/.6
        if r>0:
            q_=r%1; X,Y=int(cx+ox),int(cy+oy); ov=o.copy(); cv2.circle(ov,(X,Y),int(52+95*q_),(90,195,255),8,cv2.LINE_AA); o=cv2.addWeighted(ov,.9*(1-q_),o,1-.9*(1-q_),0)
        yield whip(o,1-(k+1)/4) if k<4 else o
def mic2():
    d=D('mic2'); n=int(round(d*FPS)); bg=rd('stock/6174610.mp4',4,d); a=app(194.5,d,1.4)
    for k in range(n):
        t=k/FPS; dv,m=device(a[k],720); yield place(blur(bg[k],14,.7),dv,m,W/2,H/2+30,tilt=.2-.16*t,sc=.96+.04*t)
def bar(): yield from simple(b(.86,D('bar'),.25),1.0,1.07,win=4)
def qr():
    import qrcode
    d=D('qr'); n=int(round(d*FPS)); bg=b(2.4,min(d,.9),.5); fr=app(234.4,.2)[0].copy()
    # outside the popup is blurred (name + email); the QR is swapped for one that opens thirrsty.com; id line hidden
    w=(fr.min(2)>225).astype(np.uint8); w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((51,51))); N,_,st,_=cv2.connectedComponentsWithStats(w); i=1+int(np.argmax(st[1:,4])); x,y,ww,hh=[int(round(v/2)) for v in st[i,:4]]
    up=3; big=cv2.resize(fr,(340*up,694*up),interpolation=cv2.INTER_LANCZOS4); top=int((y-72)*up)
    keep=big[top:int((y+hh+34)*up),int(8*up):int(332*up)].copy(); big=cv2.GaussianBlur(big,(0,0),26); big[top:top+keep.shape[0],int(8*up):int(332*up)]=keep
    q=qrcode.QRCode(border=2,box_size=20,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data('https://thirrsty.com'); q.make(); im=np.array(q.make_image().convert('RGB')); im=cv2.resize(im,((ww-10)*up,(hh-10)*up),interpolation=cv2.INTER_AREA)
    cv2.rectangle(big,((x+4)*up,(y+4)*up),((x+ww-4)*up,(y+hh-4)*up),(255,255,255),-1); big[(y+5)*up:(y+5)*up+im.shape[0],(x+5)*up:(x+5)*up+im.shape[1]]=im
    idy=(y+hh+6)*up; pc=big[(y+hh+3)*up,(x+4)*up].tolist(); cv2.rectangle(big,((x+10)*up,idy),((x+ww-10)*up,idy+24*up),pc,-1)
    cv2.imwrite('work/qr_screen.png',big)
    dv,m=device(big,720)
    for k in range(n):
        t=k/FPS; e=1-(1-min(t/.45,1))**3; j=int(k*(len(bg)-1)/max(n-1,1))
        yield place(blur(bg[j],14,.8),dv,m,W/2,H/2+30+(1-e)*1300,ang=.05*(1-e),tilt=-.26+.13*t,sc=.96+.05*t)
def disc_bar(): yield from simple(c(11.1,D('disc_bar'),.50),1.0,1.06,g=1.1)
def golive():
    d=D('golive'); n=int(round(d*FPS)); bg=b(9.1,d,.5,.85); a=app(8.2,d)
    for k in range(n):
        t=k/FPS; e=1-(1-min(t/.45,1))**3; s=a[k].copy(); s[784:]=0; nm=np.zeros(s.shape[:2],np.uint8); nm[420:466,44:352]=255; s=cv2.inpaint(s,nm,5,cv2.INPAINT_TELEA)   # nothing below the composer
        dv,m=device(s,860); o=place(grade(bg[k],b=.9,g=1.15),dv,m,W/2,1080+860*694/340/2-120+(1-e)*1000,sc=1.0+.03*t)
        # pulse ring on the red Go live button (screen ~269,258)
        r=(t-.55)/.55
        if r>0:
            sc=1.0+.03*t; X=int(W/2+(269/340-.5)*860*sc); Y=int(1080+860*694/340/2-120+(258-347)/340*860*sc)
            for q_ in (r%1,): 
                ov=o.copy(); cv2.ellipse(ov,(X,Y),(int(105+90*q_),int(48+80*q_)),0,0,360,(80,90,255),7,cv2.LINE_AA); al=.9*(1-q_); o=cv2.addWeighted(ov,al,o,1-al,0)
        yield o
def crew():
    d=D('crew'); yield from simple(b(11.92,min(d,.95),.66,.8) if d<1.2 else b(11.92,d*.55,.66,.8),1.0,1.06,win=4,g=1.3,b=1.1); 
    if d>=1.2: yield from simple(b(6.95+.05,d*.45,.52,.8),1.02,1.08,g=1.1)
def ride1(): yield from simple(c(28.5,D('ride1'),.59),1.0,1.05,win=4,g=1.05)
def ride2(): yield from simple(rd('stock/18138660.mp4',5.0,D('ride2'),sp=1.3),1.05,1.25,.55,.72,g=1.2)
def stop1(): yield from simple(rd('stock/41412854.mp4',8.0,D('stop1')),1.0,1.10,.6,.4,win=4,g=1.15)
def start2(): yield from simple(c(30.15,D('start2'),.43),1.0,1.08,g=1.05)
def end():
    from PIL import Image,ImageDraw,ImageFont
    d=D('end'); n=int(round(d*FPS)); bg=rd('stock/6395970.mp4',12,d)
    L=cv2.imread('brand/logo-hero.png')[292:732]; L=cv2.resize(L,(1270,int(1270*440/1024)),interpolation=cv2.INTER_LANCZOS4); x0=(1270-W)//2-0; L=L[:,x0:x0+W].astype(np.float32)
    fe=np.ones(L.shape[:2],np.float32); ey=90; ramp=np.linspace(0,1,ey); fe[:ey]*=ramp[:,None]; fe[-ey:]*=ramp[::-1][:,None]; ex=60; rx=np.linspace(0,1,ex); fe[:,:ex]*=rx; fe[:,-ex:]*=rx[::-1]; L=np.clip(L*1.35,0,255)*fe[...,None]
    im=Image.new('RGB',(W,H)); dr=ImageDraw.Draw(im)
    fp=[l.split(':')[0] for l in subprocess.run("fc-list | grep -i 'Inter Display' | grep -i -E 'SemiBold|Medium' | grep -vi italic; fc-list | grep -i inter | head -1",shell=True,capture_output=True,text=True).stdout.splitlines()][0]
    ft=ImageFont.truetype(fp,68)
    try: ft.set_variation_by_name('SemiBold')
    except Exception: pass
    for i,s in enumerate(("Stop Scrolling.","Start Experiencing.")):
        dr.text((W/2,1105+i*88),s,font=ft,fill=(248,220,160),anchor='mm')
    tx=np.array(im)[...,::-1].astype(np.float32)
    ap=cv2.imread('brand/app-store-badge.png',-1); gp=cv2.imread('brand/google-play-badge.png',-1)
    if gp.shape[2]==3: gp=np.dstack([gp,np.full(gp.shape[:2],255,np.uint8)])
    ys,xs=np.where(gp[...,3]>40); gp=gp[ys.min():ys.max()+1,xs.min():xs.max()+1]
    hh=118; ap=cv2.resize(ap,(int(ap.shape[1]*hh/ap.shape[0]),hh),interpolation=cv2.INTER_AREA); gp=cv2.resize(gp,(int(gp.shape[1]*hh/gp.shape[0]),hh),interpolation=cv2.INTER_AREA)
    tot=ap.shape[1]+gp.shape[1]+34; bx=(W-tot)//2; BL=np.zeros((H,W,4),np.float32); by=1290
    BL[by:by+hh,bx:bx+ap.shape[1]]=ap; BL[by:by+hh,bx+ap.shape[1]+34:bx+tot]=gp
    for k in range(n):
        t=k/FPS; o=blur(bg[k],10,.42).astype(np.float32)
        e=sm(t/.35); z=1.05-.05*e+.012*t; M=np.float32([[z,0,W/2*(1-z)],[0,z,(645/2)*(1-z)]]); l=cv2.warpAffine(L,M,(W,L.shape[0])); y=400; o[y:y+L.shape[0]]=255-(255-o[y:y+L.shape[0]])*(1-l*e/255)
        o=255-(255-o)*(1-tx/255*sm((t-.12)/.3)); a=BL[...,3:]/255*sm((t-.35)/.3); o=o*(1-a)+BL[...,:3]*a
        yield np.clip(o,0,255).astype(np.uint8)
for s in sys.argv[1:]: write(s,globals()[s]())
