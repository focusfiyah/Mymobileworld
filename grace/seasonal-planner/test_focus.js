// Test the 10-Product Focus feature. Usage: node test_focus.js URL -> FOCUS_OK or failures
const {chromium} = require("playwright"); const fs = require("fs");
(async () => {
  const url = process.argv[2].replace(/#.*$/, ""), fails = []; const b = await chromium.launch();
  const ctx = await b.newContext({viewport: {width: 400, height: 900}, acceptDownloads: true}); const p = await ctx.newPage();
  const errs = []; p.on("pageerror", e => errs.push(e.message));
  await p.goto(url + "#focus", {waitUntil: "networkidle"}); await p.evaluate(() => localStorage.clear()); await p.reload({waitUntil: "networkidle"});
  const add = async (cat, name) => { await p.click(`#grp-${cat} .addbtn`); await p.fill("#nf-name", name); if (cat === "seasonal") await p.selectOption("#nf-mom", {index: 2}); await p.fill("#nf-link", "https://shop.tiktok.com/view/product/123"); await p.click(`#grp-${cat} button[type=submit]`); };
  const plan = {proven: ["P1", "P2", "P3"], evergreen: ["E1", "E2"], seasonal: ["S1", "S2", "S3"], testing: ["T1"], trending: ["R1"]};
  for (const [c, ns] of Object.entries(plan)) for (const n of ns) await add(c, n);
  const filled = await p.locator(".kpis b").first().textContent(); if (filled !== "10/10") fails.push("filled " + filled);
  if (await p.locator(".addbtn").count()) fails.push("empty slots left");
  await p.screenshot({path: "/tmp/claude-0/focus_dash.png", fullPage: true});
  // full category refuses an 11th via plan + add-to-lineup absent
  await p.click("text=+ Plan a product"); await p.fill("#nf-name", "Valentine bear"); await p.selectOption("#nf-cat", "seasonal"); await p.selectOption("#nf-mom", {index: 1}); await p.click("text=Save to Up next");
  if (!(await p.locator("text=Seasonal is full").count())) fails.push("planned row missing 'full' note");
  // product page: testing T1
  await p.click("button.slot-name:text-is('T1')");
  await p.waitForSelector("#pt-name", {timeout: 3000}).catch(() => fails.push("product page"));
  await p.click("button[role=tab]:has-text('Results')");
  await p.fill("#rs-video", "https://www.tiktok.com/@x/video/1"); await p.fill("#rs-views", "12000"); await p.fill("#rs-sales", "4"); await p.fill("#rs-earn", "23.5"); await p.click("text=Save results");
  await p.click("text=Set as winner");
  const kp = await p.locator(".kpis b").allTextContents(); if (kp[0] !== "4" || !kp[1].includes("23.5")) fails.push("stats " + kp.join(","));
  await p.click("button[role=tab]:has-text('Ideas')");
  await p.fill("#id-text", "1. Hook one\n- Hook two\nHook three"); await p.click("text=Save ideas");
  if ((await p.locator(".idea").count()) !== 3) fails.push("ideas " + await p.locator(".idea").count());
  await p.click("button[role=tab]:has-text('Scripts')");
  await p.fill("#sc-title", "Gift angle"); await p.fill("#sc-text", "Line one.\nLine two."); await p.click("text=Save script");
  if ((await p.locator("details.item").count()) !== 1) fails.push("script");
  await p.screenshot({path: "/tmp/claude-0/focus_product.png", fullPage: true});
  // back, promote T1 -> proven should be refused (full); replace P3 then promote
  await p.click("text=← Back to lineup");
  await p.click("#grp-testing >> text=Move to Proven");
  if (!(await p.locator("#msg:has-text('Proven is full')").count())) fails.push("promote refusal");
  await p.locator("#grp-proven .slot").nth(2).locator("text=Replace").click();
  await p.click("text=Bench it and add a new one"); await p.click("#grp-proven >> text=Cancel");
  await p.click("#grp-testing >> text=Move to Proven");
  const proven = await p.locator("#grp-proven .slot-name").allTextContents(); if (!proven.includes("T1")) fails.push("promote " + proven);
  if (!(await p.locator("#grp-testing .addbtn").count())) fails.push("testing spot not open");
  if (!(await p.locator("summary:has-text('Bench and swap history (1)')").count())) fails.push("bench");
  // persists + backup contains products
  await p.reload({waitUntil: "networkidle"});
  if ((await p.locator(".slot-name").count()) < 10) fails.push("persist " + await p.locator(".slot-name").count());
  const [bk] = await Promise.all([p.waitForEvent("download"), p.click("#backup")]);
  const data = JSON.parse(fs.readFileSync(await bk.path(), "utf8")); if ((data.products || []).length !== 11) fails.push("backup products " + (data.products || []).length);
  const sw = await p.evaluate(() => document.documentElement.scrollWidth); if (sw > 400) fails.push("overflow " + sw);
  // countdown tab still works
  await p.click("#nav button[data-v=countdown]"); if ((await p.locator("#list .card").count()) < 20) fails.push("countdown tab");
  if (errs.length) fails.push("errors: " + errs.join("; "));
  await p.evaluate(() => localStorage.clear());
  console.log(fails.length ? "FOCUS_FAIL " + fails.join(" | ") : "FOCUS_OK products=" + data.products.length); await b.close();
})();
