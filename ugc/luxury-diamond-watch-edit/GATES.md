# Gates: Luxury Diamond-Set Royal Style Unisex Quartz Watch edit (Grace, 2026-12-24)

OWNS: ugc/luxury-diamond-watch-edit/**

- [x] G1: Grace's 4 originals downloaded at full size (Drive sizes 14103197, 16720722, 15684478, 18344509)
  CHECK: stat -c %s orig/IMG_0036.MOV orig/IMG_0038.MOV orig/IMG_0040.MOV orig/IMG_0041.MOV | tr '\n' ' '
  EXPECT: 14103197 16720722 15684478 18344509
- [x] G2: Ralph approved d1 as is ("Approved"); Originals folder re-listed 2026-12-24 22:20 UTC: still the same 4 files
- [x] G3: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G3b: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every shot viewed on frame sheet qc/d1_sheet.jpg (blurry refocus frames avoided; HLG tone-mapped); REMOVED.md checked
- [x] G5: review page published; Ralph told; Grace group told without done
- [x] G6: Ralph "Approved"; Drive 1ti6fMeczgcr-c9ZxMyThLt5Dwi7EJZ0B size 15638545 = local out/lux_d1.mp4
- [x] G7: done message (✅) to Ralph and Grace group after G6
