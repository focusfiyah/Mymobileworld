# Gates: Shot Cam

OWNS: tools/shotcam/**, research/shot-cam/**

Scope: a web page that opens from a link on iPhone and Android, shows a job's shot list, records each shot with a 3-2-1 countdown (page camera or the phone's own camera), allows retakes and any order, and sends the takes to Google Drive through the share menu; deployed free on Netlify.

- [x] G1: the page records a take end to end in a real browser (fake camera): shot list loads, countdown, record, keep, shot ticked, take named by shot, no sideways scroll at phone width
  CHECK: python3 test_shotcam.py
  EXPECT: SHOTCAM_TEST_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=325944f204ee2d0fdd416719673054589158aface88bd1827e6ce30091a61f59; exit=0; EXPECT=matched; output-sha256=d05a68c7abc3a0b7888583c0e2fa3aa224a2da61134d62232a3d50180095ff25; output-bytes=150; shell=/bin/sh; cwd=/home/user/Mymobileworld/tools/shotcam; path=7f4fb4b02918/15 entries

- [x] G2: the live Netlify link serves the page and the sample shot list
  CHECK: python3 check_live.py
  EXPECT: SHOTCAM_LIVE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=d57066d3837d38d5b500ee4418d9eb59143004fb9c2d717b2230901df8a4611d; exit=0; EXPECT=matched; output-sha256=d7a08bb61db5620d7e1d64f238bdd3139597771dcbf4b3e2e2b0948ab0c85689; output-bytes=87; shell=/bin/sh; cwd=/home/user/Mymobileworld/tools/shotcam; path=7f4fb4b02918/15 entries

- [ ] G9: one real product filmed by Grace on her iPhone, link to first cut, timed (replaces the old G3 iPhone test, Ralph 2026-12-26: "one test at the end")
  EVIDENCE: pending

- [x] G4: Android test on Ralph's OnePlus (Chrome): page camera and phone camera takes both reach Drive
  EVIDENCE: 2026-11-11 Ralph's OnePlus, Chrome. Page camera: 3 takes in Drive "Shot Cam test" at the phone's sizes (18.4/17.0/13.1 MB); S01 probed 1080x1920 H.264 28.8 fps 11.6 Mbit/s + AAC. Phone camera: 1 take, 20.8 MB, 1080x1920 (rotated), 29.6 fps, 17.5 Mbit/s. Frames looked at, sharp. Bug found and fixed: a single shared take was named after the list title with no .mp4 (share title removed, deployed 6af4bc50); fix not yet re-sent from the phone.

- [x] G5: the whole app works in a browser: tabs, four video kinds, link reading, names, sending
  CHECK: python3 test_app.py
  EXPECT: APP_TEST_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=dc43614cb94c1652e5ff54a25030221366ee67b3dba02a3382219380063b11ef; exit=0; EXPECT=matched; output-sha256=b7c9804e51ba4283eb9e87097de3a319559c9c272a2ccaecd57dce92a7a7bdb8; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/tools/shotcam; path=83e6c3969c91/16 entries

- [x] G6: hand-over and spoken stage notes: each stage once, a failed note is retried, new takes show again
  CHECK: python3 test_store.py
  EXPECT: STORE_TEST_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=65322c0087742025f700affd16b188f89edfe4c4e158b1d9f98abb0b3618279c; exit=0; EXPECT=matched; output-sha256=9942d0c48832db7758d31df8b4a3d7c7e72f894ebabe1909e47f9dba3ea990dc; output-bytes=14; shell=/bin/sh; cwd=/home/user/Mymobileworld/tools/shotcam; path=83e6c3969c91/16 entries

- [x] G7: first cut on real footage, all kinds of edit, sheets looked at
  EVIDENCE: 2026-12-26 pillow originals, quick: CUT_OK 7.00 s; Grace's Wag Bag clip, on camera: CUT_OK 14.00 s, 95% script match (3 words differ, read as mishearings of cart/it/and), longest pause 0.25 s; same voice over pillow clips: CUT_OK 14.00 s, 8 shots. Freestyle talking (5 tries of one script + a silent clip): best try kept, 99% of words, longest pause 0.19 s, CUT_OK 13.50 s; Freestyle silent: CUT_OK 7.00 s; on-camera and voiceover rerun after the pause fix: CUT_OK 13.80 s, longest pause 0.19 s

- [ ] G8: the hourly check holds the Shot Cam pickup step
  EVIDENCE: pending. 2026-12-26: the service refused the change from the Shot Cam session; Ralph must ask for it in the "Overall Telegram check" conversation. Until then the check still forwards Grace's uploads in "Shot Cam takes" to the Shot Cam session, which runs INTAKE.md part 1; new script requests and Ralph's own takes wait for "check Shot Cam".

- [x] G10: Freestyle is live (built and tested, publish held so Ralph's changes go out in the same one)
  CHECK: node -e "fetch('https://shotcam-azariah.netlify.app/').then(r=>r.text()).then(t=>console.log(t.includes('data-v=\"free\"')?'FREESTYLE_LIVE':'NOT_LIVE'))"
  EXPECT: FREESTYLE_LIVE
  EVIDENCE: automatic-evidence=v1; definition-sha256=e34bf88f2bb7bd4203318a442e6eb32cf194d4559ab0c1820e4d74b1658c298e; exit=0; EXPECT=matched; output-sha256=32d5d815d8ef7be77d9a778b1e9c8987b38d811a291428e21fc6f734a200a447; output-bytes=15; shell=/bin/sh; cwd=/home/user/Mymobileworld/tools/shotcam; path=ce0cd9f77ca7/16 entries
