"""Longer Thirrsty cut. build60.py SCENE... -> cut/seg60/<scene>.mp4 ; times in cut/times60.json (from cut/time60.py). Reuses build.py helpers."""
import sys
src=open('cut/build.py').read().split("\nfor s in sys.argv[1:]")[0].replace('cut/times.json','cut/times60.json').replace("cut/seg/{name}","cut/seg60/{name}").replace("'cut/seg'","'cut/seg60'")
src=src.replace("land=b(4.84,1.0,.5)","land=st(8688888,5.2,D('hook')-T['glow']+.2)")
def rep(a,b):
    global src
    assert src.count(a)==1,a; src=src.replace(a,b)
rep("jf=min((t-T['glow'])/(D('hook')-T['glow'])*28,28)","jf=min((t-T['glow'])*FPS,len(land)-2)")
rep("steps=[.25,.95,1.55]","steps=[.3,1.0,1.75,2.4]")
exec(src)
st=lambda i,ss,t,sp=1.0: rd(f'stock/{i}.mp4',ss,t,sp=sp)
hook0=hook
def hook():
    for f in hook0(): yield cv2.flip(f,1)
def seq(*parts):  # (frames generator factory, share)
    for p in parts: yield from p
def fly(a,bg,pw=700,t0=.30,t1=.14,side=1,rise=True,rings=(),dim=.62,push=None):
    """app screen floating over a blurred scene; rings=[(x,y,start,end,rx,ry)] in 340x694 units; push=(x,y,zoom,t0,t1)"""
    n=len(a)
    for k in range(n):
        t=k/FPS; e=1-(1-min(t/.45,1))**3 if rise else 1; dv,m=device(a[k],pw); tl=side*(t0-t1*min(t/2.5,1.4)); sc=.96+.025*t; cx,cy=W/2,H/2+30+(1-e)*1270
        if push:
            x,y,z,a0,a1=push; q=sm((t-a0)/(a1-a0)); sc=sc+(z-sc)*q; tl*=1-q
            ox=(x/340-.5)*pw*sc; oy=(y/694-.5)*pw*694/340*sc; cx=cx*(1-q)+(W*.5-ox*.75)*q; cy=cy*(1-q)+(H*.42-oy)*q
        o=place(blur(bg[min(k,len(bg)-1)],14,dim),dv,m,cx,cy,tilt=tl,sc=sc)
        for x,y,r0,r1,rx,ry in rings:
            if r0<=t<r1:
                q=((t-r0)/.6)%1; X=int(cx+(x/340-.5)*pw*sc*np.cos(tl)); Y=int(cy+(y/694-.5)*pw*694/340*sc)
                u=pw/340*sc; ov=o.copy(); cv2.ellipse(ov,(X,Y),(int((rx+16*q)*u),int((ry+16*q)*u)),0,0,360,(90,195,255),7,cv2.LINE_AA); al=.95*(1-q); o=cv2.addWeighted(ov,al,o,1-al,0)
        yield whip(o,1-(k+1)/4) if (not rise and k<4) else o
S_=lambda i,ss,d,z0=1.0,z1=1.07,cx=.5,cy=.5,sp=1.0,**g: simple(st(i,ss,d,sp),z0,z1,cx,cy,win=4,**g)
def land1(): yield from (cv2.flip(f,1) for f in simple(st(8688888,6.85,D('land1')),1.0,1.05))
def music(): yield from S_(8041944,3.2,D('music'),1.05,1.14,.5,.35,g=1.2)
def people(): yield from S_(37742072,3.6,D('people'))
def sunset(): yield from S_(9644014,1.0,D('sunset'),1.0,1.08,g=1.05)
def sunset2(): yield from simple(b(4.98,D('sunset2'),.5),1.0,1.08)
def logo():
    yield from fly(app(3.8,D('logo'),.6),st(8041944,7,D('logo')),pw=760,dim=.95,push=(170,340,1.5,.5,2.0))
def bars(): yield from S_(41731735,8,D('bars'))
def clubs(): yield from S_(20436209,10.2,D('clubs'),1.2,1.3,.5,.5,g=1.5,b=1.2)
def lounges(): yield from S_(27890281,.6,D('lounges'),g=1.25)
def brew(): yield from S_(5847919,3.2,D('brew'),1.25,1.32,.5,.38)
def near(): 
    d=D('near'); r=T['near_open']; yield from fly(app(145.2,d,.72),st(29025308,2,d),side=-1,rings=[(61,254,.7,r-.1,40,17),(57,297,r,99,40,17)],push=(61,275,1.45,.5,1.5))
def city(n,ss,i,bs,side):
    def f(): yield from fly(app(ss,D(n),.8),st(i,bs,D(n)),side=side,rise=False,t0=.2,push=(170,120,1.12,.0,.6),dim=.8)
    return f
out0=lambda: S_(19811180,4,D('trip'),1.15,1.3,.5,.45,sp=1.6,g=1.35)
def trip(): yield from out0()
la=city('la',185.6,19811180,20,1); chi=city('chi',191.3,29025308,6,-1); hou=city('hou',196.6,19811180,34,1); man=city('man',208.6,5834556,2,-1)
def hands(): yield from S_(3402684,.6,D('hands'),1.0,1.06)
def mic(): d=D('mic'); yield from fly(app(192.1,d,.7),st(6271560,1,d),rise=False,rings=[(295,206,.7,99,20,20)],push=(295,206,1.6,.1,.9))
def friends(): d=D('friends'); yield from fly(app(112.0,d,.8),st(6395966,1,d),side=-1,push=(170,100,1.25,.4,1.6))
def crew1(): yield from S_(6395966,4.5,D('crew1'),1.0,1.07,.5,.3,g=1.15)
def walkin(): yield from S_(5847919,5.6,D('walkin'),1.0,1.08)
def pour(): yield from S_(41731735,20,D('pour'),1.1,1.18)
def crew2(): yield from S_(7804458,1.2,D('crew2'),1.08,1.16,.5,.7,g=1.1)
def cheers(): yield from S_(6271560,3.4,D('cheers'),g=1.15)
def taxi1(): yield from S_(5834556,2,D('taxi1'),1.05,1.13,.5,.65,sp=1.5,g=1.1)
def taxi2(): yield from S_(5834565,4.2,D('taxi2'),1.0,1.06,sp=1.4,g=1.1)
def drive(): yield from simple(rd('stock/18138660.mp4',.6,D('drive'),sp=1.2),1.3,1.45,.35,.75,win=4,g=1.25)
def ride3(): yield from S_(8388358,55,D('ride3'),1.05,1.13,g=1.2)
def pool(): yield from S_(10039341,3.6,D('pool'),1.35,1.45,.5,.5)
def beach2(): yield from S_(37742038,2.4,D('beach2'))
def crowd(): yield from S_(35340079,3.2,D('crowd'),g=1.35,b=1.15)
def toast(): yield from S_(37742040,1.8,D('toast'))
for s in sys.argv[1:]: write(s,globals()[s]())
