"""End-to-end test of New video in Shot Cam: the real page + the real API code (memory store), headless Chromium, fake camera.
Quick cuts: link fills the name, shots appear at once, one tap films + stops + saves + moves on, no sound recorded, no microphone asked for.
Own script: kept word for word across the cards. Write me a script: waits, then shows the shots when they are saved. Prints APP_TEST_OK."""
import json, os, re, subprocess, sys, tempfile, urllib.error, urllib.parse, urllib.request
from playwright.sync_api import sync_playwright
from test_shotcam import badge_clear
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = 'Why is nobody talking about this? It\'s 3.5 inches wide, so it fits your bag.\nMy sister said "get two." So I did!\nIt\'s in the orange cart.'


def main():
    srv = subprocess.Popen(["node", os.path.join(HERE, "dev_server.mjs")], stdout=subprocess.PIPE, text=True)
    base = f"http://127.0.0.1:{srv.stdout.readline().strip()}/"
    api = lambda i: json.load(urllib.request.urlopen(base + "api/list?id=" + i))
    fails, shots_dir = [], os.environ.get("SHOTCAM_SHOTS")
    def ok(c, m):
        if not c: fails.append(m)
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=os.environ.get("SHOTCAM_CHROME", "/opt/pw-browsers/chromium"), args=["--use-fake-device-for-media-stream", "--use-fake-ui-for-media-stream", "--autoplay-policy=no-user-gesture-required"])
            ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2 if shots_dir else 1, is_mobile=True, has_touch=True, permissions=["camera"])
            pg = ctx.new_page(); errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            def wait_takes(n):   # poll here: wait_for_function treats a promise as true at once
                for _ in range(150):
                    if pg.evaluate("window.__shotcam.allTakes().then(t => t.length)") == n: return
                    pg.wait_for_timeout(100)
                raise AssertionError(f"never reached {n} saved takes")
            def snap(n):
                if shots_dir: pg.screenshot(path=os.path.join(shots_dir, n + ".png"))
            def calm(n):
                badge_clear(pg, n, fails); ok(not pg.evaluate("document.documentElement.scrollWidth > innerWidth"), n + " scrolls sideways"); snap(n)
            def new(kind):
                pg.goto(base); pg.wait_for_selector("#homeView:not([hidden])"); pg.click("#newBtn"); pg.click(f"#fType [data-v={kind}]")
            # --- quick cuts
            new("quick"); calm("new-quick")
            pg.click("#makeBtn"); ok(pg.is_visible("#fErr"), "no message when the name is missing")
            pg.fill("#fLink", "Check this out https://www.tiktok.com/t/PRODUCT/")
            pg.wait_for_function("document.getElementById('fName').value === 'Plush Heart Pillow'", timeout=5000)
            pg.fill("#fShow", "the zipper\nthe size"); pg.click("#fBy [data-v=Grace]"); pg.click("#makeBtn")
            pg.wait_for_selector(".shot"); vid = re.search("list=(.+)", pg.url)[1]
            ok(vid == "plush-heart-pillow-6344-quick", f"product code {vid}")
            rec = api(vid)
            ok(len(rec["shots"]) == 6 and rec["length"] == 7 and rec["product_id"] == "1732738096900706344" and rec["by"] == "Grace", f"quick record wrong: {rec}")
            ok(sum("Show this:" in s["direction"] for s in rec["shots"]) == 2, "must-show items missing")
            calm("list-quick")
            pg.evaluate("() => { window.__gum = []; const g = navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices); navigator.mediaDevices.getUserMedia = c => { window.__gum.push(c.audio); return g(c); }; }")
            pg.locator(".shot").first.click()
            pg.wait_for_function("document.getElementById('preview').videoWidth > 0", timeout=10000); calm("camera-quick")
            for n in range(1, 7):
                pg.click("#recBtn")   # one tap: it must stop, save and move on alone
                wait_takes(n)
                if n == 1:
                    pg.wait_for_function("document.getElementById('cardK').textContent === 'Shot 2 of 6'", timeout=3000)
                    pg.click("#lineBtn"); pg.wait_for_function("document.getElementById('cardK').textContent === 'Shot 1 of 6'", timeout=3000)
                    ok(pg.evaluate("window.__shotcam.allTakes().then(t => t.length)") == 0, "Redo last did not delete the clip")
                    pg.click("#recBtn"); wait_takes(1)
                pg.wait_for_timeout(300)
            pg.wait_for_selector("#listView:not([hidden])", timeout=5000)
            ok(pg.evaluate("window.__gum.every(a => a === false)"), "quick cuts asked for the microphone")
            takes = pg.evaluate("window.__shotcam.allTakes().then(t => t.map(x => ({name: x.name})))")
            ok([t["name"].split(".")[0] for t in takes] == [f"{vid} S0{n} take1" for n in range(1, 7)], f"names {takes}")
            with tempfile.NamedTemporaryFile(suffix=".mp4") as f:
                data = pg.evaluate("window.__shotcam.allTakes().then(async t => Array.from(new Uint8Array(await t[0].blob.arrayBuffer())))")
                f.write(bytes(data)); f.flush()
                kinds = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", f.name], capture_output=True, text=True).stdout.split()
                ok(kinds == ["video"], f"quick clip streams {kinds}, expected video only")
            old = json.dumps({"id": vid, "takes": [{"name": f"{vid} S01 take1.mp4", "size": len(data)}]}).encode()
            try: urllib.request.urlopen(urllib.request.Request(base + "api/sent", data=old, method="POST")); ok(False, "accepted as sent with nothing uploaded")
            except urllib.error.HTTPError as e: ok(e.code == 409, f"unproven sent gave {e.code}")
            pg.evaluate("window.__shotcam.markAllSent()"); pg.click("#backBtn") if pg.is_visible("#backBtn") else None; pg.reload(); pg.wait_for_selector(".shot.done")   # takes the old app called sent
            ok("(6)" in pg.inner_text("#sendBtn"), "old takes cannot be sent again"); pg.click("#sendBtn"); pg.wait_for_selector("#sendView:not([hidden])"); calm("send")
            urllib.request.urlopen(base + "__drop?n=99"); pg.evaluate("() => { const s = window.setTimeout; window.setTimeout = (f, t, ...a) => s(f, Math.min(t, 50), ...a); }"); pg.click("#shareAll")
            pg.wait_for_function("document.getElementById('shareAll').textContent === 'Carry on sending'", timeout=25000); ok(api(vid)["stage"] == "filming", "a failed upload was called sent")
            urllib.request.urlopen(base + "__drop?n=2"); pg.click("#shareAll"); pg.wait_for_selector("#doneView:not([hidden])", timeout=20000)
            rec = api(vid); ok(rec["stage"] == "sent" and len(rec["takes"]) == 6, f"sent not recorded: {rec['stage']}")
            got = urllib.request.urlopen(base + "__bytes?" + urllib.parse.urlencode({"p": f"take/{vid}/S01_take1.mp4~"})).read(); ok(got == bytes(data), f"uploaded clip differs: {len(got)} of {len(data)} bytes")
            ok(not pg.is_visible("#clearBtn") and pg.inner_text("#doneHead") == "Sent" and "arrived" in pg.inner_text("#doneHint"), "sent screen wrong: " + pg.inner_text("#doneView")); calm("sent")
            pg.route("**/api/list?*", lambda r: r.fulfill(json={**rec, "live": True, "stage": "cutting"})); pg.evaluate("window.__shotcam_done()"); pg.wait_for_selector("#doneView:not([hidden])")
            ok(pg.is_visible("#clearBtn") and not pg.is_visible("#againBtn"), "clear should show once editing starts"); pg.unroute("**/api/list?*")
            # --- own script, word for word
            new("own"); pg.fill("#fName", "Plush Heart Pillow"); pg.fill("#fScript", SCRIPT); calm("new-own")
            pg.click("#makeBtn"); pg.wait_for_selector(".shot"); rec = api(re.search("list=(.+)", pg.url)[1])
            ok(" ".join(s["line"] for s in rec["shots"]).split() == SCRIPT.split(), "own script changed: " + str([s["line"] for s in rec["shots"]]))
            ok(len(rec["shots"]) == 4 and rec["by"] == "Grace", f"own script split into {[s['line'] for s in rec['shots']]}")
            calm("list-own")
            new("own"); pg.fill("#fName", "Pillow"); pg.fill("#fScript", SCRIPT); pg.click("#fVoice [data-v=vo]"); pg.click("#makeBtn"); pg.wait_for_selector(".shot")
            rec = api(re.search("list=(.+)", pg.url)[1]); ok(rec["shots"][-1]["frame"] == "voice" and rec["shots"][-1]["line"].split() == SCRIPT.split(), "voiceover card wrong")
            # --- freestyle: film it here, sound kept, as many clips as she likes
            new("free"); pg.fill("#fName", "Pillow"); calm("new-free"); pg.click("#makeBtn"); pg.wait_for_selector(".shot"); fid = re.search("list=(.+)", pg.url)[1]
            ok(api(fid)["type"] == "free" and api(fid)["voice"] == "camera" and pg.locator(".shot").count() == 1, "freestyle did not open with one clip")
            pg.locator(".shot").first.click(); pg.wait_for_function("document.getElementById('preview').videoWidth > 0", timeout=10000)
            for n in (1, 2):
                pg.click("#recBtn"); pg.wait_for_function("document.querySelector('#recBtn.on')", timeout=8000); pg.wait_for_timeout(900)
                pg.click("#recBtn"); pg.wait_for_selector("#reviewView:not([hidden])"); pg.click("#keepBtn"); wait_takes(n); pg.wait_for_timeout(300)
                ok(pg.inner_text("#cardK") == f"Clip {n + 1}", "freestyle did not move to the next clip: " + pg.inner_text("#cardK"))
            calm("camera-free"); pg.click("#backBtn"); pg.wait_for_selector("#listView:not([hidden])"); pg.wait_for_function("document.querySelectorAll('.shot.done').length === 2"); calm("list-free")
            ok("2 clips filmed" in pg.inner_text("#sub") and pg.is_enabled("#sendBtn"), "freestyle count wrong: " + pg.inner_text("#sub"))
            # --- freestyle: videos she already has, no sound
            new("free"); pg.fill("#fName", "Pillow"); pg.click("#fSound [data-v=none]"); ok(pg.is_visible("#fLen"), "silent freestyle has no length choice")
            pg.set_input_files("#fRoll", [{"name": f"IMG_{i}.mp4", "mimeType": "video/mp4", "buffer": bytes(data)} for i in range(3)]); calm("new-free-roll")
            pg.click("#makeBtn"); pg.wait_for_selector(".shot.done"); rid = re.search("list=(.+)", pg.url)[1]
            ok(pg.locator(".shot.done").count() == 3 and pg.is_enabled("#sendBtn") and api(rid)["voice"] == "none" and api(rid)["length"] == 7, "picked videos not ready to send"); wait_takes(3)
            pg.click("#sendBtn"); pg.click("#shareAll"); pg.wait_for_selector("#doneView:not([hidden])", timeout=20000)
            ok([t["name"] for t in api(rid)["takes"]] == [f"{rid} S0{n} take1 phone.mp4" for n in (1, 2, 3)], "picked video names wrong")
            # --- Azariah writes the script
            new("script"); pg.fill("#fName", "Pillow"); pg.click("#makeBtn"); pg.wait_for_selector("#listView:not([hidden])")
            pg.wait_for_function("document.getElementById('sub').textContent.includes('writing your script')", timeout=5000); calm("waiting")
            rec = api(re.search("list=(.+)", pg.url)[1]); ok(rec["stage"] == "waiting", "script request not waiting")
            rec.update(stage="filming", shots=[{"n": 1, "direction": "Say it", "line": "Hi", "frame": "close", "hand": None, "seconds": 3}])
            urllib.request.urlopen(urllib.request.Request(base + "__set", data=json.dumps({"key": "list/" + rec["id"], "value": rec}).encode(), method="POST"))
            pg.reload(); pg.wait_for_selector(".shot")
            # --- home shows every video with where it is
            def tab(t):
                pg.click(f".tab[data-t={t}]"); return pg.inner_text("#vids")
            pg.goto(base); pg.wait_for_selector(".vid")
            ok(pg.locator(".vid").count() == 4 and pg.locator(".tab[data-t=film]").get_attribute("aria-selected") == "true", "To film tab should hold the 4 unsent videos")
            ok("Script being written" not in pg.inner_text("#vids") and "4 shots to film" in pg.inner_text("#vids"), "To film text wrong: " + pg.inner_text("#vids")); calm("home")
            t = tab("edit"); ok(pg.locator(".vid").count() == 2 and "Takes sent" in t and pg.locator(".strip i").count() == 9, "Editing tab wrong: " + t); calm("home-editing")
            ok("No finished videos yet" in tab("ready"), "Ready tab has no empty message"); calm("home-empty")
            rec = api(vid); rec.update(stage="ready", review_url="https://example.com/cut"); urllib.request.urlopen(urllib.request.Request(base + "__set", data=json.dumps({"key": "list/" + vid, "value": rec}).encode(), method="POST"))
            pg.goto(base); pg.wait_for_selector(".vid"); tab("ready"); ok(pg.get_attribute(".watch", "href") == "https://example.com/cut", "no Watch it button on a finished video"); calm("home-ready")
            ok(not errs, "page errors: " + "; ".join(errs)); b.close()
        for body, want in (({"id": "../x", "product": "a", "type": "quick"}, 400), ({"id": "abc-quick", "product": "a", "type": "nope"}, 400), ({"id": vid, "product": "a", "type": "quick"}, 409)):
            try: got = urllib.request.urlopen(urllib.request.Request(base + "api/new", data=json.dumps(body).encode(), method="POST")).status
            except urllib.error.HTTPError as e: got = e.code
            ok(got == want, f"api/new {body} gave {got}, expected {want}")
    finally:
        srv.kill()
    if fails: print("FAILED:\n- " + "\n- ".join(fails)); sys.exit(1)
    print("APP_TEST_OK")


if __name__ == "__main__":
    main()
