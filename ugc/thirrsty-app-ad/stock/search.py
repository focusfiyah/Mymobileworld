import os,json,urllib.request,urllib.parse,subprocess,sys
Q={"scroll":["man lying on couch scrolling phone dark night","woman in bed phone light face night"],"roof":["rooftop party night friends toast","rooftop bar friends sunset city"],"lounge":["cocktail lounge friends night","nightclub crowd dancing lights"],"ride":["friends getting in car night city","woman in back seat car night city lights"],"door":["people entering nightclub entrance","friends walking night street laughing"]}
out=[]
for k,qs in Q.items():
  for q in qs:
    u="https://api.pexels.com/v1/videos/search?"+urllib.parse.urlencode(dict(query=q,orientation="portrait",per_page=8))
    r=urllib.request.Request(u,headers={"Authorization":os.environ["PEXELS_API_KEY"],"User-Agent":"Mozilla/5.0"})
    try:d=json.load(urllib.request.urlopen(r,timeout=30))
    except Exception as e: print(k,q,e);continue
    for v in d["videos"]:
      fs=[f for f in v["video_files"] if f.get("width") and f["height"]>f["width"] and f["width"]>=1080]
      if not fs: continue
      f=min(fs,key=lambda f:f["width"])
      if v["id"] in [o["id"] for o in out]: continue
      out.append(dict(id=v["id"],k=k,dur=v["duration"],url=v["url"],file=f["link"],w=f["width"],h=f["height"],img=v["image"],pics=[p["picture"] for p in v["video_pictures"]]))
json.dump(out,open("stock/cand.json","w"),indent=1);print(len(out))
