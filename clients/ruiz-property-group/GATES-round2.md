# GATES: Ruiz round 2, "$10,000 look" rebuild from Ralph's markdown briefs ($0, NO deploy, NO paid generation)
Scope: Ralph 2026-12-06. Stage A (now): prep. Stage B (after the markdowns arrive): conversion + conflict report to Ralph BEFORE any build. Stage C: build locally, private review artifact. Gates for C are added once the briefs are read (they must follow his look).
Run from this folder. Browser checks need NODE_PATH=$(npm root -g).

- [ ] A1: Brain notes read and session renamed (manual: Ruiz note, Active work, Short memory read; title "Ruiz Property Group website (round 2)")
  EVIDENCE: pending
- [ ] A2: Backup Netlify account is the active one before any later deploy (read-only check)
  CHECK: curl -sS https://api.netlify.com/api/v1/user | python3 -c "import sys,json;d=json.load(sys.stdin);print('NETLIFY_USER',d.get('email'))"
  EXPECT: NETLIFY_USER realgoodhustles
  EVIDENCE: pending
- [ ] A3: Round-1 site still passes its own gates (baseline before changes)
  CHECK: python3 tools_check.py
  EXPECT: PAGES_OK
  EVIDENCE: pending
- [ ] B1: Every markdown brief converted with markitdown and read from the .md (manual: list of files + .md paths in BRIEFS.md)
  EVIDENCE: pending
- [ ] B2: BRIEFS.md lists, per brief: usable / unclear / missing / conflicts with brand, Luigi's copy, free-only tools, Netlify credits (manual)
  EVIDENCE: pending
- [ ] B3: Report sent to Ralph and building NOT started until he answers (manual)
  EVIDENCE: pending
- [ ] C1: Phone (516) 233-0110 on every page after the rebuild
  CHECK: grep -c "233-0110" site/index.html site/we-buy-houses.html site/property-management.html
  EXPECT: index.html:[1-9].*we-buy-houses.html:[1-9].*property-management.html:[1-9]
  EVIDENCE: pending
- [ ] C2: No deploy and no paid call made without his tap (manual: deploy count unchanged at about 8 / 120 of 300 credits)
  EVIDENCE: pending
