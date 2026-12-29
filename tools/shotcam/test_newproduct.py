"""A second, different product can always be added: nothing from the last one stays behind and the name can be typed (Grace's iPhone, 2026-12-29). Prints NEWPRODUCT_TEST_OK."""
import json, os, subprocess, sys, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots = [], os.environ.get("SHOTCAM_SHOTS")
def ok(c, m): c or fails.append(m)
def post(d): return json.loads(urllib.request.urlopen(urllib.request.Request(base + "api/new", data=json.dumps(d).encode(), method="POST")).read())
rec = lambda i: json.load(urllib.request.urlopen(base + "api/list?id=" + i))
OLD = "VIVA CARE Walking Stick with LED Light & Alarm – Lightweight, Foldable, Adjustab"; assert len(OLD) == 80
LINK = "https://www.tiktok.com/view/product/1732445537884082516"; NEW = "https://www.tiktok.com/view/product/1799999999999999999"; NAMED = "https://shop.tiktok.com/us/pdp/plush-heart-pillow/1732449380230533675"
try:
    post({"id": "stick-2516-own", "product": OLD, "product_id": "1732445537884082516", "link": LINK, "type": "own", "script": "Old.", "show": "the light", "by": "Grace", "shots": [{"direction": "x", "line": "Old."}]})
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"))
        pg = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(4000); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        v = lambda i: pg.input_value("#" + i)
        def typed(i, t): pg.tap("#" + i); pg.keyboard.type(t)   # real key presses, so a full box fails like it does on a phone
        pg.goto(base); pg.evaluate("localStorage.setItem('shotcam-videos', JSON.stringify([{id: 'stick-2516-own'}])); localStorage.setItem('shotcam-by', JSON.stringify('Grace'))")
        pg.goto(base); pg.wait_for_selector(".vid"); pg.click("#newBtn"); pg.click("#saved button"); ok(v("fName") == OLD, "saved product did not fill in")
        # back out, New video again: blank
        pg.click("#newBack"); pg.wait_for_selector(".vid"); pg.click("#newBtn"); ok([v(i) for i in ("fLink", "fName", "fShow", "fScript")] == [""] * 4, f"the last product is still there: {v('fName')!r}"); ok(not pg.locator("#saved [aria-pressed=true]").count(), "last product still picked")
        # the last name is in the box, then a new link with no name in it
        pg.fill("#fLink", LINK); pg.wait_for_timeout(300); pg.fill("#fName", OLD); pg.fill("#fLink", NEW); pg.wait_for_timeout(300); ok(v("fName") == "", f"old name kept for a new link: {v('fName')!r}")
        typed("fName", "Glow Lamp"); ok(v("fName") == "Glow Lamp", f"typing a name does not work: {v('fName')!r}")
        # a full name can still be typed into, and cleared with one tap
        pg.fill("#fName", OLD); typed("fName", "Z"); ok("Z" in v("fName"), "a long name locks the box"); pg.screenshot(path=os.path.join(shots, "name.png")) if shots else None; pg.tap("#nameX"); ok(v("fName") == "" and pg.evaluate("document.activeElement.id") == "fName" and not pg.is_visible("#nameX"), "clear button")
        typed("fName", "Glow Lamp"); pg.click("#makeBtn"); pg.wait_for_url("**/?list=glow-lamp*"); r = rec(pg.url.split("list=")[1]); ok(r["product"] == "Glow Lamp" and r["product_id"] == "1799999999999999999" and r["link"] == NEW, f"saved wrong {r}")
        # clearing a picked product drops its link too, so the new one is not mixed up with it
        pg.goto(base); pg.wait_for_selector(".vid"); pg.click("#newBtn"); pg.click("#saved button:has-text('VIVA')"); pg.tap("#nameX"); ok(v("fLink") == v("fName") == "" and not pg.locator("#saved [aria-pressed=true]").count(), "picked product half cleared")
        # a name typed first is kept when the link comes after it; a link that has a name fills an empty box and replaces a filled-in one
        typed("fName", "My name"); pg.fill("#fLink", NAMED); pg.wait_for_timeout(300); ok(v("fName") == "My name", "typed name was replaced"); pg.tap("#nameX"); pg.fill("#fLink", ""); pg.fill("#fLink", NAMED); pg.wait_for_timeout(300); ok(v("fName") == "Plush Heart Pillow", "name from link"); pg.fill("#fLink", NEW); pg.wait_for_timeout(300); ok(v("fName") == "", "name of the link before stayed")
        # swiping back to a page the phone kept in memory
        pg.evaluate("window.__old = 1; dispatchEvent(new PageTransitionEvent('pageshow', {persisted: true}))"); pg.wait_for_timeout(800); ok(not pg.evaluate("window.__old"), "a page kept in memory is not refreshed"); pg.wait_for_selector(".vid"); ok(not errs, "page errors: " + "; ".join(errs)); b.close()
except Exception as e: fails.append(str(e).split("\n")[0])
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "NEWPRODUCT_TEST_OK"); sys.exit(bool(fails))
