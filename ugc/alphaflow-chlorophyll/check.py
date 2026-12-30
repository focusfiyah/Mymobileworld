import sys, re, json, subprocess, tempfile, os
from data import *
w = sys.argv[1]
if w == "scripts":
    L = lines(); assert len(L) == 5
    allh = [i for n in L for i in [re.match(r"H\d{3}|NEW", D[n][0][3]).group()] + [x for x, _ in ALT[n]]]
    lib = [i for i in allh if i != "NEW"]; assert len(lib) == len(set(lib)), lib
    for n in L: assert [k for k, _ in L[n][1]] == ["HOOK", "BODY", "BODY", "CTA"] and "orange cart" in L[n][1][-1][1] and 60 <= words(n) <= 95, n
    t = " ".join(l for _, x in L.values() for _, l in x) + " ".join(x for a in ALT.values() for _, x in a)
    bad = re.findall(r"(?i)cardi|\$|neutrali|eliminat|\d+ days|weeks?\b|link in bio|label says|reviewer|order it|game.changer|\bgirls?\b|ladies|sell(ing)? out|I (use|take|tried)", t)
    s = [q for q in re.split(r"(?<=[.!?])\s+", t) if q]; avg = sum(len(q.split()) for q in s) / len(s)
    assert not bad and avg >= 10, (bad, avg); print("SCRIPTS_OK", allh, round(avg, 1))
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
