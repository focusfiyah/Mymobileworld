# Gates: magnesium first cut
- [x] G1: cut is 1080x1920, 10.13 s, no black or frozen stretch
  CHECK: python3 recut.py /tmp/claude-0/s/586072718345/scratchpad/TAKES /tmp/claude-0/s/586072718345/scratchpad/OUTG
  EXPECT: CUT_OK 10.13s 8 shots
  EVIDENCE: run 2026-12-30, printed CUT_OK 10.13s 8 shots
- [x] G2: the app shows the video as ready for review
  CHECK: python3 ../../tools/shotcam/store.py get magnesium-complex-for-women-24-4557-quick /tmp/mg.json && python3 -c "import json;print('STAGE_'+json.load(open('/tmp/mg.json'))['stage'])"
  EXPECT: STAGE_ready
  EVIDENCE: run 2026-12-30, printed STAGE_ready
- [x] G3: all 8 originals in Drive with matching sizes (manual)
  EVIDENCE: Drive upload sizes equal the 8 record sizes; store.py printed FILED 8
- [x] G4: every shot looked at, 6 frames a second (manual)
  EVIDENCE: no dropped capsule, no face or phone in the mirror; shot 6 small print flagged
