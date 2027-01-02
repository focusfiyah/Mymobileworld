# Gates: Women's Plush-Lined Winter Snow Boots edit (Grace, 2026-12-24)

OWNS: ugc/snow-boots-edit/**

Scope: Grace's own footage edited at full quality from her Drive originals (all uploads re-listed), QC'd, OK'd by Ralph, CURRENT in Drive, done message sent.

- [x] G1: Every original in the Originals folder is downloaded at full size (Drive size = local size)
  EVIDENCE: 2026-12-24 re-listed folder, only IMG_0049.MOV so far; 117,683,442 B downloaded = Drive size (IMG_0049.MOV 117,683,442 B, HEVC HLG 1080x1920 rot -90, 102 s, silent product demo, hands only)
- [x] G2: The edit Grace wants (length, features, music, count) is known from her notes or asked
  EVIDENCE: 2026-12-24 msgs 1454-1459 not readable by bot API; Ralph tapped 'Use my default brief' (7-20 s, every feature, silent) and 'One 15 s V1'
- [x] G3: Each cut is 1080x1920, SDR-tonemapped (not washed out), within the planned length, no black frames
  CHECK: python3 check.py v1 7 20
  EXPECT: CUT_OK v1
  EVIDENCE: 2026-12-24 CUT_OK v1 16.30s; cuts.py CUTS_OK yavg=131
- [x] G4: Every shot viewed on a frame sheet + frames around each cut; REMOVED.md checked; earshot skipped/ run with reason
  EVIDENCE: 2026-12-24 qc/v1_3fps.jpg + qc/v1_cuts.jpg viewed; fixed shot 1 tail (turn-away, end 8.4->7.9); hands whole, colours normal after HLG tone-map; earshot skipped: silent cut
- [x] G5: Cut on a review page, Ralph told (push); Grace answered without done/checkmark
  EVIDENCE: 2026-12-24 https://claude.ai/artifact/S9wH8sy17d4UWSUhnU8KD2 ; push sent; Telegram note to Grace group msg 1487
- [x] G6: After Ralph's OK on that exact cut: "CURRENT - ..." in the product folder 1lUc3-IIosNBUx7XUnK1f2sYNF8IGIpjJ, Drive size = local
  EVIDENCE: 2026-12-24 Ralph replied 'Approved'; Drive 100nXUjFvGwt0GeqdhhVGsl-frUQgozSU size 20815436 = local out/boots_v1.mp4; folder holds only Originals + this file
- [x] G7: "✅ ... is done and in Drive" sent to Ralph on Telegram
  EVIDENCE: 2026-12-24 sent to Ralph private chat and Grace group (see run output)
