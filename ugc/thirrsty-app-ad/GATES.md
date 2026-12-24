# Gates: Thirrsty app ad, plan stage (no spend)

OWNS: ugc/thirrsty-app-ad/**

Scope: Ralph sees one plan page for a 31 s lifestyle ad for the Thirrsty app with a visual hook, script, shots, real versus AI, one total cost and the inputs needed. Nothing is generated or paid at this stage.

- [x] G1: The plan page has every section Ralph needs
  CHECK: node -e "const t=require('fs').readFileSync('plan.html','utf8');const need=['Voiceover script','Shot list','Real app screens','TOTAL:','What I need from you','Quality checks','Rules I am following','The visual hook'];const miss=need.filter(n=>!t.includes(n));console.log(miss.length?'MISSING '+miss.join(','):'PLAN_SECTIONS_OK')"
  EXPECT: PLAN_SECTIONS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=e4ea049a09ec77af1d94265915c34b8c59fe493903cecc68ce408f1c7ca771c4; exit=0; EXPECT=matched; output-sha256=a15f67214e09cc1ad4ad678fe7deb535cb39eda2fd0ce6748a07b6c44464587e; output-bytes=17; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/thirrsty-app-ad; path=a3c3bd4731a4/16 entries

- [x] G2: Every shot row says how it is made and what is said
  CHECK: node -e "const t=require('fs').readFileSync('plan.html','utf8');const rows=(t.match(/class=\"card shot\"/g)||[]).length;const how=(t.match(/data-how=\"(AI|REAL|MIX)\"/g)||[]).length;const say=(t.match(/class=\"say\"/g)||[]).length;console.log(rows>=9&&rows===how&&rows===say?'SHOTS_OK '+rows:'SHOTS_BAD '+rows+' '+how+' '+say)"
  EXPECT: SHOTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=0c622e4de6f51567af6b605c5d7ccccbc4f12037e7b11aad13fb90cab92c0cd1; exit=0; EXPECT=matched; output-sha256=38e58e5c0d24192ecebfd2ad9a6a7daa8d14a4241805e414a314daad628adeba; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/thirrsty-app-ad; path=a3c3bd4731a4/16 entries

- [x] G3: No money spent on this job (month total still the start figure)
  CHECK: python3 grace/spend.py
  EXPECT: TOTAL $0.92 of cap
  CWD: ../..
  EVIDENCE: automatic-evidence=v1; definition-sha256=20f800b600d8785d5e832f44b94f07a5a0c5d88de8856aa136c98da829fd4512; exit=0; EXPECT=matched; output-sha256=fdfffe8b0e733861e05401040c47f147fa6178fcc0242c49feb6a98293d52b12; output-bytes=176; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=a3c3bd4731a4/16 entries

- [x] G4: Script claims point to thirrsty.com copy and the app features
  CHECK: node -e "const t=require('fs').readFileSync('plan.html','utf8');console.log(/partner venues/.test(t)&&/Go Live/.test(t)&&/thirrsty\.com/.test(t)?'CLAIMS_SOURCED':'CLAIMS_UNSOURCED')"
  EXPECT: CLAIMS_SOURCED
  EVIDENCE: automatic-evidence=v1; definition-sha256=4132967623066b38ccd9699143f9ba4cc90e997b9bd57b2d7cb183fe6c3d1487; exit=0; EXPECT=matched; output-sha256=b66e6e560ae8295d12e6e793265d5e284dbf98e9a5b1e8687df8d4b34fb7455e; output-bytes=15; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/thirrsty-app-ad; path=a3c3bd4731a4/16 entries

- [x] G5: Plan is published as a private page and the link is sent to Ralph
  EVIDENCE: plan page https://claude.ai/artifact/JxCB9Lk4Ha1pwCymRJHr2E created 2026-12-24, link sent to Ralph in chat
