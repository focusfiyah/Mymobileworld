import sys, re, json, subprocess, tempfile, os
from data import *
w = sys.argv[1]
if w == "scripts":
    L = lines(); assert len(L) == 5
    ids = [re.match(r"H\d{3}", D[n][0][3]).group() for n in L]; assert len(set(ids)) == 5, ids
    for n in L: assert " ".join(s["line"] for s in shots(n)) == " ".join(L[n][1]) and L[n][1][-1].endswith("It's in the orange cart.")
    t = " ".join(" ".join(l) for _, l in L.values())
    bad = re.findall(r"(?i)cardi|\$|neutrali|eliminat|7|14 days|weeks?\b|link in bio|label says|reviewer|order it|game.changer|causing|\bmy\b|\bI'", t)
    assert not bad, bad; print("SCRIPTS_OK", ids)
elif w == "page":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium"); 
        for width in (390, 720, 1280):
            g = b.new_page(viewport={"width": width, "height": 844}, color_scheme="light"); g.goto("file://" + str(J / "page/index.html"), wait_until="load")
            assert g.evaluate("getComputedStyle(document.body).backgroundColor") == "rgb(7, 38, 27)"
            assert g.evaluate("document.documentElement.scrollWidth") <= width, width
            assert g.locator("section").count() == 5 and g.evaluate("document.querySelector('img').naturalWidth") > 0
            g.screenshot(path=f"/tmp/claude-0/s/089686493046/scratchpad/p{width}.png", full_page=True)
        b.close()
    print("PAGE_OK")
elif w == "record":
    f = tempfile.mktemp(); subprocess.run([sys.executable, str(J / "../../tools/shotcam/store.py"), "get", "alpha-flow-chlorophyll-complex-4585-script", f], check=True, capture_output=True)
    r = json.load(open(f)); assert r["shots"] == [] and r["stage"] == "waiting" and not r.get("deleted_at"), r["stage"]; print("RECORD_UNTOUCHED edited_at", r.get("edited_at"))
