"""TypeScript rule = Python rule on 6,000 random places, times and weathers, plus known moon dates."""
import random,json,subprocess,datetime as D
from weather_now import scene
random.seed(4);W=["Clear","Mostly Clear","Partly Cloudy","Mostly Cloudy","Cloudy","Overcast","Light Rain","Thunderstorm","Light Snow","Fog/Mist","Haze","",]
T=[]
for _ in range(6000):
    la,lo=round(random.uniform(-50,65),1),round(random.uniform(-180,180),1);t=D.datetime(2026,12,1,tzinfo=D.timezone.utc)+D.timedelta(minutes=random.randrange(525600));w=random.choice(W)
    T.append([w,la,lo,int(t.timestamp()*1000),scene(w,la,lo,t)[1]])
json.dump(T,open("work/cases.json","w"))
js='''import fs from "node:fs";import {pickScene,moonPhase} from "./app/src/sky/skyRules.ts";
const T=JSON.parse(fs.readFileSync("work/cases.json"));let bad=T.filter(([w,a,o,t,e])=>pickScene(w,a,o,new Date(t))!==e);
console.log(T.length,"cases, different:",bad.length,JSON.stringify(bad.slice(0,4)));
const seen=new Set(T.map(x=>x[4]));console.log("scenes covered",seen.size);
const near=(d,p)=>{const x=Math.abs(moonPhase(new Date(d))-p);return Math.min(x,1-x)};
const M=[["2026-12-24T01:28Z",.5],["2026-12-09T00:52Z",0],["2027-01-07T20:24Z",0],["2027-01-22T12:17Z",.5]];
const off=M.map(([d,p])=>near(d,p));console.log("moon error (days)",off.map(x=>(x*29.5).toFixed(2)));
console.log(bad.length<=6&&seen.size===13&&Math.max(...off)<.03?"RULES_OK":"FAIL")'''
open("work/t.mts","w").write(js.replace("./app","../app"))
print(subprocess.run("node --experimental-strip-types --no-warnings work/t.mts",shell=True,capture_output=True,text=True))
