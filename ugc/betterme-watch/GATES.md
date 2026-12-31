# Gates: BetterMe watch, Grace Shot Cam quick cuts 15 s

- [ ] G1: all 10 sent takes are here at the app's exact sizes
  CHECK: python3 -c "import json,os;r=json.load(open('record.json'));n=sum(os.path.getsize('/tmp/claude-0/s/604321419661/scratchpad/takes/'+t['name'])==t['size'] for t in r['takes']);print('TAKES',n)"
  EXPECT: TAKES 10
- [ ] G2: the cut passes autocut's own checks (1080x1920, length, no black/frozen, silent)
  CHECK: cat /tmp/claude-0/s/604321419661/scratchpad/autocut.log
  EXPECT: CUT_OK
- [ ] G3: finished cut is 1080x1920, 14-16 s, no audio
  CHECK: ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of compact /tmp/claude-0/s/604321419661/scratchpad/out/v1.mp4 | python3 -c "import sys;t=sys.stdin.read();d=float(t.split('duration=')[1]);print('CUT_SHAPE' if 'width=1080|height=1920' in t and 'audio' not in t and 14<=d<=16 else 'BAD '+t)"
  EXPECT: CUT_SHAPE
- [ ] G4: every frame of the cut looked at (product in frame, moving, no thumb/face problems, strong first second)
  Manual.
- [ ] G5: originals in Drive "Shot Cam takes"/product/date, all 10 sizes match
  Manual.
- [ ] G6: cut playable on a private review page (dark), app status ready, Ralph pushed
  Manual.
