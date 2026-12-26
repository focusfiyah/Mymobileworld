# Gates: Eyebrow Razor Set edit (Grace, 2026-12-26)
OWNS: ugc/eyebrow-razor-set/**
Scope: one silent HD edit (7-20 s) of Grace's own originals showing every feature (all pieces, 3 colours, safety covers, blades); Ralph sees and OKs that exact cut on the review page before it goes to Drive; Drive name "CURRENT - Eyebrow Razor Set V1.mp4"; then one Telegram to Grace's group (-5234107715) and one line to Ralph (7628331161). No ✅/"done" before then. $0 spend.

- [x] G1: All 4 originals downloaded at full quality (local size = Drive size)
  EVIDENCE: 2026-12-26 IMG_0143 6,108,252 / 0144 6,580,642 / 0147 13,033,803 / 0146 14,209,976 B = Drive. IMG_0145 not uploaded (only 4 files in Originals).
- [ ] G2: V1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py v1 7 20
  EXPECT: CUT_OK v1
- [ ] G3: V1 has every planned cut, no stray/flash frame, bright
  CHECK: python3 cuts.py v1
  EXPECT: CUTS_OK
- [ ] G4: Frame sheet viewed at 2x: all pieces, covers, blades shown; same room; no halo/smear on hands; no face; no text/music; REMOVED.md checked
- [ ] G5: Review page sent; Ralph's OK on that exact cut recorded
- [ ] G6: Drive "CURRENT - Eyebrow Razor Set V1.mp4" in 1clxpmzbS-Wjyq8vLLtSnxFZBppi3T0fu, size = local; Telegram to Grace + Ralph sent after
