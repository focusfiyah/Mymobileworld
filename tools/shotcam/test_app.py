"""End-to-end test of New video in Shot Cam: the real page + the real API code (memory store), headless Chromium, fake camera.
Quick cuts: link fills the name, shots appear at once, one tap films + stops + saves + moves on, no sound recorded, no microphone asked for.
Own script: kept word for word across the cards. Write me a script: waits, then shows the shots when they are saved. Prints APP_TEST_OK."""
import json, os, re, subprocess, sys, tempfile, urllib.error, urllib.request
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
                pg.wait_for_function(f"window.__shotcam.allTakes().then(t => t.length >= {n})", timeout=15000)
                if n == 1:
                    pg.wait_for_function("document.getElementById('cardK').textContent === 'Shot 2 of 6'", timeout=3000)
                    pg.click("#lineBtn"); pg.wait_for_function("document.getElementById('cardK').textContent === 'Shot 1 of 6'", timeout=3000)
                    ok(pg.evaluate("window.__shotcam.allTakes().then(t => t.length)") == 0, "Redo last did not delete the clip")
                    pg.click("#recBtn"); pg.wait_for_function("window.__shotcam.allTakes().then(t => t.length === 1)", timeout=15000)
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
            pg.evaluate("window.__shotcam.markAllSent().then(() => window.__shotcam.tellSent())"); pg.wait_for_timeout(300)
            rec = api(vid); ok(rec["stage"] == "sent" and len(rec["takes"]) == 6, f"sent not recorded: {rec['stage']}")
            # --- own script, word for word
            new("own"); pg.fill("#fName", "Plush Heart Pillow"); pg.fill("#fScript", SCRIPT); calm("new-own")
            pg.click("#makeBtn"); pg.wait_for_selector(".shot"); rec = api(re.search("list=(.+)", pg.url)[1])
            ok(" ".join(s["line"] for s in rec["shots"]).split() == SCRIPT.split(), "own script changed: " + str([s["line"] for s in rec["shots"]]))
            ok(len(rec["shots"]) == 4 and rec["by"] == "Grace", f"own script split into {[s['line'] for s in rec['shots']]}")
            calm("list-own")
            new("own"); pg.fill("#fName", "Pillow"); pg.fill("#fScript", SCRIPT); pg.click("#fVoice [data-v=vo]"); pg.click("#makeBtn"); pg.wait_for_selector(".shot")
            rec = api(re.search("list=(.+)", pg.url)[1]); ok(rec["shots"][-1]["frame"] == "voice" and rec["shots"][-1]["line"].split() == SCRIPT.split(), "voiceover card wrong")
            # --- Azariah writes the script
            new("script"); pg.fill("#fName", "Pillow"); pg.click("#makeBtn"); pg.wait_for_selector("#listView:not([hidden])")
            pg.wait_for_function("document.getElementById('sub').textContent.includes('writing your script')", timeout=5000); calm("waiting")
            rec = api(re.search("list=(.+)", pg.url)[1]); ok(rec["stage"] == "waiting", "script request not waiting")
            rec.update(stage="filming", shots=[{"n": 1, "direction": "Say it", "line": "Hi", "frame": "close", "hand": None, "seconds": 3}])
            urllib.request.urlopen(urllib.request.Request(base + "__set", data=json.dumps({"key": "list/" + rec["id"], "value": rec}).encode(), method="POST"))
            pg.reload(); pg.wait_for_selector(".shot")
            # --- home shows every video with where it is
            pg.goto(base); pg.wait_for_function("document.querySelectorAll('.vid').length === 4 && document.getElementById('vids').textContent.includes('Takes sent')", timeout=5000); calm("home")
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
