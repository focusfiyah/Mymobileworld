"""Live check of https://shotcam-azariah.netlify.app: page, camera permission header, link reading, and one full round trip
(a test video made through the public API, picked up by store.py, script saved, status changed, deleted). Prints SHOTCAM_LIVE_OK."""
import json, os, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request
B = sys.argv[1].rstrip("/") if len(sys.argv) > 1 else "https://shotcam-azariah.netlify.app"; HERE = os.path.dirname(os.path.abspath(__file__)); VID = f"live-check-{int(time.time())}-script"; fails = []
def ok(c, m): c or fails.append(m)
def http(p, body=None):
    q = urllib.request.Request(B + p, data=json.dumps(body).encode() if body else None, headers={"User-Agent": "Mozilla/5.0"})
    try: r = urllib.request.urlopen(q, timeout=30)
    except urllib.error.HTTPError as e: r = e
    return r.status, r.read().decode(), dict(r.headers)
def store(*a): return subprocess.run([sys.executable, os.path.join(HERE, "store.py"), *a], capture_output=True, text=True).stdout
code, page, head = http("/"); ok(code == 200 and "newView" in page and "MediaRecorder" in page, "page is not the new app")
ok("camera=(self)" in {k.lower(): v for k, v in head.items()}.get("permissions-policy", ""), "camera permission header missing")
ok(http("/lists/sample.json")[0] == 200, "sample list missing")
r = json.loads(http("/api/resolve?url=" + urllib.parse.quote("https://shop.tiktok.com/us/pdp/plush-heart-pillow/1732449380230533675", safe=""))[1])
ok(r.get("product_id") == "1732449380230533675" and r.get("name") == "Plush Heart Pillow", f"link reading: {r}")
try:
    ok(http("/api/new", {"id": VID, "product": "Live check", "type": "script", "by": "Azariah"})[0] == 200, "could not save a new video")
    ok(VID in store("inbox"), "store.py inbox does not see the new request")
    ok("HANDED" in store("handed", VID, "--session", "session_test", "--quiet") and VID not in store("inbox"), "a handed-over request still shows in the inbox")
    with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
        json.dump([{"direction": "Say it", "line": "Hello there."}], f); f.flush(); ok("SAVED" in store("shots", VID, f.name, "--quiet"), "could not save a shot list")
    ok("SAVED" in store("status", VID, "ready", "--url", "https://example.com/x", "--quiet"), "could not set the status")
    clip = os.urandom(4 * 1024 * 1024 + 12345); name = VID + " S01 take1.mp4"   # one real clip in two pieces, up and back down
    def piece(n):
        q = urllib.request.Request(B + "/api/take?" + urllib.parse.urlencode({"id": VID, "name": name, "size": len(clip), "part": n}), data=clip[n * 4194304:(n + 1) * 4194304], headers={"User-Agent": "Mozilla/5.0", "Content-Type": "application/octet-stream"})
        try: return urllib.request.urlopen(q, timeout=60).status
        except urllib.error.HTTPError as e: return f"{e.code} {e.read()[:150]}"
    t0 = time.time(); a = piece(0); ok(a == 200, f"first piece: {a}"); takes = {"id": VID, "takes": [{"name": name, "size": len(clip)}]}
    ok(http("/api/sent", takes)[0] == 409, "half a clip was accepted as sent"); a = piece(1); ok(a == 200, f"second piece: {a}"); print(f"4 MB clip up in {time.time() - t0:.1f} s")
    ok(http("/api/sent", takes)[0] == 200, "a whole clip was not accepted as sent")
    with tempfile.TemporaryDirectory() as td:
        o = store("pull", VID, td); ok("TAKES_OK 1" in o and open(os.path.join(td, name), "rb").read() == clip, "pulled clip differs: " + o)
    ok("FILED 1" in store("filed", VID, "--quiet"), "waiting copy not emptied")
    d = json.loads(http("/api/list?id=" + VID)[1]); ok(d.get("stage") in ("ready", "sent") and d["shots"][0]["line"] == "Hello there." and d.get("review_url"), f"app does not see the update: {d}")
finally:
    ok("DELETED" in store("delete", VID), "test record not deleted")
ok(http("/api/list?id=" + VID)[0] == 404, "test record still there")
print("FAILED:\n- " + "\n- ".join(fails) if fails else "SHOTCAM_LIVE_OK"); sys.exit(bool(fails))
