# GATES: Ruiz round 2, "$10,000 look" rebuild from Ralph's markdown briefs ($0, NO deploy, NO paid generation)
Scope: Ralph 2026-12-06. Stage A (now): prep. Stage B (after the markdowns arrive): conversion + conflict report to Ralph BEFORE any build. Stage C: build locally, private review artifact. Gates for C are added once the briefs are read (they must follow his look).
Run from this folder. Browser checks need NODE_PATH=$(npm root -g).

- [x] A1: Brain notes read and session renamed (manual: Ruiz note, Active work, Short memory read; title "Ruiz Property Group website (round 2)")
  EVIDENCE: done 2026-12-06: see BRIEFS.md / chat; no deploy or paid call yet
- [x] A2: Backup Netlify account is the active one before any later deploy (read-only check)
  CHECK: curl -sS https://api.netlify.com/api/v1/user | python3 -c "import sys,json;d=json.load(sys.stdin);print('NETLIFY_USER',d.get('email'))"
  EXPECT: NETLIFY_USER realgoodhustles
  EVIDENCE: automatic-evidence=v1; definition-sha256=24a16c2b5e25a59cfb3b9c1e1587755303ebe1b6debf15ce6211ca3b0b8496a2; exit=0; EXPECT=matched; output-sha256=0e54bc042a33ece4577113140d93ce4ee27467f0ae2f9e99d6fcc25dca4e259c; output-bytes=39; shell=/bin/sh; cwd=/home/user/Mymobileworld/clients/ruiz-property-group; path=59d66e2f787f/16 entries
- [x] B1: Every markdown brief converted with markitdown and read from the .md (manual: list of files + .md paths in BRIEFS.md)
  EVIDENCE: done 2026-12-06: see BRIEFS.md / chat; no deploy or paid call yet
- [x] B2: BRIEFS.md lists, per brief: usable / unclear / missing / conflicts with brand, Luigi's copy, free-only tools, Netlify credits (manual)
  EVIDENCE: done 2026-12-06: see BRIEFS.md / chat; no deploy or paid call yet
- [x] B3: Report sent to Ralph and building NOT started until he answers (manual)
  EVIDENCE: done 2026-12-06: see BRIEFS.md / chat; no deploy or paid call yet
- [x] C1: Phone (516) 233-0110 on every page after the rebuild
  CHECK: sh gates_round2.sh c1
  EXPECT: PHONE_ALL_PAGES_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=70b862b4d6a8bf660dfad8dd47b872b96f82f02160ab2f1419e1710312546020; exit=0; EXPECT=matched; output-sha256=4a9f92d93e773e6e16f0646e76ac41118ce5226c4bfc7d60cd722f3429087af6; output-bytes=19; shell=/bin/sh; cwd=/home/user/Mymobileworld/clients/ruiz-property-group; path=59d66e2f787f/16 entries
- [ ] C2: No deploy and no paid call made without his tap (manual: deploy count unchanged at about 8 / 120 of 300 credits)
  EVIDENCE: pending until deploy

- [x] C3: Next static export builds and all 5 pages pass browser checks at 390 and 1440 (no sideways scroll, one h1, alt text, no console errors, tabs, drawer, calculator, accordion, form work)
  CHECK: NODE_PATH=$(npm root -g) SHOTS=/tmp node web_check.js
  EXPECT: WEB_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=023e11b0bcc775f9190734464577a5a870aadc3f0a9ce82a773c57b049eb64f1; exit=0; EXPECT=matched; output-sha256=f14670f3f86d3a00c4736c38af137cd2cc4f269971e56d0860413c12f71f0b11; output-bytes=7; shell=/bin/sh; cwd=/home/user/Mymobileworld/clients/ruiz-property-group; path=59d66e2f787f/16 entries
- [x] C4: No invented figures: no ratings, unit counts, percentages or fee tiers in page copy
  CHECK: sh gates_round2.sh c4
  EXPECT: NO_INVENTED_FIGURES_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=9b887b52e659032a4b8fbaf64d68a07589f6751a30c05e0ec68581d82685d6f4; exit=0; EXPECT=matched; output-sha256=e8572e952e3e5ad435327bd2186b8587b5fe3d81714d18fb0ca48b188fbba82e; output-bytes=23; shell=/bin/sh; cwd=/home/user/Mymobileworld/clients/ruiz-property-group; path=59d66e2f787f/16 entries
- [x] C5: No eyebrow labels, no portals page, no street addresses
  CHECK: sh gates_round2.sh c5
  EXPECT: NO_BANNED_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=54d421730b76e20fb063c95d6a92d0545daa61bf3306b0f3c262e0469a053935; exit=0; EXPECT=matched; output-sha256=8b2c4318b64cca4ed58d9dafd3956be6169ec751dfcee28cd85bf51b44ccb00f; output-bytes=13; shell=/bin/sh; cwd=/home/user/Mymobileworld/clients/ruiz-property-group; path=59d66e2f787f/16 entries

A3 (round-1 baseline) dropped: needs gitignored site/img photos not in this container; round 1 untouched.
