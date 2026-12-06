const { chromium } = require('playwright')
const pages = ['/', '/properties/', '/owners/', '/we-buy-houses/', '/property-management/']
;(async () => {
  const b = await chromium.launch(); let bad = 0
  for (const w of [390, 1440]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 } }); const p = await ctx.newPage()
    const errs = []; p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(String(e)))
    for (const u of pages) {
      await p.goto('http://localhost:4173' + u, { waitUntil: 'networkidle' })
      const r = await p.evaluate(() => ({ sx: document.documentElement.scrollWidth > innerWidth + 1, h1: document.querySelectorAll('h1').length, noalt: [...document.images].filter(i => !i.hasAttribute('alt')).length, broken: [...document.images].filter(i => i.complete && !i.naturalWidth).length, tel: !!document.querySelector('a[href="tel:+15162330110"]'), eyebrow: !!document.querySelector('.eyebrow') }))
      if (r.sx || r.h1 !== 1 || r.noalt || r.broken || !r.tel) { bad++; console.log('FAIL', w, u, JSON.stringify(r)) }
      await p.screenshot({ path: `${process.env.SHOTS}/${w}-${u.replace(/\//g, '_') || 'home'}.png`, fullPage: true })
    }
    if (w === 1440) {
      await p.goto('http://localhost:4173/', { waitUntil: 'networkidle' })
      await p.click('role=tab[name="Sell My House"]'); await p.click('role=tab[name="Manage Property"]')
      await p.click('text=View details >> nth=0'); await p.waitForSelector('role=dialog'); await p.keyboard.press('Escape'); await p.waitForTimeout(500)
      if (await p.$('role=dialog')) { bad++; console.log('FAIL drawer not closing') }
      await p.click('role=button[name="Rental"]').catch(() => {}); 
      await p.fill('#rent', '4000'); 
      await p.fill('input[autocomplete=name]', 'T'); await p.fill('input[type=tel]', '5'); await p.click('role=button[name="Send"]'); await p.waitForSelector('text=this is a preview')
      await p.goto('http://localhost:4173/owners/'); await p.click('role=button[name="What does it cost?"]'); await p.waitForSelector('text=It depends on your property')
    }
    if (errs.length) { bad++; console.log('CONSOLE', w, errs.slice(0, 3)) }
    await ctx.close()
  }
  await b.close(); console.log(bad ? 'WEB_FAIL ' + bad : 'WEB_OK')
})()
