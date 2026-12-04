import json, sys
from pathlib import Path
import rv
L = Path("../../lgxnds-creatine")
V = json.load(open(L/"shots_v2.json")); S = {s["id"]: s for s in V["shots"]}
HAND=[L/"refs/v2/hand_french_bare.png"]; BR=L/"refs/v2/bracelet_crop.png"; ROOM=L/"refs/v2/kitchen_ralph.jpg"
TUB=[L/"refs/v2/product_sheet.png", L/"refs/crop_tub_hi.png"]
def text(s):
    p=[s["still"], V["identity_block"] if s["hand"] else "No hand and no people anywhere in the frame."]
    if s["tub"]: p.append(V["tub_block"])
    if s["powder"]: p.append(V["powder_block"])
    p.append(V["scene_block"]); return " ".join(p)
def body(sid, model="nano-banana-pro"):
    s=S[sid]; paths=(HAND+[BR] if s["hand"] else [])+(TUB if s["tub"] else [])+[ROOM]
    note=" Reference images: hand photos (skin, nails), the gold bracelet, "+("the LGXNDS product reference sheet (the big front view is the real label; small views = side, top, bottom shape), a close-up of the real front label, " if s["tub"] else "")+"and the kitchen (match it)."
    prompt="Vertical 9:16 photo, a single frame from a phone-shot UGC video. "+text(s)+note
    return {"model":model,"input":{"prompt":prompt,"image_urls":[rv.upload(str(p)) for p in paths],"aspect_ratio":"9:16","resolution":"1K"}}
if __name__=="__main__":
    for sid in sys.argv[1:]:
        b=body(sid); json.dump(b,open(f"body_{sid}.json","w"),indent=1)
        q=rv.api("POST","/v1/generations/quote",b); print(sid, json.dumps(q)[:400])
