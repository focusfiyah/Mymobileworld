#!/usr/bin/env python3
"""Make the standalone (outside Claude) site from the artifact page app/ahead.html -> site/index.html.
Removes the Claude-only parts (account sync, desktop install), adds a browser download for the calendar file,
backup/restore of notes, install prompt and offline support (manifest + sw.js)."""
src = open("app/ahead.html").read()
def rep(old, new):
    global src
    assert src.count(old) == 1, (old[:70], src.count(old)); src = src.replace(old, new)
def cut(a, b):
    global src
    i = src.index(a); j = src.index(b, i); src = src[:i] + src[j:]
cut('  function flush() {', '  function merge(data) {')
rep('  var store = null;         // db doc ref when signed in\n  var saveTimer = null, saving = false, pending = false;\n', '')
rep('  // ---- saving: Claude account (db) when signed in, else this device ----', '  // ---- saving: this device ----')
rep('  function queueSave() { local(false); clearTimeout(saveTimer); saveTimer = setTimeout(flush, 800); }',
    '  function queueSave() { local(false); }')
rep('<title>Ahead of the Game</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n', '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Ahead of the Game</title>
<meta name="description" content="TikTok Shop holiday countdown: know what to pick, film and post 2 to 3 months ahead of every shopping moment.">
<meta name="theme-color" content="#FF4F1F">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
''')
rep('<script type="application/json" id="claude-artifacts-manifest">{"permissions": []}</script>\n', '')
rep('html, body { background: var(--bg); color: var(--ink); }',
    '*, *::before, *::after { box-sizing: border-box; }\nhtml { padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); -webkit-text-size-adjust: 100%; }\nhtml, body { background: var(--bg); color: var(--ink); margin: 0; }\n[hidden] { display: none !important; }')
rep('</style>\n\n<div class="wrap">', '</style>\n</head>\n<body>\n<div class="wrap">')
rep('''      <button id="install" hidden>Install on this computer</button>
      <span class="sync" id="sync">Saving on this device</span>''', '''      <button id="install" hidden>Install the app</button>
      <button id="backup">Back up my notes</button>
      <button id="restoreBtn">Restore notes</button>
      <input type="file" id="restore" accept=".json,application/json" hidden>
      <span class="sync" id="sync">Notes save on this device</span>''')
rep('''      <p><b>Computer:</b> in the Claude desktop app, tap <b>Install on this computer</b> above. In Chrome or Edge, use the menu and choose <b>Install page as app</b> or <b>Create shortcut</b>.</p>
      <p class="note">Sign in to Claude on each device and your notes follow you. Dates marked "about" are seasons; check TikTok Seller Center for each year's sale dates.</p>''', '''      <p><b>Computer:</b> in Chrome or Edge, click <b>Install the app</b> above, or the install icon at the right end of the address bar. On a Mac with Safari, use File, then <b>Add to Dock</b>.</p>
      <p>Once it's installed, it works without internet.</p>
      <p class="note">Your notes stay on the device you type them on. To move them to another phone or computer, tap <b>Back up my notes</b>, send yourself the file, then tap <b>Restore notes</b> on the other device. Dates marked "about" are seasons; check TikTok Seller Center for each year's sale dates.</p>''')
start = src.index('  var msg = document.getElementById("msg");')
src = src[:start] + '''  var msg = document.getElementById("msg");
  function download(name, text, type) {
    var url = URL.createObjectURL(new Blob([text], { type: type }));
    var a = document.createElement("a"); a.href = url; a.download = name; document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 4000);
  }
  document.getElementById("ics").addEventListener("click", function () {
    download("ahead-of-the-game.ics", buildIcs(), "text/calendar");
    msg.textContent = "Downloaded. Open the file and choose Add All: every step date goes into your calendar with a 9 am reminder.";
  });
  document.getElementById("backup").addEventListener("click", function () {
    download("ahead-of-the-game-notes-" + ymd(today()) + ".json", JSON.stringify({ app: "ahead-of-the-game", v: 1, lead: state.lead, notes: state.notes }, null, 1), "application/json");
    msg.textContent = "Backup saved. Send the file to yourself, then use Restore notes on your other device.";
  });
  var fileIn = document.getElementById("restore");
  document.getElementById("restoreBtn").addEventListener("click", function () { fileIn.click(); });
  fileIn.addEventListener("change", function () {
    var f = fileIn.files && fileIn.files[0]; if (!f) return;
    var r = new FileReader();
    r.onload = function () {
      try { var data = JSON.parse(r.result); if (!data || data.app !== "ahead-of-the-game") throw 0; merge(data); local(false); render(); msg.textContent = "Notes restored."; }
      catch (e) { msg.textContent = "That file isn't an Ahead of the Game backup. Pick the file that starts with ahead-of-the-game-notes."; }
      fileIn.value = "";
    };
    r.readAsText(f);
  });

  // ---- install as an app (Chrome, Edge, Android) + offline ----
  var deferred = null, inst = document.getElementById("install");
  window.addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); deferred = e; inst.hidden = false; });
  inst.addEventListener("click", function () { if (!deferred) return; deferred.prompt(); deferred.userChoice.then(function () { deferred = null; inst.hidden = true; }); });
  window.addEventListener("appinstalled", function () { inst.hidden = true; msg.textContent = "Installed. Look for Ahead of the Game with your apps."; });
  if ("serviceWorker" in navigator && location.protocol === "https:") navigator.serviceWorker.register("sw.js").catch(function () {});
})();
</script>
</body>
</html>
'''
for gone in ["claude", "store.", "store =", "flush", "onSnapshot"]:
    assert gone not in src, gone
open("site/index.html", "w").write(src)
print("INDEX_OK", len(src))
