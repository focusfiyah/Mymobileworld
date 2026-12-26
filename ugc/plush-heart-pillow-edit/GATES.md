# Gates: Plush Heart Shaped Pillow edit (Grace, 2026-12-26)

OWNS: ugc/plush-heart-pillow-edit/**

- [x] G1: all 3 originals downloaded at full size
  CHECK: stat -c %s orig/IMG_0128.MOV orig/IMG_0129.MOV orig/IMG_0130.MOV | tr '\n' ' '
  EXPECT: 46190048 34047652 21226667
- [x] G2: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G3: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every shot viewed on frame sheet (start/mid/end, no whip blur, no black), features shown listed, REMOVED.md checked, no text drawn (manual)
- [x] G5: review page published, Ralph told (push), Grace group NOT told done
- [x] G6: Ralph OK'd that exact cut; Drive "CURRENT - Plush Heart Pillow V1.mp4" size = local out/ph_d1.mp4 (manual)
- [x] G7: done message (check mark) sent to Grace group -5234107715 and Ralph 7628331161 only after G6
