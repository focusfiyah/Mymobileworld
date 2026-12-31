import os,json,sys,urllib.request,urllib.parse,io
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw
Q=json.load(open(sys.argv[1]));name=sys.argv[2];ori=sys.argv[3] if len(sys.argv)>3 else "portrait"
H={"User-Agent":"Mozilla/5.0"}
def go(a):
    k,q=a;u="https://api.pexels.com/v1/videos/search?"+urllib.parse.urlencode(dict(query=q,orientation=ori,per_page=9))
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={**H,"Authorization":os.environ["PEXELS_API_KEY"]}),timeout=30));o=[]
    for v in d["videos"]:
        fs=[f for f in v["video_files"] if f.get("width") and f["height"]>=1080 and f["width"]>=1080]
        if fs:
            f=min(fs,key=lambda f:f["width"]*f["height"]);o.append(dict(id=v["id"],k=k,dur=v["duration"],w=f["width"],h=f["height"],url=v["url"],file=f["link"],pics=[p["picture"] for p in v["video_pictures"]]))
    return o
with P(8) as p:R=list(p.map(go,[(k,q) for k,qs in Q.items() for q in qs]))
seen=set();out=[]
for r in R:
    for o in r:
        if o["id"] not in seen:seen.add(o["id"]);out.append(o)
json.dump(out,open(f"stock/{name}.json","w"),indent=1)
W=(120,213) if ori=="portrait" else (213,120)
def g(o):
    n=len(o["pics"]);r=[]
    for i in (0,n//2,n-1):
        r.append(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(o["pics"][i],headers=H),timeout=30).read())).convert("RGB").resize(W))
    return r
with P(8) as p:I=list(p.map(g,out))
c=5 if ori=="portrait" else 3;cw=W[0]*3+6;ch=W[1]+16
S=Image.new("RGB",(c*cw,((len(out)+c-1)//c)*ch));d=ImageDraw.Draw(S)
for i,(o,im) in enumerate(zip(out,I)):
    x,y=i%c*cw,i//c*ch
    for j,a in enumerate(im):S.paste(a,(x+j*W[0],y+14))
    d.text((x+2,y+1),f"{o['id']} {o['k']} {o['dur']}s {o['w']}x{o['h']}",fill="yellow")
S.save(f"work/{name}.png");print(name,len(out),S.size)
