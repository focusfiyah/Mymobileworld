# Gates: Twice Floss Picks edit (Grace, 2026-12-16)
OWNS: ugc/twice-floss-picks-edit/**
Scope: one silent HD edit (7-20 s) of Grace's own original showing every feature; reviewed by Ralph; CURRENT in Drive only after his OK; Telegram per done/pending rules.

- [x] G1: Original downloaded at full quality (Drive size = local size)
  EVIDENCE: 2026-12-16 orig/floss_orig.mov 22,658,534 B = Drive; HEVC 1080x1920 30fps 31.2 s
- [x] G2: V1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py v1 7 20
  EXPECT: CUT_OK v1
  EVIDENCE: 2026-12-16 CUT_OK v1 13.80s
- [x] G3: V1 has every planned cut, no stray/flash frame, brightness ok
  CHECK: python3 cuts.py v1
  EXPECT: CUTS_OK
  EVIDENCE: 2026-12-16 CUTS_OK cuts=8 missing=[] stray=[] yavg=144
- [x] G4: Frame sheet viewed: features shown (3 strands, strong mint, baking-soda coated waxed floss label, 300 count, pouch of picks); one setting; no text/music added; REMOVED.md checked; earshot skipped (silent)
  EVIDENCE: 2026-12-16 qc/v1_3fps.jpg viewed
- [ ] G5: Review page sent to Ralph (push); Grace told pending (no done/check)
- [ ] G6: After Ralph's OK: CURRENT file in product folder (size = local), ✅ done message to Ralph + Grace group
