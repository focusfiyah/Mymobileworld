"""Before sending, all clips play back to back; any can be filmed again or deleted, and only what is left is sent. Prints REVIEW_TEST_OK."""
import json, os, subprocess, sys, tempfile, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, shots = [], os.environ.get("SHOTCAM_SHOTS"); tmp = tempfile.mkdtemp()
def ok(c, m): c or fails.append(m)
def clip(c):
    f = os.path.join(tmp, c + ".webm"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color={c}:s=360x640:d=0.8:r=15", "-c:v", "libvpx", f], check=True); return open(f, "rb").read()
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"), args=["--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream", "--autoplay-policy=no-user-gesture-required"])
        ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots else 1, is_mobile=True, has_touch=True, permissions=["camera", "microphone"]); pg = ctx.new_page(); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(base); pg.click("#newBtn"); pg.fill("#fName", "Pillow"); pg.click("#fType [data-v=free]"); pg.click("#fBy [data-v=Grace]")
        pg.set_input_files("#fRoll", [{"name": c + ".webm", "mimeType": "video/webm", "buffer": clip(c)} for c in ("red", "green", "blue")])
        pg.click("#makeBtn"); pg.wait_for_selector(".shot.done"); vid = pg.url.split("list=")[1]; pg.click("#sendBtn"); pg.wait_for_selector("#sendView:not([hidden])")
        stage = lambda: json.load(urllib.request.urlopen(base + "api/list?id=" + vid))
        takes = lambda: pg.evaluate("window.__shotcam.allTakes().then(t => t.sort((a, b) => a.n - b.n).map(x => [x.n, x.source, x.size]))")
        colour = """() => { const v = document.getElementById('allVid'), c = document.createElement('canvas'); c.width = c.height = 1; const x = c.getContext('2d'); x.drawImage(v, 0, 0, 1, 1); const d = [...x.getImageData(0, 0, 1, 1).data].slice(0, 3); return d.indexOf(Math.max(...d)); }"""
        ok(stage()["stage"] == "filming" and pg.inner_text("#npK") == "Clip 1 of 3", "review did not open before sending")
        # one tap plays all three in order, then stops at the start
        pg.evaluate("window.__seen = []; document.getElementById('allVid').addEventListener('playing', () => window.__seen.push(document.getElementById('npK').textContent))"); pg.click("#allPlay")
        pg.wait_for_timeout(300); ok(pg.evaluate(colour) == 0, "first clip is not the first one filmed"); pg.wait_for_function("window.__seen.length >= 3 && document.getElementById('npK').textContent === 'Clip 1 of 3' && document.getElementById('allVid').paused", timeout=9000)
        ok(pg.evaluate("window.__seen") == ["Clip 1 of 3", "Clip 2 of 3", "Clip 3 of 3"], f"played {pg.evaluate('window.__seen')}")
        pg.click("#takes .take >> nth=1 >> button.n"); pg.wait_for_timeout(300); ok(pg.inner_text("#npK") == "Clip 2 of 3" and pg.evaluate(colour) == 1, "tapping a clip does not play it"); shots and pg.screenshot(path=os.path.join(shots, "review.png"))
        ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), "scrolls sideways")
        # film clip 2 again: changing her mind keeps the old one, keeping the new one replaces it
        before = takes(); pg.click("#npRedo"); pg.wait_for_function("document.getElementById('preview').videoWidth > 0"); pg.click("#backBtn"); pg.wait_for_selector("#sendView:not([hidden])"); ok(takes() == before, "going back lost the old take")
        pg.click("#npRedo"); pg.wait_for_function("document.getElementById('preview').videoWidth > 0"); pg.click("#recBtn"); pg.wait_for_selector("#recBtn.on", timeout=8000); pg.wait_for_timeout(1200); pg.click("#recBtn"); pg.wait_for_selector("#reviewView:not([hidden])"); pg.click("#keepBtn")
        pg.wait_for_selector("#sendView:not([hidden])"); pg.wait_for_function("document.querySelectorAll('#takes .take').length === 3"); t = takes(); ok([x[0] for x in t] == [1, 2, 3] and t[1][1] == "page" and [t[0], t[2]] == [before[0], before[2]], f"film again: {t}"); ok(pg.inner_text("#npK") == "Clip 2 of 3", "lost her place")
        # delete the last one, then send: only what is left goes
        d = pg.locator("#takes .take >> nth=2").get_by_text("Delete"); d.click(); pg.locator("#takes .take >> nth=2").get_by_text("Sure?").click(); pg.wait_for_function("document.querySelectorAll('#takes .take').length === 2"); ok(stage()["stage"] == "filming", "sent too early")
        pg.click("#shareAll"); pg.wait_for_selector("#doneView:not([hidden])", timeout=20000); r = stage(); ok(r["stage"] == "sent" and len(r["takes"]) == 2, f"sent {r.get('takes')}")
        ok(not errs, "page errors: " + "; ".join(errs)); b.close()
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "REVIEW_TEST_OK"); sys.exit(bool(fails))
