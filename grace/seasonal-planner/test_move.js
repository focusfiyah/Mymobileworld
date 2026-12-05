// Two separate storages (Telegram/Safari page vs Home Screen app) on an iPhone-size screen.
// Usage: node test_move.js URL -> MOVE_OK or failures
const {chromium, devices} = require("playwright");
(async () => {
  const url = process.argv[2].replace(/#.*$/, ""), fails = []; const b = await chromium.launch();
  const opts = {...devices["iPhone 13"], permissions: ["clipboard-read", "clipboard-write"]};
  const A = await b.newContext(opts), pa = await A.newPage(); const errs = []; pa.on("pageerror", e => errs.push(e.message));
  await pa.goto(url + "#focus", {waitUntil: "networkidle"});
  await pa.click("#grp-proven .addbtn"); await pa.fill("#nf-name", "Heated eye mask"); await pa.click("#grp-proven button[type=submit]");
  const sync = await pa.textContent("#sync"); if (!/^Saved on this browser at/.test(sync)) fails.push("sync text: " + sync);
  await pa.click("#copyData"); await pa.waitForFunction(() => /Copied|selected/.test(document.getElementById("msg").textContent), null, {timeout: 5000}).catch(() => fails.push("copy msg"));
  let code = await pa.evaluate(() => navigator.clipboard.readText()).catch(() => "");
  if (!code.startsWith("AHEAD")) { code = await pa.inputValue("#pasteIn"); }
  if (!/^AHEADz?:/.test(code)) fails.push("no code");
  // B = the Home Screen app: its own empty storage
  const B = await b.newContext(opts), pb = await B.newPage(); pb.on("pageerror", e => errs.push(e.message));
  await pb.goto(url + "#focus", {waitUntil: "networkidle"});
  if (await pb.locator(".slot-name:text-is('Heated eye mask')").count()) fails.push("B not empty");
  await pb.click("#pasteBtn"); await pb.fill("#pasteIn", code); await pb.click("#pasteGo");
  await pb.waitForSelector(".slot-name:text-is('Heated eye mask')", {timeout: 4000}).catch(() => fails.push("paste did not load"));
  await pb.reload({waitUntil: "networkidle"});
  if (!(await pb.locator(".slot-name:text-is('Heated eye mask')").count())) fails.push("not kept after reload");
  // bad paste is refused politely
  await pb.click("#pasteBtn"); await pb.fill("#pasteIn", "hello"); await pb.click("#pasteGo");
  await pb.waitForFunction(() => /isn't Ahead of the Game data/.test(document.getElementById("msg").textContent), null, {timeout: 3000}).catch(() => fails.push("bad paste msg"));
  if (!(await pb.locator(".slot-name:text-is('Heated eye mask')").count())) fails.push("bad paste wiped data");
  const sw = await pb.evaluate(() => document.documentElement.scrollWidth); if (sw > 390) fails.push("overflow " + sw);
  await pb.screenshot({path: "/tmp/claude-0/move_iphone.png"});
  if (errs.length) fails.push("errors: " + errs.join("; "));
  console.log(fails.length ? "MOVE_FAIL " + fails.join(" | ") : "MOVE_OK code_len=" + code.length); await b.close();
})();
