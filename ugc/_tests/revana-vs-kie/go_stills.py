import json, time, subprocess
import rv
log={"prompts_from":"shots_v2.json","runs":[]}
ids={}
for sid in ["S3","S5","S6"]:
    b=json.load(open(f"body_{sid}.json")); b["max_cost_usd"]=0.05
    q=rv.api("POST","/v1/generations/quote",b)
    g=rv.api("POST","/v1/generations",b); print(sid,json.dumps(g)[:250]); ids[sid]=(g["id"],q["quoted_usd"])
done={}
for _ in range(60):
    for sid,(gid,qu) in ids.items():
        if sid in done: continue
        g=rv.api("GET",f"/v1/generations/{gid}")
        if g["status"] in("succeeded","failed"):
            done[sid]=g; print(sid,g["status"],g.get("cost_usd"))
            if g["status"]=="succeeded":
                subprocess.run(["curl","-sS","--compressed","-o",f"rv_{sid}.png",f"https://api.revana.si/v1/generations/{gid}/content"])
            log["runs"].append({"shot":sid,"id":gid,"status":g["status"],"quoted_usd":qu,"cost_usd":g.get("cost_usd",0),"detail":{k:g.get(k) for k in("route","provider","error")}})
    if len(done)==3: break
    time.sleep(8)
json.dump(log,open("revana_log.json","w"),indent=1)
print(rv.api("GET","/v1/balance"))
