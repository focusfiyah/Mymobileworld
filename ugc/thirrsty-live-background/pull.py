import json,sys,urllib.request,os
from concurrent.futures import ThreadPoolExecutor as P
A={}
for n in("lapseP","lapseL","fx","scenes","extra"):
    if os.path.exists(f"stock/{n}.json"):
        for o in json.load(open(f"stock/{n}.json")):A[str(o["id"])]=o
def g(i):
    p=f"stock/raw/{i}.mp4"
    if not os.path.exists(p):open(p,"wb").write(urllib.request.urlopen(urllib.request.Request(A[i]["file"],headers={"User-Agent":"Mozilla/5.0"}),timeout=120).read())
    return i,os.path.getsize(p)//1024,A[i]["url"]
with P(8) as p:
    for r in p.map(g,sys.argv[1:]):print(*r)
