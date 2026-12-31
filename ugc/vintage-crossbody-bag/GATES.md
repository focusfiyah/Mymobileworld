# Gates: Shot Cam quick cut, vintage PU crossbody bag (Grace)
- [ ] G1: all 10 originals are in Drive Shot Cam takes with matching sizes
  CHECK: python3 -c "import json,os;d=json.load(open('ugc/vintage-crossbody-bag/drive_sizes.json'));t='/tmp/claude-0/s/243807805099/scratchpad/takes';assert len(d)==10 and all(os.path.getsize(os.path.join(t,k))==v for k,v in d.items());print('SIZES_MATCH')"
  EXPECT: SIZES_MATCH
- [ ] G2: the cut passes autocut's own checks (1080x1920, length, no black/frozen, silent)
  CHECK: grep -c CUT_OK ugc/vintage-crossbody-bag/autocut.log
  EXPECT: 1
- [x] G3: every tile of the sheet and the whole cut looked at: same bag, same room, brown complexion, moving product-in-hand ending
  EVIDENCE: sheet.jpg (30 tiles) and a 4 fps strip of the graded cut looked at 2026-12-31
- [x] G4: sound check or frame check row done and the cut is on a private dark review page
  EVIDENCE: silent video (no audio track, sound check n/a); page CKxvp1q4xX291b6GSvdoFd, body rgb(17,17,17) in light mode
- [x] G5: session record moved to ready and phone push sent
  EVIDENCE: store.py printed SAVED ... ready; PushNotification returned "Mobile push requested"
