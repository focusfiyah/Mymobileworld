"""Schedule week 4 twin reels on TikTok @azariah2244 via Zernio (Ralph OK 2026-12-04: captions "Yes, use them", "Every other day")."""
import json, os, sys, urllib.request
K = os.environ["Zernio_API_key"]; B = "https://zernio.com/api/v1"; ACC = "6aec2c7b28ab1d8605a419e0"
F = "/home/user/Mymobileworld/ralph/content-batch/week4/twin/final/{}_draft.mp4"
WHEN = {"R4": "2026-12-05T19:00:00", "R5": "2026-12-07T19:00:00", "R6": "2026-12-09T19:00:00"}
cap = json.load(open("captions.json")); ids = json.load(open("ids.json")) if os.path.exists("ids.json") else {}
def call(m, path, body=None):
    r = urllib.request.Request(B + path, method=m, data=json.dumps(body).encode() if body else None,
        headers={"Authorization": "Bearer " + K, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=120))
for v in sys.argv[1:]:
    if ids.get(v, {}).get("tiktok"): print(v, "already", ids[v]["tiktok"]); continue
    p = call("POST", "/media/presign", {"filename": f"W4{v}.mp4", "contentType": "video/mp4"})
    data = open(F.format(v), "rb").read()
    put = urllib.request.urlopen(urllib.request.Request(p["uploadUrl"], data=data, method="PUT", headers={"Content-Type": "video/mp4"}), timeout=600).status
    post = call("POST", "/posts", {"content": cap[v]["tt"], "mediaItems": [{"type": "video", "url": p["publicUrl"]}],
        "platforms": [{"platform": "tiktok", "accountId": ACC}], "scheduledFor": WHEN[v], "timezone": "America/New_York",
        "tiktokSettings": {"privacy_level": "PUBLIC_TO_EVERYONE", "allow_comment": True, "allow_duet": True, "allow_stitch": True,
          "commercial_content_type": "none", "content_preview_confirmed": True, "express_consent_given": True,
          "media_type": "video", "auto_add_music": False, "video_made_with_ai": True}})
    po = post.get("post", post)
    ids[v] = {"url": p["publicUrl"], "put": put, "tiktok": po.get("_id") or po.get("id"), "status": po.get("status"), "when": po.get("scheduledFor")}
    json.dump(ids, open("ids.json", "w"), indent=1); print(v, ids[v])
