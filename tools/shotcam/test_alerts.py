"""A finished video must be impossible to miss: green New card and badge, the app opens on Ready, an open home screen notices by itself,
"Turn on" registers the phone, each video alerts once, and the service worker shows the alert. Prints ALERTS_TEST_OK."""
import json, os, subprocess, sys, urllib.error, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots = [], os.environ.get("SHOTCAM_SHOTS")
def ok(c, m): c or fails.append(m)
def post(p, d):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(base + p, data=json.dumps(d).encode(), method="POST")).read() or b"{}")
    except urllib.error.HTTPError as e: return {"code": e.code}
def save(rec): urllib.request.urlopen(urllib.request.Request(base + "__set", data=json.dumps({"key": "list/" + rec["id"], "value": rec}).encode(), method="POST"))
KEYS = {"p256dh": "B" * 87, "auth": "a" * 22}
try:
    recs = [post("api/new", {"id": i, "product": n, "type": "quick", "length": 7, "by": "Grace", "shots": [{"direction": "x"}] * 6}) for i, n in (("bracelet-1", "Moon and Back Bracelet"), ("pillow-2", "Plush Heart Pillow"), ("lamp-3", "Ocean Wave Lamp"))]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"))
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True); pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.add_init_script("""if (!localStorage.getItem('shotcam-videos')) localStorage.setItem('shotcam-videos', JSON.stringify(['bracelet-1','pillow-2','lamp-3'].map(id => ({id}))));
            window.__perm = 'default'; Object.defineProperty(Notification, 'permission', {get: () => window.__perm}); Notification.requestPermission = async () => window.__perm = 'granted';
            PushManager.prototype.getSubscription = async () => window.__sub || null; PushManager.prototype.subscribe = async o => window.__sub = {endpoint: 'https://web.push.apple.com/abc', keys: """ + json.dumps(KEYS) + """, toJSON() { return {endpoint: this.endpoint, keys: this.keys}; }};""")
        snap = lambda n: shots and pg.screenshot(path=os.path.join(shots, n + ".png"))
        pg.goto(base); pg.wait_for_selector(".vid"); ok(pg.locator(".vid").count() == 3 and not pg.locator("i.new").count(), "nothing should be new yet")
        ok(pg.is_visible(".askbox"), "no way to turn alerts on"); snap("alerts-ask"); pg.click(".askbox button"); pg.wait_for_function("!document.querySelector('.askbox')")
        pushed = lambda: json.load(urllib.request.urlopen(base + "__pushed")); ok([x["title"] for x in pushed()] == ["Alerts are on"], f"no test alert: {pushed()}")
        # being checked by Ralph: not "ready" for the person filming, no alert
        recs[0].update(stage="ready", note="Ralph is checking the first cut", sent_at="T"); save(recs[0]); ok(post("api/nudge", {"id": "bracelet-1"})["alerted"] == 0, "alerted before there was anything to watch")
        # finished while the app sits open on the home screen
        recs[0].update(stage="done", review_url="https://drive.google.com/file/d/x/view"); save(recs[0])
        ok(post("api/nudge", {"id": "bracelet-1"})["alerted"] == 1 and post("api/nudge", {"id": "bracelet-1"})["alerted"] == 0, "must alert exactly once"); ok(pushed()[-1]["title"] == "Your video is ready" and pushed()[-1]["body"] == "Moon and Back Bracelet", str(pushed()[-1]))
        pg.evaluate("navigator.serviceWorker.dispatchEvent(new MessageEvent('message', {data: 'refresh'}))"); pg.wait_for_selector(".vid.fresh", timeout=5000)
        ok(pg.get_attribute(".tab[data-t=ready]", "aria-selected") == "true" and pg.is_visible(".tab i.new") and pg.is_visible(".newtag") and "ready to watch" in pg.inner_text("#toast"), "open app did not show the finished video")
        pg.wait_for_timeout(400); snap("alerts-new"); ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), "scrolls sideways")
        pg.goto(base); pg.wait_for_selector(".vid.fresh"); ok(pg.get_attribute(".tab[data-t=ready]", "aria-selected") == "true", "reopened app hides the new video behind To film")
        pg.evaluate("document.querySelector('.watch').addEventListener('click', e => e.preventDefault())"); pg.click(".watch"); pg.wait_for_function("!document.querySelector('.fresh') && !document.querySelector('i.new')"); ok(pg.is_visible(".watch"), "watched video lost its button")
        pg.goto(base); pg.wait_for_selector(".vid"); ok(not pg.locator("i.new").count(), "still New after watching")
        # a new cut of the same video is new again
        recs[0].update(review_url="https://drive.google.com/file/d/v2/view"); save(recs[0]); ok(post("api/nudge", {"id": "bracelet-1"})["alerted"] == 1, "second cut did not alert"); pg.goto(base); pg.wait_for_selector(".vid.fresh")
        # the service worker really shows it
        ctx.grant_permissions(["notifications"], origin=base.rstrip("/")); cdp = ctx.new_cdp_session(pg); regs = []; cdp.on("ServiceWorker.workerRegistrationUpdated", lambda e: regs.extend(e["registrations"])); cdp.send("ServiceWorker.enable"); pg.wait_for_timeout(500)
        cdp.send("ServiceWorker.deliverPushMessage", {"origin": base.rstrip("/"), "registrationId": regs[-1]["registrationId"], "data": json.dumps({"title": "Your video is ready", "body": "Bracelet", "tag": "t"})}); pg.wait_for_timeout(700)
        got = pg.evaluate("navigator.serviceWorker.ready.then(r => r.getNotifications()).then(n => n.map(x => x.title + '|' + x.body))"); ok(got == ["Your video is ready|Bracelet"], f"service worker showed {got}")
        ok(not errs, "page errors: " + "; ".join(errs)); b.close()
    for sub in ({"endpoint": "https://evil.example/x", "keys": KEYS}, {"endpoint": "http://web.push.apple.com/x", "keys": KEYS}, {"endpoint": "https://web.push.apple.com.evil.example/x", "keys": KEYS}, {"endpoint": "https://web.push.apple.com/x", "keys": {}}): ok(post("api/alerts", {"ids": ["lamp-3"], "sub": sub}).get("code") == 400, f"accepted {sub}")
    post("api/alerts", {"ids": ["lamp-3"], "sub": {"endpoint": "https://web.push.apple.com/gone", "keys": KEYS}}); recs[2].update(stage="done", review_url="https://x.example/1"); save(recs[2]); post("api/nudge", {"id": "lamp-3"}); recs[2]["review_url"] += "2"; save(recs[2])
    ok(post("api/nudge", {"id": "lamp-3"}).get("codes") in ([201], None), "a phone that turned alerts off is still tried")
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "ALERTS_TEST_OK"); sys.exit(bool(fails))
