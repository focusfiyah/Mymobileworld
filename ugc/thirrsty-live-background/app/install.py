"""Puts the live sky into the app. Usage: python3 install.py /app/frontend
Stops before changing anything if a file is not what it expects."""
import sys,shutil,json,pathlib as P
F=P.Path(sys.argv[1]);H=P.Path(__file__).parent;out={}
def edit(rel,*pairs):
    f=F/rel;s=f.read_text()
    for a,b in pairs:
        n=s.count(a);assert n==1,f"{rel}: expected once, found {n}: {a!r}"
        s=s.replace(a,b)
    out[f]=s
imp='import { NightCity } from "@/src/components/NightCity";';new='import { LiveSky } from "@/src/sky/LiveSky";'
edit("src/components/AuthBackground.tsx",(imp,new),("<NightCity />","<LiveSky />"))
edit("src/components/LuxuryIntro.tsx",(imp,new),("<NightCity />","<LiveSky still />"))
a=(F/"src/components/AmbientBackground.tsx").read_text()
assert "export const bgScroll = { discover: makeMutable(0), profile: makeMutable(0) };" in a and "<NightCity active={active} scrollY={scrollY} />" in a,"AmbientBackground.tsx is not the version expected"
out[F/"src/components/AmbientBackground.tsx"]=(H/"src/components/AmbientBackground.tsx").read_text()
s=(F/"app.json").read_text()
for o,n in(("Find nightlife venues near you.","Find nightlife venues near you and match the app background to your local sky and weather."),("Allow Thirrsty to use your location to show nearby venues on the map.","Allow Thirrsty to use your location to show nearby venues on the map and match the app background to your local weather.")):
    assert s.count(o)>=1,f"app.json wording not found: {o}"
    s=s.replace(o,n)
json.loads(s);out[F/"app.json"]=s
assert not (F/"src/sky").exists() and not (F/"assets/sky").exists(),"src/sky or assets/sky already exists"
for f,t in out.items():f.write_text(t)
shutil.copytree(H/"src/sky",F/"src/sky");shutil.copytree(H/"assets/sky",F/"assets/sky")
print("changed:",*[str(f.relative_to(F)) for f in out],"\nadded: src/sky",len(list((F/"src/sky").iterdir())),"files, assets/sky",len(list((F/"assets/sky").iterdir())),"files\nINSTALL_OK")
