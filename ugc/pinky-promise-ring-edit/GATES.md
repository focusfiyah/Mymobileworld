# Gates: Pinky Promise Ring edit (Grace, 2026-12-16)

OWNS: ugc/pinky-promise-ring-edit/**

- [x] G1: Grace's original is downloaded at full size
  CHECK: stat -c %s orig/ring_orig.mov
  EXPECT: 94493855
- [x] G2: Brief known (group msg 559: music added by Grace, 7-20 s, show every feature)
- [ ] G3: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [ ] G3b: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every shot viewed on frame sheet (qc/d1_sheet.jpg), engraving legible (qc/engr.jpg), same room and hands; REMOVED.md checked; earshot skipped (silent by brief)
- [x] G5: review page https://claude.ai/artifact/8UjTNY2FacBFYhcha7u8rE; Ralph pushed; Grace group told without done
- [ ] G6: after Ralph OK: "CURRENT - Pinky Promise Ring V1.mp4" in Drive folder 16ercugrNKpIGg2Km5S8KV9s4Qqwwq4b7, size = local
- [ ] G7: "done" + checkmark Telegram only after G6
