import json, time, subprocess, sys
import rv
b=json.load(open("clip_bodies.json"))["wan"]
q=rv.api("POST","/v1/generations/quote",{k:b[k] for k in("model","input")}); print("quote",q["quoted_usd"],"balance",q["available_usd"])
assert q["quoted_usd"]<=0.31 and q["enough_credit"]
g=rv.api("POST","/v1/generations",b); gid=g["id"]; print("submitted",gid)
for _ in range(90):
    g=rv.api("GET",f"/v1/generations/{gid}")
    if g["status"] in("succeeded","failed"): break
    time.sleep(10)
print(g["status"],g.get("cost_usd"),g.get("error"))
if g["status"]=="succeeded": subprocess.run(["curl","-sSL","--compressed","-o","rv_S3_wan2.mp4",f"https://api.revana.si/v1/generations/{gid}/content"])
log=json.load(open("revana_clips_log.json")); log["runs"].append({"shot":"S3_wan_retest","id":gid,"status":g["status"],"cost_usd":g.get("cost_usd",0)}); json.dump(log,open("revana_clips_log.json","w"),indent=1)
print(rv.api("GET","/v1/balance")["available_usd"])
