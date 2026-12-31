# Gates: Michael Dance Moves Hoodie, Shot Cam quick cut
- [x] G1: cut is 1080x1920, 7 s, silent, no black or frozen stretch
  CHECK: python3 -c "import sys; sys.path.insert(0,'/home/user/Mymobileworld/tools/shotcam'); import autocut as A; e,d=A.check('/tmp/claude-0/s/503623335979/scratchpad/sc/v2/cut.mp4',7.0); print('CUT_PASS' if not e else e)"
  EXPECT: CUT_PASS
  EVIDENCE: automatic-evidence=v1; definition-sha256=7a25be4fbed1839fb6d88ad5ae7109b8bd416bb97f5f6ede12885982ed384c2c; exit=0; EXPECT=matched; output-sha256=b67cf0ced44af4262bf5ed4d304d93fd54e4f9e37cfa288514dd18005ef1fbc6; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/michael-dance-hoodie; path=1429c4ab656a/16 entries
- [x] G2: every frame sheet tile looked at: product from frame 0, same person, room and hoodie, no on-screen text
  EVIDENCE: 5 fps frame sheet of v2 cut (35 tiles) read: print close-up from frame 0, same woman, room, hoodie; no text added
- [x] G3: the six originals are in Drive "Shot Cam takes" / product / date quick cuts, every size equal to the local file
  EVIDENCE: 6 uploads to 1TkSICYcZcrIKhUsSFQmKdkpVe78Wf5mk, sizes 5799223/5790071/5804032/5786459/5782665/5781837 equal local; store.py FILED 6
- [x] G4: cut playable on a private dark review page, record marked ready
  EVIDENCE: published https://claude.ai/artifact/979Sq3FwB4foWWgKh3F71H (color-scheme dark); store.py status ready
