# Gates: MJ dolls "each doll in its era" (HofR), plan + test stage

Contract: Ralph 2026-12-03: era video, stop-motion (B) tested first on one doll, hook H055 on screen from frame 0,
three sound versions (era songs review-only, Big Michael all the way, silent), listing link coming from Ralph.

- [ ] G1 Script gate passes for the plan stage (all proofs, no banned phrase)
  CHECK: cd /home/user/Mymobileworld && python3 grace/gate.py ugc/mj-dolls-era 2>&1 | head -3
  EXPECT: GATE OK
- [ ] G2 Six blank-face doll refs exist (red, 1984, Bad, Dangerous, 2000s black, white)
  CHECK: ls /home/user/Mymobileworld/ugc/mj-dolls-era/refs/blank_*.jpg | wc -l | grep -x 6 && echo REFS_OK
  EXPECT: REFS_OK
- [ ] G3 product_truth.json exists with photos, facts and forbid
  CHECK: cd /home/user/Mymobileworld/ugc/mj-dolls-era && python3 -c "import json;d=json.load(open('product_truth.json'));assert d['photos'] and d['facts'] and d['forbid'];print('TRUTH_OK')"
  EXPECT: TRUTH_OK
- [ ] G4 BOOK.md exists with one TOTAL line and a Sent to Ralph line
  CHECK: cd /home/user/Mymobileworld/ugc/mj-dolls-era && python3 -c "t=open('BOOK.md').read();assert t.count('TOTAL: $')==1 and 'Sent to Ralph:' in t;print('BOOK_OK')"
  EXPECT: BOOK_OK
- [ ] G5 Every clip prompt marked checked by grace/prompt_check.py
  MANUAL: prompt_check mark output saved in proof/
