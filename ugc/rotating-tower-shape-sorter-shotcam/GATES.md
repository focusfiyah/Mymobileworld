# Gates: Rotating Tower Shape Sorter freestyle cut
(CHECK lines use CUT = /tmp/claude-0/s/319025233410/scratchpad/rt/cut.mp4; written after the first render, during QC.)

- [x] G1: cut is 1080x1920 and 7-20 s
  CHECK: ffprobe -v error -select_streams v -show_entries stream=width,height:format=duration -of csv=p=0 /tmp/claude-0/s/319025233410/scratchpad/rt/cut.mp4 | python3 -c "import sys;a=sys.stdin.read().split();w,h=a[0].split(',');print('SHAPE_OK' if (w,h)==('1080','1920') and 7<=float(a[1])<=20 else 'BAD')"
  EXPECT: SHAPE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=051cfd2e37314a425f3687fe56b10385bb3512f141035cf21a3f6254d3e4caf5; exit=0; EXPECT=matched; output-sha256=87768d41cf901d576e145b3c994280c1d773b2198d6b2448e58fb154c41a6dd4; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/rotating-tower-shape-sorter-shotcam; path=ab0d44bfcf5a/16 entries
- [x] G2: loudness within -16 to -12 LUFS
  CHECK: ffmpeg -i /tmp/claude-0/s/319025233410/scratchpad/rt/cut.mp4 -af ebur128 -f null - 2>&1 | python3 -c "import sys,re;v=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',sys.stdin.read())[-1]);print('LOUD_OK' if -16<=v<=-12 else v)"
  EXPECT: LOUD_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=1d837fc6227f3cf0ea9b11f67f7a69731d3ee618627185110d5e369900aec75c; exit=0; EXPECT=matched; output-sha256=cf6ef4eb120d68bf3d5e7aef949a64546837fd1267fe4b591de4b7e57813f250; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/rotating-tower-shape-sorter-shotcam; path=ab0d44bfcf5a/16 entries
- [x] G3: Grace's original is in Drive, same size (130080497 bytes)
  EVIDENCE: Composio upload reply: size 130080497, equal to the pulled take; store.py filed printed FILED 1
- [x] G4: frame sheet looked at: toy working in a hand from frame 0, ends on moving toy in hand, no on-screen text
  EVIDENCE: viewed 3 fps sheet of the cut: rings spinning in a hand at frame 0, ends on the held toy spinning, no text
- [x] G5: review page with the playable cut is published
  EVIDENCE: https://claude.ai/artifact/FW16zMbC9BCTQpf1pxtKnf
