# Grace portfolio gates (round 3), for `grace/portfolio/GATES.md`

Sources: Skool UGC course (Portfolio, Pitching, $10k lessons), Script Templates prompts, Downloadable Resources (portfolio kit), coach replies, and the portal "Review My Portfolio" read of Grace's page on 2026-11-15. Run before every outreach round. Nothing is published, sent or changed without Ralph's OK (his Netlify rule: batch changes; the Cloudflare copy needs the same fixes).

## 1. The 5-second test (Claude plays the brand)

Open the page as a stranger, five seconds, then write the answer to each:
1. Can you tell what she does?
2. Can you see good work immediately?
3. Do you trust her?
4. Can you picture her making content for your brand?
5. Does she seem easy to work with?
6. Do you know how to contact her right away?
Final: "Would you hire this creator over the other 20 portfolios sitting in your inbox?" If any answer hesitates, fix THAT first ("don't rebuild everything just because you think you need a prettier website"). Page flow the course wants: who are you, show me your work, why should I trust you, what is it like to work with you, how do I hire you.
"So what?" test on every line about Grace ("I live in California." So what? "I can create outdoor content year-round."). The headline talks to the brand, not about her ("The UGC creator you've been looking for" beats "Hi, I'm Sarah!").

## 2. Category gaps

Her roadmap names brand fits: baby and toddler, pet, family and home, hair and personal care. Rule: for every category she wants deals in, at least one example (course: "If they can't see anything remotely similar to what they need, you're making them take a bigger leap"). The page lists beauty, hair, fashion, jewelry, baby and family, home: there is NO pet example (wag bags are not a pet item). Options for Ralph and Grace: she films one pet sample, or the category stays off the page. A sample made without a brand is labelled "Content Sample", never passed off as paid work. Pick 6 to 8 strong examples, not 20 random ones; "you can definitely have more than 6" (Gibran 10/2). Views do not matter to a brand: they cannot see the count; the 200-view video can be the better piece.
Course note: it accepts AI-made UGC portfolios if labelled (Gibran 10/25, "How to finalize your AI-created UGC portfolio", mycreatorpathway.com/portfoliorevision, not read). Ralph's 2026-10-28 call: only videos she filmed on her page; an AI sample would be labelled as a sample and needs his yes.

## 3. Labels and honesty

- Label by creative concept (Product Demo, Problem / Solution, Testimonial, Voiceover, Talking Head, Unboxing, Lifestyle, Skit, Comparison, Routine, GRWM and so on). "Do not force different labels just to appear diverse. Accuracy comes first."
- NOT "Before & After" (our rule). No fake brands, numbers or testimonials: "Never invent revenue, sales, views, ROAS, clients, testimonials, credentials". "Delete a section before you pad it."
- Stats: money made first, then results, audience (only if notable), reliability. Every stat carries its source and time period in the label. Leave out a stat that makes her look small, or reframe it truthfully (course: "created content for 50 brands" only if true).
- No watermarks on portfolio videos. No rates on the page ("a listed price anchors you"). Cut any clip that says "link below".
- Intro video: "a UGC ad where I am the product". First line speaks to the brand's goal, then her name; 2 to 4 sentences of proof or fit; what the brand gets; one CTA ("Send me your brief and let's see what we can make."). Do not begin "Hi, I'm ..." or "I'm a UGC creator". Prefer "First draft within 7 days" over "I'm reliable". Banned words: passionate creator, aspiring creator, authentic storytelling, high-quality content, elevate your brand, bring your vision to life, scroll-stopping content, let's create magic, I'd love to work with you. 9:16, under 45 seconds in our roadmap (the course prompt says 45 to 60 seconds, 110 to 140 words; cut to about 75 to 85 words for 30 seconds). It is her own face and voice: no AI voice clone.
- Disclosure: paid posts carry the Paid partnership label or #ad.

## 4. Fixes from the 2026-11-15 portal review of the Netlify page (apply as one batch)

1. One call to action everywhere (Grace picked "Send me your brief" on Telegram 543; the page shows "Get 3 free UGC ideas" and "Send me your brief" as equal buttons).
2. Remove "UGC & TikTok Shop creator" from the subtitle row and "TikTok Shop" from the "Product-Focused Experience" line; say "product sales". The review: "TikTok Shop and GMV language should never appear on the page."
3. Fix the "Send me your brief" button links: both go to a mailto with a prefilled subject, which can fail on some setups.
4. Cut the "Get 3 free UGC ideas" button's script.google.com destination (or remove the button).
5. Delete the Netlify "Build your own site" block; cut the TikTok link from the footer and top nav.
6. Reconsider the "Problem solvers" category label; check the thumbnails of the toddler bathtub and perfume set clips; shorten "I've made TikTok Shop videos that sold products, plus paid brand collaborations".
What worked: a clean video grid with labels, "Videos that show your product at its best", the 7 business day promise.
Grace can paste the link again for a fresh read: 3 reviews a week, 3 of 3 unused. Submit the page to the coaches' review at mycreatorpathway.com/submitportfolio (feedback at /portfoliofeedback; a "not ready" note means it is in the next batch, do not resend); the course says pitching starts at once: "Do not wait on the review to send it to brands." Needs Ralph's OK before sending.
Account note: keep "UGC" out of the Shop account's name and keep her email in the Shop bio; UGC branding goes on a separate account (decision 11).

## 5. Gates in our format (add to `grace/portfolio/GATES.md`)

- [ ] P1: no TikTok Shop or GMV words on the live page
  CHECK: curl -s <page URL> | grep -ciE "tiktok shop|gmv"
  EXPECT: 0
- [ ] P2: one call to action
  CHECK: curl -s <page URL> | grep -oiE "get 3 free ugc ideas|send me your brief" | sort | uniq -c
  EXPECT: only "send me your brief" appears
- [ ] P3: no price on the page
  CHECK: curl -s <page URL> | grep -cE "\\$[0-9]"
  EXPECT: 0
- [ ] P4: no before/after label
  CHECK: curl -s <page URL> | grep -ciE "before (&|and) after"
  EXPECT: 0
- [ ] P5: every target category has an example (baby/toddler, pet, family and home, hair and personal care)
  CHECK: list the category of each clip in `grace/portfolio/picks.txt`
  EXPECT: each of the four appears at least once, or Ralph has said which one stays out
- [ ] P6: no watermark and every label true
  CHECK: frame at 1 s and last frame of each clip, look
  EXPECT: no TikTok watermark; label matches the video; "Content Sample" on any unpaid sample
- [ ] P7: every stat has a source and a period; no invented numbers
  CHECK: read each stat against `grace/winners/winners.json` and her Shop screen
  EXPECT: each stat traceable
- [ ] P8: intro first line speaks to the brand, not "Hi, I'm"
  CHECK: read the first spoken line
  EXPECT: starts with the brand's goal or problem
- [ ] P9: both mail buttons open a mail window
  CHECK: open the page in a private window on a phone, tap each button
  EXPECT: mail opens with the subject filled in; every link works; none points to the old template creator
- [ ] P10: the 5-second test written down with six answers and the final question
  CHECK: file `proof/five_second_test.md` exists
  EXPECT: six answers, one verdict

## 6. Flags

- The portal review read the Netlify copy; the live copy is now on Cloudflare (gracewiththeglow.pages.dev). Run P1 to P4 on the live copy before saying fixed.
- Whether portfolio and review links are visible to anyone but Grace's login is not tested.
