# GATES: MSHUKCOE Sleep Earbuds, plan stage (stops at Ralph's OK)

- [x] G1: research file names at least 3 real winning videos with views
  CHECK: python3 -c "import re;s=open('research/winners.md').read();n=len(re.findall(r'tiktok.com/@',s));print('WIN_OK' if n>=3 else 'WIN_FAIL',n)"
  EXPECT: WIN_OK
- [x] G2: product_truth.json exists with photos, facts, forbid
  CHECK: python3 -c "import json;d=json.load(open('product_truth.json'));print('TRUTH_OK' if all(k in d for k in ('photos','facts','forbid')) else 'TRUTH_FAIL')"
  EXPECT: TRUTH_OK
- [x] G3: every Flow/TAAFT prompt passes grace/prompt_check.py lint
  CHECK: python3 ../../grace/prompt_check.py lint kit/flow_shots.json && echo LINT_OK
  EXPECT: LINT_OK
- [x] G4: scripts pass humanizer pass + no banned words ("reviewer", "order it now", price numbers, dashes)
  CHECK: python3 -c "import json,re;L=' '.join(k['line'] for k in json.load(open('kit/kit.json')));bad=[w for w in ['reviewer','order it now','$','--',' — ','label says'] if w in L.lower()];print('WORDS_OK' if not bad else bad)"
  EXPECT: WORDS_OK
- [x] G5: (manual, link sent 2026-12-06: https://claude.ai/artifact/QzsfwKfz5TV1GtcNnDTyLK) plan page published and link sent to Ralph; questions wait until he has read it

## Delivery stage (2026-12-06)
- [x] G6: both final cuts pass every machine-checkable twin rule
  CHECK: for V in A B; do H=$([ $V = A ] && echo 252,1030,575,206 || echo 147,1030,785,206); python3 ../../tools/twin/twin_check.py cut cuts/$V.mp4 --hook $H --white --critique work/critique_$V.json 2>/dev/null | tail -n1; done | grep -c TWIN_OK
  EXPECT: 2
- [x] G7: every word of both scripts heard in the cuts (transcripts in qc/final_words.txt)
  CHECK: grep -c "MATCH" qc/final_words.txt
  EXPECT: 2
- [x] G8: (manual, Ralph 2026-12-06 "Approved add to drive and not HofR inbox") both cuts in Drive HofR/Sleep Earbuds as CURRENT - Sleep Earbuds A V1 / B V1, sizes match (111718463, 133024269); not sent to the HofR inbox
- [x] G9: job media packed to Drive
  CHECK: cd ../.. && python3 tools/media/media.py check 2>&1 | tail -n1
  EXPECT: MEDIA_OK
