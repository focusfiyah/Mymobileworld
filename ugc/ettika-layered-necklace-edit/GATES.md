# Gates: Ettika All the Chains Layered Necklace edit (Grace, 2026-12-26)

OWNS: ugc/ettika-layered-necklace-edit/**

- [x] G1: Grace's 3 originals downloaded at full size (79,219,244 / 34,901,624 / 8,913,059 B)
  CHECK: stat -c %s orig/39e9a1b2964040bb8ef40bf90782b39a.mov orig/IMG_0136.MOV orig/IMG_0137.MOV | tr '\n' ' '
  EXPECT: 79219244 34901624 8913059
- [x] G2: Brief known (7-20 s, silent for her music, every feature shown, no text, edit from originals, $0)
- [x] G3: d1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G3b: every planned cut present, no stray frame, bright
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G4: every shot viewed on frame sheets qc/d1_sheet*.jpg; same person/outfit/room; REMOVED.md checked
- [x] G5: review page published; Ralph told (push)
- [ ] G6: Ralph OKs this exact cut; Drive "CURRENT - Ettika Layered Necklace V1.mp4" size = local out/ett_d1.mp4
- [ ] G7: Telegram to Grace group (checkmark + link) and one line to Ralph, only after G6
