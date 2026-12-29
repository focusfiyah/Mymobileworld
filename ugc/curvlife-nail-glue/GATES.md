# Gates: CurvLife ProBonding Brush-On Nail Glue edit (Grace's own footage, 2026-12-29)
OWNS: ugc/curvlife-nail-glue/**
Scope: one silent HD edit (7-20 s) of Grace's originals showing every feature of the glue (and remover if in footage); Ralph OKs the exact cut before Drive CURRENT; Telegram done msg with check mark only when finished.

- [x] G1: originals downloaded at full quality, Drive size = local size
  CHECK: stat -c %s orig/IMG_0241.MOV orig/IMG_0243.MOV orig/IMG_0244.MOV | paste -sd,
  EXPECT: 24282644,241635820,207021866
  EVIDENCE: automatic-evidence=v1; definition-sha256=64a9e9127b6e0af92cea86edaf495702af2c131f0467a0956c42ae14b82c11b1; exit=0; EXPECT=matched; output-sha256=c3946bcde929fc3d4fcdb7e9504e1eba3a7ca2b38e4eb83bde3ca1a02cb726ee; output-bytes=29; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/curvlife-nail-glue; path=b72fd3627a99/16 entries
- [x] G2: every original watched (frame sheets, 1 fps, tone-mapped): content map in README
  EVIDENCE: qc/s41_00, s43_00-03, s44_00-03 viewed 2026-12-29
- [x] G3: footage gap handled: IMG_0242 (glue applied) missing; Ralph tapped 'Cut now, remover-led'
  EVIDENCE: 2026-12-29 AskUserQuestion answer; Telegram done msg 1604 names the gap
- [x] G4: V1 1080x1920, silent, 7-20 s, no black/frozen frames, HLG tone-mapped
  CHECK: python3 check.py v2 7 20
  EXPECT: CUT_OK v2
  EVIDENCE: automatic-evidence=v1; definition-sha256=559c917a15c8c30ea1871a6ed09be28ca55197b9c7ea8a573f29ee647fcd79c2; exit=0; EXPECT=matched; output-sha256=c6075bab1ea481a9549f14b38e88d3f4e31b05b67c1f7cbe4a67ca598e3ef2b6; output-bytes=17; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/curvlife-nail-glue; path=b72fd3627a99/16 entries
- [x] G5: frame sheet of V1 viewed: product on its beat, one setting, same hands/nails, no text, REMOVED.md checked
  EVIDENCE: qc/v1_sheet.jpg + qc/v2_tail.jpg viewed; pink stick and blurry palm trimmed
- [x] G6: Ralph OK ('Approved when done', 2026-12-29), Drive CURRENT, sizes match
  EVIDENCE: Drive 1PXaNPA-aMe0fYc56Y7KO5Zz9evl5Crok 11844058 B = local; originals already in Originals folder
