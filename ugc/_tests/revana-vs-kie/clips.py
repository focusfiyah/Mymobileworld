import json, sys, time, subprocess
import rv
L="../../lgxnds-creatine/"
V=json.load(open(L+"shots_v2.json")); s=[x for x in V["shots"] if x["id"]=="S3"][0]
refs=[rv.upload(p) for p in (L+"stills_v2/S3.png", L+"refs/crop_tub_hi.png", L+"refs/v2/product_sheet.png")]
base=s["video"]+" "+V["video_suffix"]
def prompt(n): return ("Recreate Image1 exactly (same kitchen, framing, hand, bracelet, tub, open lid beside it) as the first frame, then: "+base+
 " The tub's front label must match Image2 exactly, letter for letter, including the teal band '100% PURE MICRONIZED' and the '5G' badge at the top right; Image3 shows the tub's shape from every side.")
bodies={"wan":{"model":"wan-3.0","input":{"prompt":prompt(0),"image_urls":refs,"resolution":"720p","duration":4,"aspect_ratio":"9:16","audio":False},"max_cost_usd":0.35},
        "mini":{"model":"seedance-2.0-mini","input":{"prompt":prompt(0),"image_urls":refs,"resolution":"720p","duration":4,"aspect_ratio":"9:16","audio":False},"max_cost_usd":0.25}}
json.dump(bodies,open("clip_bodies.json","w"),indent=1)
for k,b in bodies.items(): print(k,json.dumps(rv.api("POST","/v1/generations/quote",b)))
if "--run" in sys.argv:
    ids={}; log={"runs":[]}
    for k,b in bodies.items():
        g=rv.api("POST","/v1/generations",b); print(k,g.get("id"),g.get("status"),g.get("error")); ids[k]=g["id"]
    done={}
    for _ in range(90):
        for k,gid in ids.items():
            if k in done: continue
            g=rv.api("GET",f"/v1/generations/{gid}")
            if g["status"] in("succeeded","failed"):
                done[k]=g; print(k,g["status"],g.get("cost_usd"),json.dumps(g.get("error")))
                if g["status"]=="succeeded": subprocess.run(["curl","-sSL","--compressed","-o",f"rv_S3_{k}.mp4",f"https://api.revana.si/v1/generations/{gid}/content"])
                log["runs"].append({"shot":"S3_"+k,"id":gid,"status":g["status"],"cost_usd":g.get("cost_usd",0),"error":g.get("error")})
        if len(done)==len(ids): break
        time.sleep(10)
    json.dump(log,open("revana_clips_log.json","w"),indent=1); print(rv.api("GET","/v1/balance"))
