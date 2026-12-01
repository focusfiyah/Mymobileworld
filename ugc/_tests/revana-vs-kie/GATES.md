# Gates: Revana vs Kie stills test (LGXNDS refs, 2026-12-01)

OWNS: ugc/_tests/revana-vs-kie/**

Scope: three Revana stills from the approved Kie v6 prompts, compared with the Kie originals, at most $0.20 spent.

- [x] G1: prompts come from the approved shots_v2.json
  CHECK: python3 -c "import json;print('GATE_OK' if json.load(open('revana_log.json'))['prompts_from']=='shots_v2.json' else 'bad')"
  EXPECT: GATE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=baaaf56bab537400c89744c8a19f60d6695227773fbb1cb03b39ee779f175040; exit=0; EXPECT=matched; output-sha256=b44fa4c748d30a711988cc25a513a4aed03edcc203b7b90f6b1c6fd51c6d6e2a; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/_tests/revana-vs-kie; path=3f73155c2b74/16 entries

- [x] G2: every run was quoted first and its cost came from the API
  CHECK: python3 -c "import json;l=json.load(open('revana_log.json'));print('GATE_OK' if len(l['runs'])==3 and all('quoted_usd' in e and 'cost_usd' in e for e in l['runs']) else 'bad')"
  EXPECT: GATE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=5cb5bb5d1c998fdb36a3cefa64160b16470663b57b8a121f4e21c1096bd9e707; exit=0; EXPECT=matched; output-sha256=b44fa4c748d30a711988cc25a513a4aed03edcc203b7b90f6b1c6fd51c6d6e2a; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/_tests/revana-vs-kie; path=3f73155c2b74/16 entries

- [x] G3: total spent at most $0.20
  CHECK: python3 -c "import json;l=json.load(open('revana_log.json'));print('GATE_OK' if sum(e['cost_usd'] for e in l['runs'])<=0.20 else 'bad')"
  EXPECT: GATE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=b27582ab32c19669dcfbdba6ddf581d3b383b80f95ded62890be46913e44a8f0; exit=0; EXPECT=matched; output-sha256=b44fa4c748d30a711988cc25a513a4aed03edcc203b7b90f6b1c6fd51c6d6e2a; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/_tests/revana-vs-kie; path=3f73155c2b74/16 entries

- [x] G4: side-by-side sheet and all three stills exist
  CHECK: python3 -c "import os;print('GATE_OK' if os.path.getsize('compare_stills.png')>50000 and all(os.path.getsize(f'rv_{s}.jpg')>50000 for s in ('S3','S5','S6')) else 'bad')"
  EXPECT: GATE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=76e214046b37cb9ab6191e2db665c9d555def780e415d9b033228156ec5a83a6; exit=0; EXPECT=matched; output-sha256=b44fa4c748d30a711988cc25a513a4aed03edcc203b7b90f6b1c6fd51c6d6e2a; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/_tests/revana-vs-kie; path=3f73155c2b74/16 entries

- [x] G5: label checked at 2x against the real label, recorded in RESULTS.md
  EVIDENCE: done 2026-12-01, RESULTS.md (S3 label crop vs refs/crop_tub_hi.png)
