# Gates: AG1 first cut
- [x] G1: cut is 1080x1920, 10.13 s, silent, no black or frozen stretch
  CHECK: python3 recut.py /tmp/claude-0/s/275427996489/scratchpad/takes /tmp/claude-0/s/275427996489/scratchpad/out2
  EXPECT: CUT_OK 10.13s 8 shots
  EVIDENCE: automatic-evidence=v1; definition-sha256=65342bec592f2244586e6aba217443b222308cb09dc8cc172f4a3748b4e377ab; exit=0; EXPECT=matched; output-sha256=006f8b1c8ef06dd31897e5ca19b3ffdd66d3b5019b88d80c904bf6d2b65d5852; output-bytes=22; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/ag1-essentials-gummies; path=1b384afd03e1/16 entries
- [x] G2: the app shows the video as ready for review
  CHECK: python3 ../../tools/shotcam/store.py get ag1-essentials-gummies-daily-m-8828-quick /tmp/ag1g.json && python3 -c "import json;print('STAGE_'+json.load(open('/tmp/ag1g.json'))['stage'])"
  EXPECT: STAGE_ready
  EVIDENCE: automatic-evidence=v1; definition-sha256=d987a9cf6be61443b7d08baf226f37e2db4caa0479516d920b9433e95d41fcbf; exit=0; EXPECT=matched; output-sha256=78f3e2c9bd9ee8bcb483f58ff097c77f5c530063fc98d2e02cfd6d2de74bba07; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/ag1-essentials-gummies; path=1b384afd03e1/16 entries
- [x] G3: all 8 originals in Drive with matching sizes (manual)
  EVIDENCE: Drive upload sizes equal the 8 record sizes; store.py printed FILED 8
- [x] G4: every shot looked at, 6 frames a second and at full size (manual)
  EVIDENCE: sharp, bright, nothing in frame but the California warning in shot 8, flagged
