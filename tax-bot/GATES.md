# Gates: Tax bot first plan (2026-12-10)

Job: Ralph asked for a FIRST PLAN for a tax bot (research irs.gov; retiree client first; individuals and businesses later). Plan only, no build, no client data, $0.

- [ ] G1: PLAN.md has every required section (compliance, data safety, phases, retiree return, businesses, costs, decisions)
  CHECK: node -e "const s=require('fs').readFileSync('PLAN.md','utf8');const need=['## 1. ','## 2. Before we touch','## 3. Keeping client data safe','## 4. How the bot works','## 5. The retiree return','## 6. Businesses','## 7. Cost','## 8. Decisions'];const miss=need.filter(n=>!s.includes(n));console.log(miss.length?'MISSING '+miss.join('|'):'SECTIONS_OK')"
  EXPECT: SECTIONS_OK
- [ ] G2: Facts are sourced: at least 12 distinct irs.gov links in PLAN.md
  CHECK: node -e "const s=require('fs').readFileSync('PLAN.md','utf8');const u=new Set((s.match(/https?:\/\/(www\.)?irs\.gov[^\s)>\]]*/g)||[]));console.log(u.size>=12?'SOURCES_OK '+u.size:'TOO_FEW '+u.size)"
  EXPECT: SOURCES_OK
- [ ] G3: No client personal data in the repo folder (no SSN-shaped numbers)
  CHECK: node -e "const fs=require('fs');let bad=0;for(const f of fs.readdirSync('.')){if(fs.statSync(f).isFile()){const t=fs.readFileSync(f,'utf8');if(/\b\d{3}-\d{2}-\d{4}\b/.test(t.replace(/XXX-XX-XXXX/g,'')))bad++;}}console.log(bad?'FOUND '+bad:'NO_PII')"
  EXPECT: NO_PII
- [ ] G4: Plan published as a private review page and the link is in the brain note (manual: artifact URL)
- [ ] G5: Brain: job note + session log written, Active work line removed, check.py prints BRAIN_OK
  CHECK: cd /home/user/Mymobileworld && python3 tools/brain/check.py --terms "tax bot,PTIN,EFIN,retiree"
  EXPECT: BRAIN_OK
