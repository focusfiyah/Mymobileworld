# Gates: Slouchy Crew Socks edit (Grace, 2026-12-16)

OWNS: ugc/slouchy-crew-socks-edit/**

Scope: Grace's footage edited at full quality from her Drive original, QC'd, OK'd by Ralph, CURRENT in Drive, done message sent.

- [x] G1: Her original is downloaded at full resolution and matches Drive size
  CHECK: stat -c %s orig/socks_orig.mov
  EXPECT: 69699235
  EVIDENCE: automatic-evidence=v1; definition-sha256=1cf43e45b5274c222e65f47a72c82a6b3eb25d67e74f5ae7cec7294d5e9b8fd2; exit=0; EXPECT=matched; output-sha256=5e34ff76c2a666b600214fd014ebb23f8d07d493974234f50119003e9f86c950; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/slouchy-crew-socks-edit; path=39b1921405b8/16 entries
- [x] G2: The brief is known (group msg 559: 7-20 s, silent, every feature)
- [x] G3: V1 is 1080x1920, silent, 7-20 s, matches the plan, no black frames
  CHECK: python3 check.py v1 7 20
  EXPECT: CUT_OK v1
  EVIDENCE: automatic-evidence=v1; definition-sha256=c6ac709f67cdf49873ef2150843e7fd4734b3e8c5d42a12e0a77533188ee1ebd; exit=0; EXPECT=matched; output-sha256=b1ef22e6920f9f4606b4105ee0f0c8c2bcbc1840c19ffe618fdb539d82d47260; output-bytes=17; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/slouchy-crew-socks-edit; path=39b1921405b8/16 entries
- [x] G3b: Every planned cut present, no stray or flash frame, bright
  CHECK: python3 cuts.py v1
  EXPECT: CUTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=f0b78c2df040047ac6ab556b6e07f1cff9707fb0d5fb1618e6df3501df41f648; exit=0; EXPECT=matched; output-sha256=ca23be0f6ec919c840bd39c556125343ccfdc8adb7975a9bf14272e852d8f5ec; output-bytes=44; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/slouchy-crew-socks-edit; path=39b1921405b8/16 entries
- [x] G4: Every shot viewed (start/mid/end frames), same room and hands, REMOVED.md checked; earshot skipped because the cut is silent by brief
- [x] G5: Cut on the review page; Ralph told (push); Grace answered on Telegram without done
  EVIDENCE: 2026-12-16 review https://claude.ai/artifact/VD1JN6ARma61mFPLutqFSe, push sent, Grace group reply 1261 without done
- [x] G6: After Ralph's OK: "CURRENT - Slouchy Socks V1.mp4" in the product folder, size = local
  EVIDENCE: 2026-12-17 Ralph: "Approved"; Drive 1B_zLZ9F6NZ7x8Uz9BDwOcDg5b_POaHOm size 19880337 = local
- [x] G7: "✅ ... V1 (HD) is done and in Drive" sent to Ralph and the group
  EVIDENCE: 2026-12-17 Telegram to Ralph and group (reply to 1350)
- [ ] G8: Brain note + session log written
