# Gates: Shot Cam quick cut, vintage PU crossbody bag (Grace)
- [x] G1: all 10 originals are in Drive Shot Cam takes with matching sizes
  CHECK: python3 -c "import json,os;d=json.load(open('drive_sizes.json'));t='/tmp/claude-0/s/243807805099/scratchpad/takes';assert len(d)==10 and all(os.path.getsize(os.path.join(t,k))==v for k,v in d.items());print('SIZES_MATCH')"
  EXPECT: SIZES_MATCH
  EVIDENCE: automatic-evidence=v1; definition-sha256=6083ca6debd2c0e8dab6f182cadf2f6524e8fd863d6d717739f8a84012cdff2e; exit=0; EXPECT=matched; output-sha256=1ea4737379c97ba17e324b3303d315b5ff4159bc5902e8d10f15983d4b502aee; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/vintage-crossbody-bag; path=8401521cd9f0/16 entries
- [x] G2: the cut passes autocut's own checks (1080x1920, length, no black/frozen, silent)
  CHECK: grep -c CUT_OK autocut.log
  EXPECT: 1
  EVIDENCE: automatic-evidence=v1; definition-sha256=81aa785b630ab42776ada5199fdd5176ce9468ec964d77c473ed9f43fdddddc4; exit=0; EXPECT=matched; output-sha256=4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865; output-bytes=2; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/vintage-crossbody-bag; path=8401521cd9f0/16 entries
- [x] G3: every tile of the sheet and the whole cut looked at: same bag, same room, brown complexion, moving product-in-hand ending
  EVIDENCE: sheet.jpg (30 tiles) and a 4 fps strip of the graded cut looked at 2026-12-31
- [x] G4: sound check or frame check row done and the cut is on a private dark review page
  EVIDENCE: silent video (no audio track, sound check n/a); page CKxvp1q4xX291b6GSvdoFd, body rgb(17,17,17) in light mode
- [x] G5: session record moved to ready and phone push sent
  EVIDENCE: store.py printed SAVED ... ready; PushNotification returned "Mobile push requested"
