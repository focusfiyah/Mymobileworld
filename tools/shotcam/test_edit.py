"""Details can be changed after a video is made: add the product brief, fix the link or name. Prints EDIT_TEST_OK."""
import json, os, subprocess, sys, urllib.error, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots = [], os.environ.get("SHOTCAM_SHOTS")
def ok(c, m): c or fails.append(m)
def post(d, p="new"):
    try: return json.loads(urllib.request.urlopen(urllib.request.Request(base + "api/" + p, data=json.dumps(d).encode(), method="POST")).read())
    except urllib.error.HTTPError as e: return e.code
rec = lambda i: json.load(urllib.request.urlopen(base + "api/list?id=" + i))
A, B = "https://www.tiktok.com/view/product/1729428425587134585", "https://www.tiktok.com/view/product/1732548973884248828"
BRIEF = "Key points:\n- 600 mg per serving\n- Say it's easy to take\nDo NOT say: cures anything"
try:
    post({"id": "alpha-4585-script", "product": "Alpha Flow Chlorophyll", "product_id": A[-19:], "link": A, "type": "script", "by": "Grace", "shots": []})
    post({"id": "ag1-8828-own", "product": "Wrong Name", "product_id": A[-19:], "link": A, "type": "own", "script": "Hi there. Buy it.", "by": "Grace", "shots": [{"direction": "x", "line": "Hi there."}]})
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"))
        pg = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(5000); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        snap = lambda n: shots and pg.screenshot(path=os.path.join(shots, n + ".png")); v = lambda i: pg.input_value("#" + i); see = lambda i: pg.is_visible("#" + i)
        # she forgot the brief: it is the first thing the waiting video offers
        pg.goto(base + "?list=alpha-4585-script"); pg.wait_for_function("document.querySelector('#editBtn').textContent === 'Add the product brief'"); snap("waiting"); pg.tap("#editBtn")
        ok(pg.inner_text("#newHead") == "Edit details" and v("fLink") == A and v("fName") == "Alpha Flow Chlorophyll" and see("boxBrief") and not any(see(i) for i in ("boxType", "boxBy", "boxSaved", "boxLen", "boxScript", "boxVoice")), "edit form"); pg.fill("#fBrief", BRIEF); pg.wait_for_timeout(200); snap("edit")
        pg.tap("#makeBtn"); pg.wait_for_function("document.querySelector('#sub').textContent.includes('brief is saved')"); r = rec("alpha-4585-script"); ok(r["brief"] == BRIEF and r["edited_at"] and r["stage"] == "waiting" and r["link"] == A and r["before"] == [{"until": r["edited_at"], "brief": ""}], f"brief not saved {r}")
        ok(pg.inner_text("#editBtn") == "Edit details", "button still says add"); pg.tap("#editBtn"); ok(v("fBrief") == BRIEF, "brief not shown again"); pg.tap("#newBack"); ok(see("listView"), "back leaves the video")
        # saving without a change is not an edit; wrong link and name fixed, script and shots untouched
        e = r["edited_at"]; post({k: r[k] for k in ("id", "product", "product_id", "link", "brief", "show")}, "edit"); ok(rec("alpha-4585-script")["edited_at"] == e, "nothing changed but marked edited")
        pg.goto(base + "?list=ag1-8828-own"); pg.wait_for_selector(".shot"); was = rec("ag1-8828-own"); pg.tap("#editBtn"); ok(not see("boxShow"), "own script shows must-show box"); pg.fill("#fLink", B); pg.wait_for_timeout(300); ok(v("fName") == "", "wrong name kept"); pg.fill("#fName", "AG1 Gummies"); pg.tap("#makeBtn"); pg.wait_for_function("document.querySelector('#title').textContent === 'AG1 Gummies'")
        r = rec("ag1-8828-own"); ok(r["product_id"] == B[-19:] and r["link"] == B and r["script"] == was["script"] and r["shots"] == was["shots"], f"link fix wrong {r}")
        pg.goto(base); pg.wait_for_selector(".vid"); pg.click("#newBtn"); ok(pg.inner_text("#newHead") == "New video" and see("boxType") and v("fBrief") == v("fName") == "", "New video still in edit mode"); t = pg.inner_text("#saved"); ok("AG1 Gummies" in t and "Wrong Name" not in t, "saved products not corrected: " + t)
        # brief box on a new script request, filled in from the saved product
        pg.click("#fType [data-v=script]"); ok(see("boxBrief"), "no brief box for a script request"); pg.click("#saved button:has-text('Alpha')"); ok(v("fBrief") == BRIEF, "saved brief not filled in"); snap("new"); pg.click("#fBy [data-v=Grace]"); pg.click("#makeBtn"); pg.wait_for_url("**/?list=alpha-flow*"); ok(rec(pg.url.split("list=")[1])["brief"] == BRIEF, "new request without its brief")
        ok(post({"id": "alpha-4585-script", "product": ""}, "edit") == 400 and post({"id": "nope-1", "product": "x"}, "edit") == 404, "bad edits accepted"); post({"id": "alpha-4585-script"}, "remove"); ok(post({"id": "alpha-4585-script", "product": "x"}, "edit") == 404, "deleted video edited")
        ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), "scrolls sideways"); ok(not errs, "page errors: " + "; ".join(errs)); b.close()
except Exception as e: fails.append(str(e)[:400])
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "EDIT_TEST_OK"); sys.exit(bool(fails))
