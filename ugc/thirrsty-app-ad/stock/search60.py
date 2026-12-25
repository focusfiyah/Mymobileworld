import os,json,urllib.request,urllib.parse,io
from concurrent.futures import ThreadPoolExecutor as P
Q={"beach":["friends dancing beach party sunset","friends toasting drinks beach"],"friends":["friends laughing at bar night","group of friends taking selfie party"],"walk":["friends walking city street night","women walking night city going out"],"dance":["people dancing club lights","concert crowd hands up"],"car":["back seat taxi night city woman","getting into taxi night"],"drink":["bartender pouring cocktail bar","cheers cocktails close up"],"travel":["city skyline night aerial","rooftop pool party"]}
def go(a):
    k,q=a;u="https://api.pexels.com/v1/videos/search?"+urllib.parse.urlencode(dict(query=q,orientation="portrait",per_page=7))
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"Authorization":os.environ["PEXELS_API_KEY"],"User-Agent":"Mozilla/5.0"}),timeout=30));o=[]
    for v in d["videos"]:
        fs=[f for f in v["video_files"] if f.get("width") and f["height"]>f["width"] and f["width"]>=1080]
        if fs: f=min(fs,key=lambda f:f["width"]); o.append(dict(id=v["id"],k=k,dur=v["duration"],url=v["url"],file=f["link"],pics=[p["picture"] for p in v["video_pictures"]]))
    return o
with P(8) as p: R=list(p.map(go,[(k,q) for k,qs in Q.items() for q in qs]))
seen=set();out=[]
for r in R:
    for o in r:
        if o["id"] not in seen: seen.add(o["id"]);out.append(o)
json.dump(out,open("stock/cand60.json","w"),indent=1)
from PIL import Image,ImageDraw
def g(o):
    ims=[]
    for u in (o["pics"][1],o["pics"][len(o["pics"])//2+1]):
        ims.append(Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read())).convert("RGB").resize((110,196)))
    return ims
with P(8) as p: I=list(p.map(g,out))
c=11;S=Image.new("RGB",(c*226,((len(out)+c-1)//c)*214));d=ImageDraw.Draw(S)
for i,(o,(a,b)) in enumerate(zip(out,I)):
    x,y=i%c*226,i//c*214;S.paste(a,(x,y+14));S.paste(b,(x+110,y+14));d.text((x+2,y+1),f"{o['id']} {o['k']} {o['dur']}s",fill="yellow")
S.save("work/cand60.png");print(len(out))
