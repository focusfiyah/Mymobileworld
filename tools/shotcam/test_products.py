"""A product typed once is saved: tap it for the next video and link, name and notes are filled in. Prints PRODUCTS_TEST_OK."""
import json, os, subprocess, sys, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots = [], os.environ.get("SHOTCAM_SHOTS")
def ok(c, m): c or fails.append(m)
def post(d): return json.loads(urllib.request.urlopen(urllib.request.Request(base + "api/new", data=json.dumps(d).encode(), method="POST")).read())
rec = lambda i: json.load(urllib.request.urlopen(base + "api/list?id=" + i))
LINK = "https://www.tiktok.com/view/product/1732445537884082516"
try:
    post({"id": "stick-2516-own", "product": "VIVA CARE Walking Stick with LED Light & Alarm, Lightweight, Foldable", "product_id": "1732445537884082516", "link": LINK, "type": "own", "script": "Old script.", "show": "the light\nthe alarm", "by": "Grace", "shots": [{"direction": "x"}]})
    for i in range(5): post({"id": f"p{i}-0000-quick", "product": f"Product {i}", "type": "quick", "by": "Grace", "shots": [{"direction": "x"}]})
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"))
        pg = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True).new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(base); pg.wait_for_selector("#homeView:not([hidden])"); pg.click("#newBtn"); ok(not pg.is_visible("#boxSaved"), "empty product list is shown to a new person"); 
        # videos made before this update count too
        pg.evaluate("localStorage.setItem('shotcam-videos', JSON.stringify(['stick-2516-own','p0-0000-quick','p1-0000-quick','p2-0000-quick','p3-0000-quick','p4-0000-quick'].map(id => ({id}))))")
        pg.goto(base); pg.wait_for_selector(".vid"); pg.click("#newBtn"); ok(pg.locator("#saved button").count() == 4 and pg.inner_text("#savedMore") == "Show all 6", "saved list wrong"); pg.click("#savedMore"); ok(pg.locator("#saved button").count() == 6, "show all")
        pg.click("#saved button:has-text('VIVA')"); v = lambda i: pg.input_value("#" + i)
        ok(v("fLink") == LINK and v("fName").startswith("VIVA CARE") and v("fShow") == "the light\nthe alarm" and v("fScript") == "", "product did not fill in"); ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), "scrolls sideways")
        pg.evaluate("scrollTo(0,0)"); shots and pg.screenshot(path=os.path.join(shots, "products.png"))
        pg.click("#saved button:has-text('VIVA')"); ok(v("fLink") == v("fName") == v("fShow") == "", "second tap does not clear"); pg.click("#saved button:has-text('VIVA')")
        pg.click("#fType [data-v=own]"); pg.fill("#fScript", "A new script. Second one."); pg.click("#fBy [data-v=Grace]"); pg.click("#makeBtn"); pg.wait_for_url("**/?list=*")
        r = rec(pg.url.split("list=")[1]); ok(r["id"] != "stick-2516-own" and r["product_id"] == "1732445537884082516" and r["link"] == LINK and r["script"].startswith("A new script"), f"second video wrong: {r}"); ok(rec("stick-2516-own")["script"] == "Old script.", "first video was changed")
        pg.goto(base); pg.wait_for_selector(".vid"); pg.click("#newBtn"); ok(pg.locator("#saved button:has-text('VIVA')").count() == 1 and "VIVA" in pg.inner_text("#saved button >> nth=0"), "product saved twice or not first")
        # the notes survive a later video made without notes, and a new link starts clean
        pg.click("#saved button >> nth=0"); ok(v("fShow") == "the light\nthe alarm", "notes were lost"); pg.fill("#fLink", "https://www.tiktok.com/t/PRODUCT/"); ok(v("fShow") == "" and not pg.locator("#saved [aria-pressed=true]").count(), "old notes stuck to a new product")
        ok(not errs, "page errors: " + "; ".join(errs)); b.close()
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "PRODUCTS_TEST_OK"); sys.exit(bool(fails))
