// Local/live test of the standalone site. Usage: node test_site.js URL  -> prints SITE_OK or failures
const {chromium} = require("playwright"); const fs = require("fs");
(async () => {
  const url = process.argv[2]; const fails = []; const b = await chromium.launch();
  const ctx = await b.newContext({viewport: {width: 400, height: 900}, acceptDownloads: true});
  const p = await ctx.newPage(); const errs = []; p.on("pageerror", e => errs.push(e.message));
  await p.goto(url, {waitUntil: "networkidle"});
  const o = await p.evaluate(() => ({sw: document.documentElement.scrollWidth, cards: document.querySelectorAll(".card").length, todo: document.querySelectorAll("#todo li").length, man: document.querySelector('link[rel=manifest]')?.href}));
  if (o.sw > 400) fails.push("overflow " + o.sw); if (o.cards < 20) fails.push("cards " + o.cards); if (!o.todo) fails.push("no todo");
  const man = await (await p.request.get(o.man)).json(); if (man.name !== "Ahead of the Game" || man.icons.length < 2) fails.push("manifest");
  for (const ic of man.icons) { const r = await p.request.get(new URL(ic.src, o.man).href); if (r.status() !== 200) fails.push("icon " + ic.src); }
  // note persists after reload
  await p.locator("details summary").first().click(); await p.locator("#list textarea").first().fill("Heart necklace test");
  await p.locator(".checks input").first().check(); await p.reload({waitUntil: "networkidle"});
  const kept = await p.evaluate(() => JSON.parse(localStorage.getItem("ahead-state")||"{}"));
  if (!JSON.stringify(kept).includes("Heart necklace test")) fails.push("note not saved");
  // calendar download
  const [dl] = await Promise.all([p.waitForEvent("download"), p.click("#ics")]);
  const ics = fs.readFileSync(await dl.path(), "utf8");
  const ev = (ics.match(/BEGIN:VEVENT/g)||[]).length;
  if (!ics.startsWith("BEGIN:VCALENDAR") || ev < 50 || !ics.includes("DTSTART;VALUE=DATE:")) fails.push("ics " + ev);
  // backup -> clear -> restore
  const [bk] = await Promise.all([p.waitForEvent("download"), p.click("#backup")]);
  const bkPath = await bk.path(); await p.evaluate(() => localStorage.clear()); await p.reload({waitUntil: "networkidle"});
  await p.setInputFiles("#restore", {name: "b.json", mimeType: "application/json", buffer: fs.readFileSync(bkPath)});
  await p.waitForTimeout(300);
  const back = await p.evaluate(() => localStorage.getItem("ahead-state")||"");
  if (!back.includes("Heart necklace test")) fails.push("restore");
  await p.evaluate(() => localStorage.clear());
  if (errs.length) fails.push("errors " + errs.join("; "));
  console.log(fails.length ? "SITE_FAIL " + fails.join(" | ") : `SITE_OK cards=${o.cards} events=${ev} dl=${dl.suggestedFilename()}`);
  await b.close();
})();
