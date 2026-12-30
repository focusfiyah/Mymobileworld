"""Quick cuts come in 7, 15 and 25 seconds, with enough different shots to stay quick. Prints LENGTHS_TEST_OK."""
import json, os, re, subprocess, sys, tempfile, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots, recs = [], os.environ.get("SHOTCAM_SHOTS"), {}
def ok(c, m): c or fails.append(m)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium")); pg = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(5000)
        for n, must in ((7, 0), (15, 0), (25, 0), (25, 3)):
            pg.goto(base); pg.click("#newBtn"); pg.fill("#fName", f"Lamp {n} {must}"); pg.click("#fType [data-v=quick]"); ok(pg.locator("#fLen .opt").all_inner_texts() == ["7 seconds", "15 seconds", "25 seconds"], "choices"); pg.click(f"#fLen [data-v='{n}']")
            pg.fill("#fShow", "\n".join(f"part {i}" for i in range(must))); pg.click("#fBy [data-v=Grace]")
            if n == 25: pg.locator("#boxLen").scroll_into_view_if_needed(); shots and pg.screenshot(path=os.path.join(shots, "len.png"))
            pg.click("#makeBtn"); pg.wait_for_selector(".shot"); r = json.load(urllib.request.urlopen(base + "api/list?id=" + pg.url.split("list=")[1])); d = [s["direction"] for s in r["shots"]]
            ok(r["length"] == n and len(d) == {7: 6, 15: 10, 25: 14}[n] and len(set(d)) == len(d), f"{n} s: {r['length']} s, {len(d)} shots, {len(set(d))} different"); ok(sum(x.startswith("Show this:") for x in d) == must, "must-show items"); recs[(n, must)] = r
        pg.set_viewport_size({"width": 320, "height": 640}); pg.goto(base); pg.click("#newBtn"); ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth") and pg.evaluate("[...document.querySelectorAll('#fLen .opt b')].every(b => b.scrollWidth <= b.clientWidth + 1)"), "does not fit a small phone"); b.close()
    T = tempfile.mkdtemp(); r = recs[(25, 0)]; os.mkdir(T + "/takes"); json.dump(r, open(T + "/r.json", "w"))   # the cutting tool really makes 25 s
    for s in r["shots"]: subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc2=s=360x640:d=4:r=30,hue=h={s['n'] * 25}", "-c:v", "libx264", "-preset", "ultrafast", f"{T}/takes/{r['slug']} S{s['n']:02d} take1.mp4"], check=True)
    o = subprocess.run([sys.executable, os.path.join(HERE, "autocut.py"), T + "/r.json", T + "/takes", T + "/out", "--preset", "ultrafast"], capture_output=True, text=True); m = re.search(r"CUT_OK ([\d.]+)s 14 shots", o.stdout); ok(m and abs(float(m[1]) - 25) <= 0.3, "cut: " + (o.stdout + o.stderr)[-300:])
except Exception as e: fails.append(str(e)[:400])
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "LENGTHS_TEST_OK"); sys.exit(bool(fails))
