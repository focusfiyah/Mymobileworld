# Gates: VIVA CARE walking stick, first cut to Ralph

- [x] G1: 1080x1920 with sound, no black/frozen stretch, pauses at most 0.3 s, each line said once, no false start next to a cut, "the orange cart"
  CHECK: python3 verify.py /tmp/claude-0/s/961684370705/scratchpad/viva/out3/cut.mp4 words.txt
  EXPECT: VIVA_CUT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=e29e19aba3fab0ccd3d9432bc4ea208ef22f183ef80098cbaa96090d65276f2f; exit=0; EXPECT=matched; output-sha256=82449039e24b0ac8cef2a3c0928c28fa07fcb15b6f8293270ec4ffffd20db8aa; output-bytes=42; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/viva-care-walking-stick; path=3575c1f49b5d/16 entries

- [x] G2: all 7 originals in Drive with matching sizes, then marked filed
  EVIDENCE: Drive sizes equal local sizes for 7 of 7; store.py printed FILED 7

- [x] G3: every frame tile and every cut point looked at (same person, room, outfit; product on its words)
  EVIDENCE: 54 tiles at 2 fps plus 36 frames around the 9 cut points looked at; no fault

- [x] G4: claims checked against the live listing and flagged, script not edited
  EVIDENCE: listing opened in camofox 2026-12-27; 3 claims listed on the review page; no line changed

- [x] G5: review page published, app status ready, Ralph notified
  EVIDENCE: artifact TFfp7Wd9G5x2hsPLbnvW6n; store.py status ready; phone push sent

- [x] G6: Ralph OKs the cut; then CURRENT file in Drive, clips moved to Originals, status done
  EVIDENCE: Ralph 2026-12-27 "The video is approved"; V1 found to have a double 'because' at 3.9 s; Ralph 2026-12-27: fix the cuts, QC, put it out again; V2 in Drive 40266248 bytes = local; 7 clips in Originals; store.py done
