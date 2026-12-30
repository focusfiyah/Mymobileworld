"""A video, a saved product or a wrong link can be removed, after one confirm. Prints DELETE_TEST_OK."""
import json, os, subprocess, sys, urllib.error, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots = [], os.environ.get("SHOTCAM_SHOTS")
def ok(c, m): c or fails.append(m)
def post(d, p="new"): return json.loads(urllib.request.urlopen(urllib.request.Request(base + "api/" + p, data=json.dumps(d).encode(), method="POST")).read())
def code(i):
    try: return urllib.request.urlopen(base + "api/list?id=" + i).status
    except urllib.error.HTTPError as e: return e.code
L = "https://www.tiktok.com/view/product/17294828351287845"; mk = lambda i, n, k: post({"id": i, "product": n, "product_id": "17294828351287845" + k, "link": L + k, "type": "quick", "by": "Grace", "shots": [{"direction": "x"}] * 3})
try:
    ok(mk("mag-4557-quick", "\ufffc Magnesium Complex", "57")["product"] == "Magnesium Complex", "hidden character left in the name"); mk("mag-4557-quick2", "Magnesium Complex", "57"); mk("ag1-8828-quick", "AG1 Gummies", "28"); mk("lamp-1111-quick", "Lamp", "11")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"))
        pg = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(5000); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        snap = lambda n: shots and pg.screenshot(path=os.path.join(shots, n + ".png")); v = lambda i: pg.input_value("#" + i)
        ids = lambda: pg.evaluate("JSON.parse(localStorage.getItem('shotcam-videos')).map(x => x.id)"); row = lambda t: f".vid:has-text('{t}')"
        clips = lambda i: pg.evaluate("""i => new Promise(r => { const o = indexedDB.open('shotcam'); o.onsuccess = () => { const q = o.result.transaction('takes').objectStore('takes').index('list').count(i); q.onsuccess = () => { o.result.close(); r(q.result); }; }; })""", i)
        def home(): pg.goto(base); pg.wait_for_selector("#vids .vid, #vids .empty")
        pg.goto(base); pg.evaluate("localStorage.setItem('shotcam-videos', JSON.stringify(['mag-4557-quick','mag-4557-quick2','ag1-8828-quick','lamp-1111-quick'].map(id => ({id})))); localStorage.setItem('shotcam-by', JSON.stringify('Grace'))"); home()
        pg.evaluate("""() => new Promise(r => { const o = indexedDB.open('shotcam'); o.onsuccess = () => { const t = o.result.transaction('takes', 'readwrite'); for (const [l, k] of [['ag1-8828-quick', 1], ['ag1-8828-quick', 2], ['lamp-1111-quick', 1]]) t.objectStore('takes').put({id: l + ':' + k + ':1:1', list: l, n: k, take: 1, name: 'x', type: 'video/mp4', blob: new Blob(['x']), size: 1}); t.oncomplete = () => { o.result.close(); r(); }; }; })""")
        # keep it: nothing changes
        home(); snap("bins"); pg.tap(row("AG1") + " .bin"); pg.wait_for_selector("#ask[open]"); ok("2 clips" in pg.inner_text("#askP") and "AG1" in pg.inner_text("#askT"), "confirm text"); snap("confirm"); pg.tap("#askNo"); ok(pg.locator(".vid").count() == 4 and code("ag1-8828-quick") == 200 and clips("ag1-8828-quick") == 2, "Keep it still deleted")
        # delete: gone here, on the server and after a reload; other videos keep their clips
        pg.tap(row("AG1") + " .bin"); pg.tap("#askYes"); pg.wait_for_function("document.querySelectorAll('.vid').length === 3"); home(); ok("AG1" not in pg.inner_text("#vids") and "ag1-8828-quick" not in ids() and code("ag1-8828-quick") == 410 and clips("ag1-8828-quick") == 0 and clips("lamp-1111-quick") == 1, "video not fully deleted, or another lost its clips")
        pg.click("#newBtn"); t = pg.inner_text("#saved"); ok("AG1" not in t and "Magnesium" in t and "Lamp" in t, "its product is still saved: " + t); snap("products_bin")
        # from inside the video; the product stays because another video uses it
        pg.goto(base + "?list=mag-4557-quick"); pg.wait_for_selector(".shot"); pg.tap("#delBtn"); pg.wait_for_selector("#ask[open]"); pg.tap("#askYes"); pg.wait_for_selector("#homeView:not([hidden]) .vid"); ok(pg.locator(".vid").count() == 2 and code("mag-4557-quick") == 410, "delete inside a video"); pg.click("#newBtn"); ok("Magnesium" in pg.inner_text("#saved"), "product of another video lost")
        # a saved product goes, its video stays, and it stays gone after a reload until it is used again
        pg.tap("#saved div:has-text('Magnesium') .rm"); pg.tap("#askYes"); pg.wait_for_function("!document.querySelector('#saved').innerText.includes('Magnesium')"); home(); ok(pg.locator(".vid").count() == 2, "removing a product deleted a video"); pg.click("#newBtn"); ok("Magnesium" not in pg.inner_text("#saved"), "removed product came back")
        pg.fill("#fLink", L + "57"); pg.wait_for_timeout(300); pg.fill("#fName", "Magnesium Complex"); pg.tap("#linkX"); ok(v("fLink") == v("fName") == "" and not pg.is_visible("#linkX"), "wrong link cannot be cleared")
        pg.fill("#fLink", L + "57"); pg.wait_for_timeout(300); pg.fill("#fName", "Magnesium Complex"); pg.click("#makeBtn"); pg.wait_for_url("**/?list=magnesium*"); home(); pg.click("#newBtn"); ok("Magnesium" in pg.inner_text("#saved"), "used again but not saved")
        # deleted on another phone: this one lets go too. No internet: nothing is lost
        post({"id": "lamp-1111-quick"}, "remove"); home(); ok("Lamp" not in pg.inner_text("#vids"), "deleted elsewhere but still here")
        pg.route("**/api/remove", lambda r: r.abort()); n = pg.locator(".vid").count(); pg.tap(row("Magnesium") + " .bin >> nth=0"); pg.tap("#askYes"); pg.wait_for_selector("#toast:not([hidden])"); ok("internet" in pg.inner_text("#toast") and pg.locator(".vid").count() == n, "failed delete looked like it worked")
        pg.set_viewport_size({"width": 320, "height": 640}); ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), "scrolls sideways"); ok(not errs, "page errors: " + "; ".join(errs)); b.close()
except Exception as e: fails.append(str(e)[:400])
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "DELETE_TEST_OK"); sys.exit(bool(fails))
