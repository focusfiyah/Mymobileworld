# Gates: BetterMe watch, Grace Shot Cam quick cuts 15 s

- [x] G1: all 10 sent takes are here at the app's exact sizes
  CHECK: python3 -c "import json,os;r=json.load(open('record.json'));n=sum(os.path.getsize('/tmp/claude-0/s/604321419661/scratchpad/takes/'+t['name'])==t['size'] for t in r['takes']);print('TAKES',n)"
  EXPECT: TAKES 10
  EVIDENCE: automatic-evidence=v1; definition-sha256=5a10a3de14531cadc17abae9ec841ec1959bf9ed69c13d410cb20549bb0210a8; exit=0; EXPECT=matched; output-sha256=d83b6e8749eec19c087478bdfcc1c87890f5640409b201e1e9c5b64c279155ba; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/betterme-watch; path=7960cfc56fb4/16 entries
- [x] G2: the cut passes autocut's own checks (1080x1920, length, no black/frozen, silent)
  CHECK: cat /tmp/claude-0/s/604321419661/scratchpad/autocut.log
  EXPECT: CUT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=79c0d134fdd1b573c63e3016a497bbc5b8ccad84041ee8150eb65a986c97e0cd; exit=0; EXPECT=matched; output-sha256=91776a596ea0caedd174ab8b16902c066ea95bce936f44eb7dec014332cfa230; output-bytes=23; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/betterme-watch; path=7960cfc56fb4/16 entries
- [x] G3: finished cut is 1080x1920, 14-16 s, no audio
  CHECK: ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of compact /tmp/claude-0/s/604321419661/scratchpad/out/v1.mp4 | python3 -c "import sys;t=sys.stdin.read();d=float(t.split('duration=')[1]);print('CUT_SHAPE' if 'width=1080|height=1920' in t and 'audio' not in t and 14<=d<=16 else 'BAD '+t)"
  EXPECT: CUT_SHAPE
  EVIDENCE: automatic-evidence=v1; definition-sha256=5c9edfa9c8c517939c62a1c2fd1129ea76ab3b5823083aeae5edc09504966616; exit=0; EXPECT=matched; output-sha256=596ae8ca96d48bdcb4d35d4bead7059a76807103cd28005693151a32eaae292a; output-bytes=10; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/betterme-watch; path=7960cfc56fb4/16 entries
- [x] G4: every frame of the cut looked at (product in frame, moving, no thumb/face problems, strong first second)
  Manual.
  EVIDENCE: all 449 frames viewed on tile sheets, changed shots viewed again
- [x] G5: originals in Drive "Shot Cam takes"/product/date, all 10 sizes match
  Manual.
  EVIDENCE: Drive sizes of 10 files equal the app's; store.py filed: FILED 10
- [x] G6: cut playable on a private review page (dark), app status ready, Ralph pushed
  Manual.
  EVIDENCE: artifact B8YD3z22jfZZB3RrXQb2Mc, body rgb(17,17,17) in light mode, status ready, push requested
