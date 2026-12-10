# Gates: Tax bot first plan (2026-12-10)

Job: Ralph asked for a FIRST PLAN for a tax bot (research irs.gov; retiree client first; individuals and businesses later). Plan only, no build, no client data, $0.

- [x] G1: PLAN.md has every required section (compliance, data safety, phases, retiree return, businesses, costs, decisions)
  CHECK: node -e "const s=require('fs').readFileSync('PLAN.md','utf8');const need=['## 1. ','## 2. Before we touch','## 3. Keeping client data safe','## 4. How the bot works','## 5. The retiree return','## 6. Businesses','## 7. Cost','## 8. Decisions'];const miss=need.filter(n=>!s.includes(n));console.log(miss.length?'MISSING '+miss.join('|'):'SECTIONS_OK')"
  EXPECT: SECTIONS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=ac567b7d688354f0b5e4db1b6c997ca3928a37e4424c438d4bfef15268959f0d; exit=0; EXPECT=matched; output-sha256=3dd3328f2ce4d3b30ae22019d0ac0b7cf21a2e9df9666929169752b95a4fd052; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=46dbd389e6d5/16 entries
- [x] G2: Facts are sourced: at least 12 distinct irs.gov links in PLAN.md
  CHECK: node -e "const s=require('fs').readFileSync('PLAN.md','utf8');const u=new Set((s.match(/https?:\/\/(www\.)?irs\.gov[^\s)>\]]*/g)||[]));console.log(u.size>=12?'SOURCES_OK '+u.size:'TOO_FEW '+u.size)"
  EXPECT: SOURCES_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=368758fd79f46a7691a93c99065502bef2e75b64f7881048aa0bc32375666e0e; exit=0; EXPECT=matched; output-sha256=8022aa10995815e6f45799391bf073aeb9e8d1ac8a7c1381bac96b75e3e263d7; output-bytes=14; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=46dbd389e6d5/16 entries
- [x] G3: No client personal data in the repo folder (no SSN-shaped numbers)
  CHECK: node -e "const fs=require('fs');let bad=0;for(const f of fs.readdirSync('.')){if(fs.statSync(f).isFile()){const t=fs.readFileSync(f,'utf8');if(/\b\d{3}-\d{2}-\d{4}\b/.test(t.replace(/XXX-XX-XXXX/g,'')))bad++;}}console.log(bad?'FOUND '+bad:'NO_PII')"
  EXPECT: NO_PII
  EVIDENCE: automatic-evidence=v1; definition-sha256=a0e9ede8cd5b0bfe44536bdc7b1557b9e1b2ca5a012f1ce5ee16e10ef57a105a; exit=0; EXPECT=matched; output-sha256=3d8803c9452ec0ccd03b7ae429db3edd5768725e4fdb6b3a93a1b8ec945e2d04; output-bytes=7; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=46dbd389e6d5/16 entries
- [x] G4: Plan published as a private review page and the link is in the brain note (manual: artifact URL)
  EVIDENCE: 2026-12-10 published https://claude.ai/artifact/KB87uyQjsaVdUzcStM4J4g (slug 932e5229, read=owner); same URL in vault Brain/Jobs/Tax bot.md Status; rendered at 1200 and 390 px, 8 sections, 3 tables, no sideways scroll
- [x] G5: Brain: job note + session log written, Active work line removed, check.py prints BRAIN_OK
  CHECK: cd /home/user/Mymobileworld && python3 tools/brain/check.py --terms "tax bot,PTIN,EFIN,retiree"
  EXPECT: BRAIN_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=fab481961e392be705edb5e7cd2be4446ccde93c0ce29b1a32e42d2e130c0c38; exit=0; EXPECT=matched; output-sha256=41843b1e45a7440d56cd9b80858fadcfc5cda906a45f0c26037dc8e2ce931d5b; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld/tax-bot; path=46dbd389e6d5/16 entries
