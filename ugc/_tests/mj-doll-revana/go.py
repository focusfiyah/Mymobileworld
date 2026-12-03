import json, sys, time, subprocess
import rv
refs=[rv.upload(p) for p in ("1_doll_front.jpg","2_doll_face.jpg","3_doll_sheet.jpg")]
P=("Image1 is the real product: a soft, floppy stuffed plush doll made of short-pile velvety fabric, printed all over. "
 "Show this exact doll sitting on the edge of a plain white shelf in a bright living room with neutral daylight, its long thin legs hanging loosely over the shelf edge, "
 "its back resting against the wall, the background softly out of focus. Over 5 seconds the camera slowly pushes in from full body to chest-up. "
 "The doll is a stuffed toy: it stays completely still, it never moves, blinks or talks. The printed face and outfit must match Image2 (face close-up) and Image3 (every side of the same doll) exactly, colour for colour: "
 "the printed photo face and black hair, the black outfit with white buckle and strap prints on the upper arms and wrists, the white buckle prints on the belt, "
 "rounded mitten hands in plain skin-tone fabric, the stitched seam around the outline and the slightly fuzzy fabric surface. "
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
    if g["status"]=="succeeded": subprocess.run(["curl","-sSL","--compressed","-o","S_bad_seedance.mp4",f"https://api.revana.si/v1/generations/{gid}/content"])
    json.dump({"id":gid,"status":g["status"],"cost_usd":g.get("cost_usd",0),"error":g.get("error")},open("run_log.json","w"),indent=1)
    print(rv.api("GET","/v1/balance"))
