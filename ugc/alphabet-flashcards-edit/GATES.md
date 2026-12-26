# Gates: 26-Letter Alphabet Flashcards edit (Grace, 2026-12-26)

OWNS: ugc/alphabet-flashcards-edit/**

- [x] G1: all 3 originals downloaded at full size (7583270 / 42096204 / 15824441)
  CHECK: stat -c %s orig/IMG_0179.MOV orig/IMG_0180.MOV orig/IMG_0181.MOV | tr '\n' ' '
  EXPECT: 7583270 42096204 15824441
- [x] G2: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G3: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every frame viewed (strip at 10 fps) at 2x on hands/edges; no child in footage; same room; REMOVED.md checked; no text, no generated content (manual)
- [x] G5: review page published, video stacked full width; Ralph told, tap-OK on the exact cut (manual)
- [x] G6: after OK: Drive "CURRENT - Alphabet Flashcards V1.mp4" size equals local out/alpha_d1.mp4 (manual)
- [x] G7: done message to Ralph + Grace group only after G6; brain note + log, BRAIN_OK, merged to main (manual)
