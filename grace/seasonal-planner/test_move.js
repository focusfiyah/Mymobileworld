// Two separate storages (Telegram/Safari page vs Home Screen app) on an iPhone-size screen.
// Usage: node test_move.js URL -> MOVE_OK or failures
const {chromium, devices} = require("playwright"); const zlib = require("zlib");
(async () => {
  const url = process.argv[2].replace(/#.*$/, ""), fails = []; const b = await chromium.launch();
  const opts = {...devices["iPhone 13"], permissions: ["clipboard-read", "clipboard-write"]};
  const errs = [];
  // A = Telegram link, with NO clipboard permission (copy may fail there): code must still be shown to copy by hand
  const A = await b.newContext({...devices["iPhone 13"]}), pa = await A.newPage(); pa.on("pageerror", e => errs.push(e.message));
  await pa.goto(url + "#focus", {waitUntil: "networkidle"});
  await pa.click("#grp-proven .addbtn"); await pa.fill("#nf-name", "Heated eye mask"); await pa.click("#grp-proven button[type=submit]");
  const sync = await pa.textContent("#sync"); if (!/^Saved on this browser at/.test(sync)) fails.push("sync text: " + sync);
  await pa.click("#copyData");
  await pa.waitForSelector("#copyPanel:not([hidden])", {timeout: 3000}).catch(() => fails.push("code box not shown"));
  const code = await pa.inputValue("#codeOut"); if (!/^AHEAD:[A-Za-z0-9+/=]+~END$/.test(code)) fails.push("code " + code.slice(0, 20));
  // B = Home Screen app: its own empty storage, clipboard allowed
  const B = await b.newContext(opts), pb = await B.newPage(); pb.on("pageerror", e => errs.push(e.message));
  await pb.goto(url + "#focus", {waitUntil: "networkidle"});
  const load = async (text) => { await pb.click("#pasteBtn"); await pb.fill("#pasteIn", text); await pb.click("#pasteGo"); await pb.waitForFunction(() => !/Loading/.test(document.getElementById("pasteMsg").textContent) && document.getElementById("pasteMsg").textContent, null, {timeout: 4000}).catch(() => {}); return pb.textContent("#pasteMsg"); };
  let m = await load(""); if (!/empty/.test(m)) fails.push("empty msg: " + m);
  m = await load("hello"); if (!/isn't the data code/.test(m)) fails.push("bad msg: " + m);
  m = await load(code.slice(0, 40)); if (!/part of the code|isn't the data code/.test(m)) fails.push("cut msg: " + m);
  m = await load("Here you go:\n" + code.slice(0, 30) + "\n" + code.slice(30) + "  thanks!"); // extra words + line break from a messy paste
  if (!/^Done\. Loaded 1 product/.test(m)) fails.push("load msg: " + m);
  await pb.reload({waitUntil: "networkidle"});
  if (!(await pb.locator(".slot-name:text-is('Heated eye mask')").count())) fails.push("not kept after reload");
  // Paste-from-clipboard button
  await pb.evaluate(c => navigator.clipboard.writeText(c), code); await pb.click("#pasteBtn"); await pb.click("#pasteClip"); await pb.waitForFunction(() => document.getElementById("pasteIn").value.length > 10, null, {timeout: 3000}).catch(() => {});
  if ((await pb.inputValue("#pasteIn")) !== code) fails.push("paste button");
  // an older compressed code from the earlier version still loads
  const old = "AHEADz:" + zlib.deflateRawSync(Buffer.from(JSON.stringify({app: "ahead-of-the-game", v: 2, lead: [90, 75, 60, 14], notes: {}, products: [{id: "o1", name: "Old code item", cat: "proven", status: "planned", scripts: [], ideas: [], perf: []}]}))).toString("base64");
  m = await load(old); if (!/^Done/.test(m)) fails.push("old code: " + m);
  const sw = await pb.evaluate(() => document.documentElement.scrollWidth); if (sw > 390) fails.push("overflow " + sw);
  await pa.screenshot({path: "/tmp/claude-0/move_copy.png"});
  if (errs.length) fails.push("errors: " + errs.join("; "));
  console.log(fails.length ? "MOVE_FAIL " + fails.join(" | ") : "MOVE_OK code_len=" + code.length); await b.close();
})();
