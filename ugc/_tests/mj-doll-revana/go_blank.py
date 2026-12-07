import json, sys, time, subprocess
import rv
refs=[rv.upload("blank_front.jpg")]
P=("Image1 is the real product: a soft, floppy stuffed plush doll made of short-pile velvety black fabric, printed all over. Its head is plain black fabric with NO face: no eyes, no nose, no mouth, nothing printed on the head, and it stays completely blank in every frame. "
 "Show this exact doll sitting upright on the edge of a plain white shelf in a bright living room with neutral daylight, its long thin legs hanging loosely over the shelf edge, its back resting against the wall, facing the camera, the background softly out of focus. "
 "Over 5 seconds the camera slowly pushes in from full body to chest-up, keeping the doll centred. The doll is a stuffed toy: it stays completely still and never moves. "
 "The outfit must match Image1 exactly, colour for colour: the black outfit with white buckle and strap prints on the upper arms and wrists, the white buckle prints on the belt, rounded mitten hands in skin-tone fabric, the stitched seam around the outline and the slightly fuzzy fabric surface. "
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
    if g["status"]=="succeeded": subprocess.run(["curl","-sSL","--compressed","-o","S_bad_blank.mp4",f"https://api.revana.si/v1/generations/{gid}/content"])
    json.dump({"id":gid,"status":g["status"],"cost_usd":g.get("cost_usd",0),"error":g.get("error")},open("run_log_blank.json","w"),indent=1)
    print(rv.api("GET","/v1/balance"))
