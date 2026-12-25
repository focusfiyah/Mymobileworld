# Gates: Cuban Link Necklace edit (Grace, 2026-12-16)

OWNS: ugc/cuban-link-necklace-edit/**

- [x] G1: Grace's original is downloaded at full size
  CHECK: stat -c %s orig/cuban.mov
  EXPECT: 75909554
- [x] G2: Brief known (7-20 s, silent for her music, every feature shown, edit from original)
- [x] G3: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G3b: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every shot viewed on frame sheet qc/d1_sheet.jpg; REMOVED.md checked
- [x] G5: review page published; Ralph told; Grace group told without done
- [x] G6: Ralph "Approved"; Drive 1_Mwbjlwfh2YxBjmYyWDwJomiB4uGj9P9 size 29786137 = local out/cub_d1.mp4
- [x] G7: done message to Ralph and Grace group after G6
