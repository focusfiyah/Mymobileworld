# Gates: patent slingback heels, first cut
- [x] G1: cut is 1080x1920, 13-16 s, no audio stream
  CHECK: ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of csv=p=0 /tmp/claude-0/s/583177475480/scratchpad/V1/cut.mp4 | python3 -c "import sys;l=sys.stdin.read().split();print('OK' if l[0]=='video,1080,1920' and len(l)==2 and 13<=float(l[1])<=16 else l)"
  EXPECT: OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=8bdaf7657e91c44d3f742a0ca2071ac37d8cd2f04d906e23c2aed03afdfc7337; exit=0; EXPECT=matched; output-sha256=a12b7cb43c9d9134b5bb1b35e9096b66775d9e92e7611d1cc92b02edd6782a87; output-bytes=3; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/patent-slingback-heels; path=5143ee257131/16 entries
- [x] G2: no black or frozen stretch in the cut
  CHECK: python3 -c "import sys;sys.path.insert(0,'/home/user/Mymobileworld/tools/shotcam');import autocut as A;print('CLEAN' if not A.check('/tmp/claude-0/s/583177475480/scratchpad/V1/cut.mp4',14.0,True)[0] else 'BAD')"
  EXPECT: CLEAN
  EVIDENCE: automatic-evidence=v1; definition-sha256=2d65275054d9389254fca86c8259051b96fb7d07a612e5fc692702ab898377f3; exit=0; EXPECT=matched; output-sha256=0b98843240a0b1a2384483206c02be8968dd809eb73838820be24cb7d6d6aeb9; output-bytes=6; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/patent-slingback-heels; path=5143ee257131/16 entries
- [x] G3: red soles in the first frame, ends on the shoe in her hand, one person and room throughout
  EVIDENCE: read the 5 fps strip of the final cut: frame 0 is both red soles, last shot is the shoe held to the lens; same person, outfit and entry hall in all 9 shots (S03-style overhead frames show the same floor and rug)
- [x] G4: all 11 originals filed in Drive with matching sizes (Drive search of folder 1P2CXgpg vs local sizes)
  EVIDENCE: Drive search of 1P2CXgpg returned 11 files; each fileSize equals the local size; store.py filed printed FILED 11
- [x] G5: review page plays the video in dark mode and app status is ready
  EVIDENCE: body background rgb(16,16,19) in a light-mode browser; page published with cut.mp4; store.py printed ready. Playback on a phone not tested
