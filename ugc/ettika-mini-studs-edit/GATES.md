# Gates: Ettika Crystal Luxe Mini Studs edit (Grace, 2026-12-26)

OWNS: ugc/ettika-mini-studs-edit/**

- [x] G1: Grace's original downloaded at full size (Drive 92,288,999 B)
  CHECK: stat -c %s orig/studs.mov
  EXPECT: 92288999
- [x] G2: Footage inventoried on frame sheets (qc/sheet_*.jpg, d_*.jpg); only ONE original found; no emerald pair seen (green is her ring)
- [x] G3: Ralph said ask Grace; Grace (msg 1550): "Just use what I have uploaded." -> cut from the one clip
- [x] G4: cut d1 is 1080x1920, 7-20 s, silent, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
- [x] G5: every planned shot present, bright, from the original (HD)
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
- [x] G6: every frame viewed, 2x on hands, face, ears, jewelry edges; REMOVED.md checked; no text, no captions
- [ ] G7: review page published; Ralph OKs that exact cut
- [ ] G8: Drive "CURRENT - Ettika Mini Studs V1.mp4" size equals local out/ett_d1.mp4
- [ ] G9: Telegram to Grace group (-5234107715) and Ralph (7628331161) AFTER G8 only, with checkmark and link
