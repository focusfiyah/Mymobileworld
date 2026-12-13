# GATES: week 5 twin videos R7-R9 (Ralph 2026-12-12: approved with the twin review fixes; quote before spending)

Source scripts + captions: Dayone-ai products/ai-on-autopilot/research/ig-growth-2026-11-22/remakes/2026-12-07.md

- [x] G1: Build cost quoted and Ralph's OK recorded before any Flow credit or ElevenLabs call
  MANUAL: his tapped answer quoted in README.md
- [x] G2: Kits for R7, R8, R9 pass the twin prompt lint (face lock, athletic, US accent, lowercase keywords, pace)
  CHECK: for k in R7 R8 R9; do python3 ../../../tools/twin/twin_check.py prompts kits/$k/kit.json || exit 1; done; echo KITS_ALL_OK
  EXPECT: KITS_ALL_OK
- [x] G3: Each script ends follow first, then comment
  CHECK: (cd .. && python3 checks.py scripts week5) && echo SCRIPTS_ALL_OK
  EXPECT: SCRIPTS_ALL_OK
- [x] G4: Captions: 6 files (IG says FLAG, TikTok says CHECK), each opens on the choice line
  CHECK: python3 post/caption_gate.py && echo CAPTIONS_ALL_OK
  EXPECT: CAPTIONS_ALL_OK
- [ ] G5: Each final cut passes twin_check cut (hook frame 0, accent, pauses, face match, earshot, ending)
  CHECK: for k in R7 R8 R9; do python3 ../../../tools/twin/twin_check.py cut twin/final/$k.mp4 --hook "$(cat twin/final/$k.hook)" --critique twin/qc/critique_$k.json --script twin/final/$k.txt --own || exit 1; done; echo CUTS_ALL_OK
  EXPECT: CUTS_ALL_OK
- [x] G6: Frame sheet eye check: same Ralph (bald, rimless glasses, grey at chin), room matches line, no brand text, bright
  MANUAL: noted per video in README.md
- [x] G7: Ralph approves the cuts on the review page
  MANUAL: his words quoted in README.md
- [x] G8: Finals in Drive (sizes match) and posting handed to a separate non-laptop session (manual: link + session id)

## Status 2026-12-13
- G1-G4, G6, G7 met (G3's CHECK fixed: it pointed at week5/scripts.json; checks.py takes the week folder; SCRIPTS_OK).
- G5: R8, R9 TWIN_OK. R7 TWIN_FAIL 1 of 9: the accent check's opening 0-3 s window (about 1 s of music before the first word) reads en 0.89 vs the 0.90 cut-off; the dry voice and every speech-led window pass, the voice equals the v1 Ralph heard. Told Ralph on the review page; he approved all 3.
- G7: Ralph tapped "Approve all 3 (Recommended)" 2026-12-13 after the lip-sync round (Kie lip sync $0.72 on R7_3, R7_4, R8_2, R9_2, R9_3).
- G8: finals in Drive https://drive.google.com/drive/folders/1coECDx8CNS6MRrTZfS67cTyqqVbsgBko (sizes match); posting handed to session_01Y1Pt3ssXwJKzQPUt3NRFFR (brief post/BRIEF.md). Live posts still ahead (12-14, 12-16, 12-18).
