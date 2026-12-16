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
- [ ] G5: review page published; Ralph told; Grace group told without done
- [ ] G6: Ralph OK; Drive CURRENT size equals local out/kok_d1.mp4
- [ ] G7: done message to Ralph and Grace group only after G6
