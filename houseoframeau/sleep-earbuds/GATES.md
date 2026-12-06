# GATES: MSHUKCOE Sleep Earbuds, plan stage (stops at Ralph's OK)

- [ ] G1: research file names at least 3 real winning videos with views
  CHECK: python3 -c "import re;s=open('research/winners.md').read();n=len(re.findall(r'tiktok.com/@',s));print('WIN_OK' if n>=3 else 'WIN_FAIL',n)"
  EXPECT: WIN_OK
- [ ] G2: product_truth.json exists with photos, facts, forbid
  CHECK: python3 -c "import json;d=json.load(open('product_truth.json'));print('TRUTH_OK' if all(k in d for k in ('photos','facts','forbid')) else 'TRUTH_FAIL')"
  EXPECT: TRUTH_OK
- [ ] G3: every Flow/TAAFT prompt passes grace/prompt_check.py lint
  CHECK: python3 ../../grace/prompt_check.py lint kit/flow_shots.json && echo LINT_OK
  EXPECT: LINT_OK
- [ ] G4: scripts pass humanizer pass + no banned words ("reviewer", "order it now", price numbers, dashes)
  CHECK: python3 -c "import json,re;L=' '.join(k['line'] for k in json.load(open('kit/kit.json')));bad=[w for w in ['reviewer','order it now','$','--',' — ','label says'] if w in L.lower()];print('WORDS_OK' if not bad else bad)"
  EXPECT: WORDS_OK
- [x] G5 (manual, link sent 2026-12-06: https://claude.ai/artifact/QzsfwKfz5TV1GtcNnDTyLK): plan page published and link sent to Ralph; questions wait until he has read it
