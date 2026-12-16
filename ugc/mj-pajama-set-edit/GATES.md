# Gates: Michael Jackson Pajama Set edit (Grace, 2026-12-16)

OWNS: ugc/mj-pajama-set-edit/**

Scope: Grace's own footage edited at full quality from her Drive original, QC'd, OK'd by Ralph, CURRENT in Drive, done message sent.

- [x] G1: Original downloaded at full quality, size = Drive
  EVIDENCE: 2026-12-16 orig/mj.mov 43,109,041 B = Drive 1SXcBOwzA1oawXlf8CHNY_9VI-iJC6Pc5; HEVC 1080x1920 30 fps 49.3 s
- [x] G2: V1 is 1080x1920, silent, 7-20 s, matches plan, no black frames
  CHECK: python3 check.py v1 7 20
  EXPECT: CUT_OK v1
  EVIDENCE: 2026-12-16 CUT_OK v1 14.00s
- [x] G3: every planned cut present, no stray flash, bright
  CHECK: python3 cuts.py v1
  EXPECT: CUTS_OK
  EVIDENCE: 2026-12-16 CUTS_OK cuts=8 yavg=129
- [x] G4: frame sheet viewed; one room/person; features shown; REMOVED.md checked; earshot skipped (silent for her music)
  EVIDENCE: qc/v1_4fps.jpg viewed; trimmed head-whip blur from side turn
- [x] G5: cut on review page, Ralph pushed, Grace told without done/check
  EVIDENCE: https://claude.ai/artifact/4N5uanvD6vEhhWcQ55mUwv
- [x] G6: after Ralph's OK: "CURRENT - Michael Jackson Pajama V1.mp4" in product folder
  EVIDENCE: Ralph said "Approved"; Drive 1vMlnx5R_7ekRCB1iJKv3wNKR1lan-aJB size 23306691 = local out/mj_v1.mp4; parent 1zRWH0Vz-pfrkkFQYiBv9E_0FvYM1zeoV
- [x] G7: done message with check mark to Ralph and Grace group
  EVIDENCE: sent 2026-12-16 to chat 7628331161 and group -5234107715
- [ ] G8: brain note + session log pushed
