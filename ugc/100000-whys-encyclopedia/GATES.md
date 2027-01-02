# Gates: 100000 Whys Shot Cam quick cut

Scope: silent 15 s first cut from Grace's 10 takes, originals filed in Drive, on a review page.

- [x] G1: autocut passes its own checks (size, length, silent, no black/frozen)
  CHECK: grep -c CUT_OK autocut.log
  EXPECT: 1
  EVIDENCE: automatic-evidence=v1; definition-sha256=81aa785b630ab42776ada5199fdd5176ce9468ec964d77c473ed9f43fdddddc4; exit=0; EXPECT=matched; output-sha256=4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865; output-bytes=2; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/100000-whys-encyclopedia; path=e24b37b3c2e6/16 entries
- [x] G2: every tile of the frame sheet looked at; no weak or off-product shot left
  EVIDENCE: looked at the 30-tile sheet: book in every shot, all 10 shots kept
- [x] G3: 10 originals in Drive with sizes equal to the local files, then store.py filed
  EVIDENCE: 10 files in Drive folder 11PtR8tU7H03IQrh8_-jnK-EuHVHMvYb9, every size equal; FILED 10
- [x] G4: cut plays on the private review page and record is set ready
  EVIDENCE: artifact 752493dd-73c2-419f-91c6-2adadcb1e880; store status ready saved
