# Gates: collagen first cut
- [x] G1: cut is 1080x1920, 7.00 s, no black or frozen stretch
  CHECK: python3 recut.py /tmp/claude-0/s/600890407821/scratchpad/TAKES /tmp/claude-0/s/600890407821/scratchpad/OUTG
  EXPECT: CUT_OK 7.00s 6 shots
  EVIDENCE: automatic-evidence=v1; definition-sha256=279f8465b6e7bdea32b27093808a4b17476e4f35d817ea09bd48ef10bb2b0354; exit=0; EXPECT=matched; output-sha256=8cddf5d0c5eae891334c4e6c5ec4364a4d13dc7b591561007d05c48c7283137b; output-bytes=21; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/micro-ingredients-collagen; path=3bd16dbbdd67/16 entries
- [x] G2: the app shows the video as ready for review
  CHECK: python3 ../../tools/shotcam/store.py get micro-ingredients-multi-collag-3677-quick /tmp/mi.json && python3 -c "import json;print('STAGE_'+json.load(open('/tmp/mi.json'))['stage'])"
  EXPECT: STAGE_ready
  EVIDENCE: automatic-evidence=v1; definition-sha256=02f39604e1bd9ee417d97924d86aded12724c1ca9cf6de241ecaf407646c7850; exit=0; EXPECT=matched; output-sha256=78f3e2c9bd9ee8bcb483f58ff097c77f5c530063fc98d2e02cfd6d2de74bba07; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/micro-ingredients-collagen; path=3bd16dbbdd67/16 entries
- [x] G3: all 6 originals in Drive with matching sizes (manual)
  EVIDENCE: Drive upload sizes equal the 6 record sizes; store.py filed run
- [x] G4: every shot looked at, 6 frames a second (manual)
  EVIDENCE: no dropped capsule, no face or phone in the mirror; bottle leaves the top of frame briefly in the toss, flagged on the page
