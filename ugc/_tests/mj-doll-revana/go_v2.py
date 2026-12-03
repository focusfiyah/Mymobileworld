import json, sys, time, subprocess
import rv
refs=[rv.upload("ref_v2.jpg")]
P=("Image1 is the real product: a soft, floppy stuffed plush doll made of short-pile velvety black fabric, printed all over. Its head is plain black fabric with NO face: no eyes, no nose, no mouth, nothing printed on the head, and it stays completely blank in every frame. "
 "Body shape, exactly as in Image1: long, thin, soft legs, clearly longer than the body, with no knees, no feet and no shoes, just rounded fabric tube ends; the arms are thin fabric tubes ending in rounded mitten hands of plain skin-tone fabric, with NO fingers and NO thumbs, like the end of a sock. "
 "Show this exact doll sitting on the edge of a plain white shelf in a bright living room with neutral daylight, its back resting against the wall, facing the camera, its long legs hanging limp straight down over the shelf edge and bending softly where they meet the shelf, its mitten hands resting on the shelf beside it, the background softly out of focus. "
 "Over 5 seconds the camera slowly pushes in from full body to waist-up, keeping the doll centred. The doll is a stuffed toy: it stays completely still and never moves. "
 "The outfit must match Image1 exactly, colour for colour: the black outfit with white buckle and strap prints on the upper arms and wrists, the black glove print on the hands, the white buckle prints on the belt, the stitched seam around the outline and the slightly fuzzy fabric surface. "
 "No added marks, no logos, no text, no captions. No hands or people appear at any time. Bright, neutral daylight, no golden or dark grade. No music, no voice.")
b={"model":"seedance-2.0-mini","input":{"prompt":P,"image_urls":refs,"resolution":"720p","duration":5,"aspect_ratio":"9:16","audio":False},"max_cost_usd":0.26}
json.dump(b,open("body.json","w"),indent=1)
print("QUOTE",json.dumps(rv.api("POST","/v1/generations/quote",b)))
if "--run" in sys.argv:
    g=rv.api("POST","/v1/generations",b); print("SUBMIT",g.get("id"),g.get("status"),g.get("error")); gid=g["id"]
    for _ in range(90):
        g=rv.api("GET",f"/v1/generations/{gid}")
        if g["status"] in ("succeeded","failed"): break
        time.sleep(10)
    print("RESULT",g["status"],g.get("cost_usd"),json.dumps(g.get("error")))
    if g["status"]=="succeeded": subprocess.run(["curl","-sSL","--compressed","-o","S_bad_v2.mp4",f"https://api.revana.si/v1/generations/{gid}/content"])
    json.dump({"id":gid,"status":g["status"],"cost_usd":g.get("cost_usd",0),"error":g.get("error")},open("run_log_v2.json","w"),indent=1)
    print(rv.api("GET","/v1/balance"))
