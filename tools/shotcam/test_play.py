"""Play in the last look always answers: it plays while clips are sending, retries when the phone silently refuses, and says so if it can't. Prints PLAY_TEST_OK."""
import json, os, subprocess, sys, tempfile, urllib.request
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); srv = subprocess.Popen(["node", os.path.join(os.environ.get("SHOTCAM_DIR", HERE), "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"; fails, tmp = [], tempfile.mkdtemp()
def ok(c, m): c or fails.append(m)
def clip(c):
    f = os.path.join(tmp, c + ".webm"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"testsrc=s=180x320:d=6:r=15", "-c:v", "libvpx", "-cpu-used", "8", "-deadline", "realtime", f], check=True); return open(f, "rb").read()
REFUSE = "window.__n = 0; const P = HTMLMediaElement.prototype, play = P.play; P.play = function () { return this.id === 'allVid' && window.__n++ < window.__refuse ? new Promise(() => {}) : play.call(this); };"
moving = "document.getElementById('allVid').currentTime > 0.2"
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"))
        def page(refuse):
            pg = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True).new_page(); pg.set_default_timeout(6000); pg.on("pageerror", lambda e: fails.append("page error " + str(e)))
            pg.add_init_script(f"window.__refuse = {refuse};" + REFUSE); pg.goto(base); pg.click("#newBtn"); pg.fill("#fName", "Gummies"); pg.click("#fType [data-v=free]"); pg.click("#fBy [data-v=Grace]")
            pg.set_input_files("#fRoll", [{"name": c + ".webm", "mimeType": "video/webm", "buffer": data} for c in "ab"]); pg.click("#makeBtn"); pg.wait_for_selector(".shot.done"); pg.click("#sendBtn"); pg.wait_for_selector("#sendView:not([hidden])"); return pg, pg.url.split("list=")[1]
        data = clip("a")
        # while sending: play and picking a clip work, deleting does not
        pg, i = page(0); pg.evaluate("(() => { const f = window.fetch; window.fetch = (u, o) => String(u).includes('/api/take') ? new Promise(() => {}) : f(u, o); })()"); pg.tap("#shareAll"); pg.wait_for_selector("#sendView.sending"); pg.wait_for_timeout(200)
        pg.touchscreen.tap(195, pg.evaluate("(() => { const r = document.getElementById('watchBox').getBoundingClientRect(); return r.top + r.height / 2; })()"))
        try: pg.wait_for_function(moving, timeout=3000)
        except Exception: fails.append("play does nothing while clips are sending")
        ok(pg.evaluate("getComputedStyle(document.querySelector('#takes .take button:last-child')).pointerEvents") == "none", "a clip can be deleted while it is sending")
        # the phone ignores the first try without an error: it retries by itself
        pg, i = page(1); pg.tap("#allPlay")
        try: pg.wait_for_function(moving, timeout=9000)
        except Exception: fails.append("no second try when play is ignored")
        # it never plays: she is told, and can still send
        pg, i = page(99); pg.tap("#allPlay")
        try: pg.wait_for_selector("#playMsg:not([hidden])", timeout=11000); ok("still send" in pg.inner_text("#playMsg"), "message"); ok(pg.is_enabled("#shareAll"), "cannot send")
        except Exception: fails.append("a clip that won't play says nothing")
        pg.tap("#takes .take >> nth=1 >> button.n"); ok(not pg.is_visible("#playMsg"), "old message stays on the next clip"); b.close()
except Exception as e: fails.append(str(e)[:400])
finally: srv.kill()
print("FAILED:\n- " + "\n- ".join(fails) if fails else "PLAY_TEST_OK"); sys.exit(bool(fails))
