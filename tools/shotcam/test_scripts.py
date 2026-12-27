"""The Scripts tab: every video's script and shots are saved, and can be filmed again whole, in part, or with new words. Prints SCRIPTS_TEST_OK."""
import json, os, subprocess, sys, tempfile, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots = [], os.environ.get("SHOTCAM_SHOTS")
def ok(c, m): c or fails.append(m)
def post(d): return json.loads(urllib.request.urlopen(urllib.request.Request(base + "api/new", data=json.dumps(d).encode(), method="POST")).read())
rec = lambda i: json.load(urllib.request.urlopen(base + "api/list?id=" + i))
LINK = "https://www.tiktok.com/view/product/1732445537884082516"; L = ["My knees hate stairs.", "This stick has a light on it.", "It's in the orange cart."]
try:
    post({"id": "stick-2516-own", "product": "VIVA CARE Walking Stick with LED Light", "product_id": "1732445537884082516", "link": LINK, "type": "own", "script": " ".join(L), "by": "Grace", "shots": [{"direction": "Say this to the camera.", "line": x, "frame": "close", "seconds": 4} for x in L]})
    post({"id": "heart-6625-quick", "product": "Plush Heart Pillow", "type": "quick", "length": 7, "by": "Grace", "shots": [{"direction": f"Shot {i}"} for i in range(6)]})
    post({"id": "lamp-1111-free", "product": "Lamp", "type": "free", "by": "Grace", "shots": [{"direction": "Film it your way"}]}); post({"id": "wait-1111-script", "product": "Not written yet", "type": "script", "by": "Grace", "shots": []})
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"))
        pg = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True).new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        snap = lambda n: shots and pg.screenshot(path=os.path.join(shots, n + ".png"))
        wide = lambda w: ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), w + " scrolls sideways")
        def home(): pg.goto(base); pg.wait_for_selector("#vids .vid, #vids .empty"); pg.click(".tab[data-t=script]")
        pg.goto(base); pg.wait_for_selector(".empty"); pg.click(".tab[data-t=script]"); ok("No scripts yet" in pg.inner_text("#vids"), "empty tab")
        # videos made before this update are there too, on this phone only
        pg.evaluate("localStorage.setItem('shotcam-videos', JSON.stringify(['stick-2516-own','heart-6625-quick','lamp-1111-free','wait-1111-script'].map(id => ({id})))); localStorage.setItem('shotcam-by', JSON.stringify('Grace'))")
        home(); t = pg.inner_text("#vids"); ok(pg.locator(".vid").count() == 3 and L[0] in t and "3 shots, 1 video" in t and "Not written" not in t, "scripts list wrong: " + t); pg.wait_for_timeout(400); snap("scripts"); wide("list"); ok(pg.evaluate("(() => { const a = document.querySelector('#pill').getBoundingClientRect(), b = document.querySelector('.tab[aria-selected=true]').getBoundingClientRect(); return Math.abs(a.left - b.left) < 2 && Math.abs(a.right - b.right) < 2; })()"), "highlight is not on the tab")
        # whole script again
        pg.click(".vid .open:has-text('VIVA')"); ok(all(x in pg.inner_text("#sPicks") for x in L) and pg.locator("#sPicks [aria-pressed=true]").count() == 3, "script not shown"); snap("script_open"); wide("script")
        pg.click("#sAgain"); pg.wait_for_url("**/?list=stick-2516-own2"); r, o = rec("stick-2516-own2"), rec("stick-2516-own")
        ok(r["script"] == o["script"] and r["shots"] == o["shots"] and r["link"] == LINK and r["from"] == o["id"] and r["redo"] == [] and r["stage"] == "filming", f"film again wrong {r}"); ok("from" not in o, "first video changed")
        # one shot from another angle
        home(); ok(pg.locator(".vid").count() == 3 and "3 shots, 2 videos" in pg.inner_text("#vids"), "a refilm shows up as a new script"); pg.click(".vid .open:has-text('VIVA')"); ok(pg.locator(".ver").count() == 2, "versions missing")
        pg.click("#sPicks button >> nth=0"); pg.click("#sPicks button >> nth=2"); ok(pg.inner_text("#sAgain") == "Film 1 shot again", "button text"); pg.fill("#sChange", "film it from the side"); pg.wait_for_timeout(200); snap("script_part")
        pg.click("#sAgain"); pg.wait_for_url("**/?list=stick-2516-own3"); pg.wait_for_selector(".shot"); r = rec("stick-2516-own3")
        ok(r["redo"] == [2] and [s["line"] for s in r["shots"]] == [L[1]] and r["change"] == "film it from the side", f"part wrong {r}"); ok(pg.locator(".shot").count() == 1 and "film it from the side" in pg.inner_text("#listView"), "part not shown")
        pg.goto(base); pg.wait_for_selector(".vid"); ok("1 shot again" in pg.inner_text("#vids") and "filmed again" in pg.inner_text("#vids"), "refilms not marked in To film")
        # nothing chosen, then change the words
        home(); pg.click(".vid .open:has-text('VIVA')"); [pg.click(f"#sPicks button >> nth={i}") for i in range(3)]; ok(pg.is_disabled("#sAgain"), "can film nothing")
        pg.click("#sEdit"); v = lambda i: pg.input_value("#" + i); ok(v("fScript") == " ".join(L) and v("fLink") == LINK and v("fName").startswith("VIVA") and pg.get_attribute("#fType [data-v=own]", "aria-pressed") == "true", "words not ready to change")
        pg.fill("#fScript", "New words here now. And more of them."); pg.click("#makeBtn"); pg.wait_for_url("**/?list=viva*"); ok(rec("stick-2516-own")["script"] == " ".join(L), "old script overwritten"); home(); ok(pg.locator(".vid").count() == 4, "changed script is not its own entry")
        # quick cuts and freestyle
        pg.click(".vid .open:has-text('Plush')"); ok(not pg.is_visible("#sEdit") and pg.locator("#sPicks button").count() == 6, "quick cuts"); pg.click("#scriptBack"); pg.wait_for_selector(".vid.script"); pg.click(".vid .open:has-text('Lamp')"); ok(not pg.is_visible("#sBox"), "freestyle shows shots"); pg.click("#sAgain"); pg.wait_for_url("**/?list=lamp-1111-free2"); ok(rec("lamp-1111-free2")["type"] == "free", "freestyle again")
        pg.set_viewport_size({"width": 320, "height": 640}); home(); pg.wait_for_timeout(400); wide("small phone"); ok(pg.evaluate("[...document.querySelectorAll('.tab')].every(t => t.scrollWidth <= t.clientWidth && t.offsetHeight < 60)"), "tabs do not fit a small phone"); snap("scripts_small")
        ok(not errs, "page errors: " + "; ".join(errs)); b.close()
    # the editor's side: new shots replace the old ones, the rest comes from the first video
    sys.path.insert(0, HERE); import store
    store.get = rec
    with tempfile.TemporaryDirectory() as d:
        for f in ("new", "old"): os.makedirs(f"{d}/{f}")
        for f, n in (("old", "stick-2516-own S01 take1.mp4"), ("old", "stick-2516-own S02 take1.mp4"), ("old", "stick-2516-own S02 take2.mp4"), ("old", "stick-2516-own S03 take1.mov"), ("new", "stick-2516-own3 S01 take1.mp4")): open(f"{d}/{f}/{n}", "w").write(f)
        store.refilm(rec("stick-2516-own3"), f"{d}/new", f"{d}/old"); got = {f: open(f"{d}/new-full/{f}").read() for f in os.listdir(f"{d}/new-full")}
        ok(got == {"stick-2516-own3 S01 take1.mp4": "old", "stick-2516-own3 S02 take1.mp4": "new", "stick-2516-own3 S03 take1.mov": "old"} and len(json.load(open(f"{d}/new-full.json"))["shots"]) == 3, f"clips mixed up {got}")
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "SCRIPTS_TEST_OK"); sys.exit(bool(fails))
