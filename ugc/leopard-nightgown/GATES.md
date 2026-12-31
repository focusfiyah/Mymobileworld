# Gates: leopard nightgown quick cuts
Scope: silent 25 s cut from Grace's 14 takes, originals in Drive, cut on a private review page.

- [x] G1: the cut passes the tool's own checks (size, length, no audio, no black or freeze)
  CHECK: cat /tmp/claude-0/s/938384232202/scratchpad/sc/cut.log
  EXPECT: CUT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=7cabdb8db927f134d9e5724ecfbd08a08f9bfe545111a65934be65ed1cfaa179; exit=0; EXPECT=matched; output-sha256=115e167e1a4f9dfdfe36e6cefa7ad819f38527195c7bcb835a55dc526144950e; output-bytes=1600; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/leopard-nightgown; path=1b9fe2813ebb/16 entries

- [x] G2: every one of the 14 takes is in Drive with the same size as the local file
  CHECK: python3 /tmp/claude-0/s/938384232202/scratchpad/sc/sizes.py
  EXPECT: SIZES_MATCH 14
  EVIDENCE: automatic-evidence=v1; definition-sha256=26d54d529bbd552f913ae949ceb4ca326bbb1c5d55bdf1abaff9fcd6f23bb3f3; exit=0; EXPECT=matched; output-sha256=255df8aa08e7fd191d22f597af7a2fc1074bbfbff43dc582f28cd7d05249a49d; output-bytes=15; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/leopard-nightgown; path=1b9fe2813ebb/16 entries

- [x] G3: every tile of the sheet looked at: same garment and person, product visible, last shot moving in hand, no dark shot
  EVIDENCE: looked at all 42 tiles of sheet.jpg: same dress, person and room in every shot, dress visible, last shot is her moving, lowest light 111

- [x] G4: review page published with the cut playing in place, dark background checked in light mode
  EVIDENCE: https://claude.ai/artifact/TMNGCKNyiU3v2uwWAcxAk1 (version 1798691092-f18a); check_dark.py in light mode printed BG rgb(17, 17, 17); playback on a phone not tested

- [x] G5: app status set to ready and Grace's cut not sent out before Ralph's OK
  EVIDENCE: store.py status ready, no --url; nothing sent to Grace
