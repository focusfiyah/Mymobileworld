# GATES: week 5 twin videos R7-R9 (Ralph 2026-12-12: approved with the twin review fixes; quote before spending)

Source scripts + captions: Dayone-ai products/ai-on-autopilot/research/ig-growth-2026-11-22/remakes/2026-12-07.md

- [ ] G1: Build cost quoted and Ralph's OK recorded before any Flow credit or ElevenLabs call
  MANUAL: his tapped answer quoted in README.md
- [ ] G2: Kits for R7, R8, R9 pass the twin prompt lint (face lock, athletic, US accent, lowercase keywords, pace)
  CHECK: for k in R7 R8 R9; do python3 ../../../tools/twin/twin_check.py prompts kits/$k/kit.json || exit 1; done; echo KITS_ALL_OK
  EXPECT: KITS_ALL_OK
- [ ] G3: Each script ends follow first, then comment
  CHECK: python3 ../checks.py scripts scripts.json && echo SCRIPTS_ALL_OK
  EXPECT: SCRIPTS_ALL_OK
- [ ] G4: Captions: 6 files (IG says FLAG, TikTok says CHECK), each opens on the choice line
  CHECK: python3 post/caption_gate.py && echo CAPTIONS_ALL_OK
  EXPECT: CAPTIONS_ALL_OK
- [ ] G5: Each final cut passes twin_check cut (hook frame 0, accent, pauses, face match, earshot, ending)
  CHECK: for k in R7 R8 R9; do python3 ../../../tools/twin/twin_check.py cut twin/final/$k.mp4 --hook "$(cat twin/final/$k.hook)" --critique twin/qc/critique_$k.json --script twin/final/$k.txt --own || exit 1; done; echo CUTS_ALL_OK
  EXPECT: CUTS_ALL_OK
- [ ] G6: Frame sheet eye check: same Ralph (bald, rimless glasses, grey at chin), room matches line, no brand text, bright
  MANUAL: noted per video in README.md
- [ ] G7: Ralph approves the cuts on the review page
  MANUAL: his words quoted in README.md
- [ ] G8: Finals in Drive (sizes match) and posting handed to a separate non-laptop session (manual: link + session id)
