# Gates: KOKODI flash cards edit (Grace, 2026-12-16)

OWNS: ugc/kokodi-flash-cards-edit/**

- [x] G1: Grace's original is downloaded at full size
  CHECK: stat -c %s orig/kokodi.mov
  EXPECT: 212615458
- [x] G2: Brief known (silent for her music, 7-20 s, show every feature)
- [x] G3: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G3b: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every shot viewed on frame sheet qc/d1_sheet.jpg; same room and hands; REMOVED.md checked; earshot skipped (silent by brief)
- [x] G5: review page https://claude.ai/artifact/7F2DoeMBvNBZoGDdGosTB2; Ralph told; Grace group told without done
- [x] G6: Ralph tapped "Approve, upload"; Drive 1DoIL4obWJynZIxe8h-n5XGVP3ZAXGOed size 27877108 = local out/kok_d1.mp4
- [x] G7: done message sent to Ralph and Grace group 2026-12-16
