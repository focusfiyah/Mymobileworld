# Gates: Pinky Promise Ring edit (Grace, 2026-12-16)

OWNS: ugc/pinky-promise-ring-edit/**

- [x] G1: Grace's original is downloaded at full size
  CHECK: stat -c %s orig/ring_orig.mov
  EXPECT: 94493855
- [x] G2: Brief known (group msg 559: music added by Grace, 7-20 s, show every feature)
- [x] G3: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G3b: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every shot viewed on frame sheet (qc/d1_sheet.jpg), engraving legible (qc/engr.jpg), same room and hands; REMOVED.md checked; earshot skipped (silent by brief)
- [x] G5: review page https://claude.ai/artifact/8UjTNY2FacBFYhcha7u8rE; Ralph pushed; Grace group told without done
- [x] G6: Ralph tapped "Approve, upload"; Drive 1ecaelr8O4txEtxU7Z_hO3e5OFXWwxAXu size 11972878 = local out/ring_d1.mp4
- [x] G7: done message sent to Ralph and Grace group 2026-12-16
