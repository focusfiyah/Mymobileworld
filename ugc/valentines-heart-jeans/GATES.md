# Gates: Valentine's jeans V1

- [x] G1: cut is 1080x1920, 15 s, no audio, no black or frozen stretch
  CHECK: python3 -c "import sys;sys.path.insert(0,'tools/shotcam');import autocut;e,d=autocut.check('ugc/valentines-heart-jeans/review/valentines-jeans-v1.mp4',15.0,True);print('CUT_CLEAN' if not e else e)"
  EXPECT: CUT_CLEAN
  CWD: ../..
  EVIDENCE: automatic-evidence=v1; definition-sha256=5f28b11c5ec61acf29d3afaeed8278f9304ebf469433fdce3d2dae22c647955d; exit=0; EXPECT=matched; output-sha256=c7e5a065e51b96df1de9ac3afee51d536af8bd669ad6c874ce8744ad063ceb45; output-bytes=10; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=e8eeb8c9963d/16 entries
- [x] G2: the app record for this video reads ready
  CHECK: python3 tools/shotcam/store.py get valentines-day-elegant-casual-2484-quick /tmp/vj.json >/dev/null && python3 -c "import json;print('STAGE='+json.load(open('/tmp/vj.json'))['stage'])"
  EXPECT: STAGE=ready
  CWD: ../..
  EVIDENCE: automatic-evidence=v1; definition-sha256=80c6d43ee67a9260c117ebc30416d8b44d24854fed69a1d77a1342f45ba976d6; exit=0; EXPECT=matched; output-sha256=ab36c4057595a8739e1b1ba620a740abaacb4311110cc7ddaa72c4d01e7ab2c5; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=e8eeb8c9963d/16 entries
- [x] G3: every frame looked at: same person and room, no on-screen text, product in every shot
  EVIDENCE: 15 fps sheet of the final cut (225 frames) looked at: same person, sweater, jeans and hall, no text, jeans in every frame.
- [x] G4: originals in Drive, 12 files, every size equal to the local file
  EVIDENCE: 12 uploads returned sizes equal to the local files; store.py filed printed FILED 12.
- [x] G5: review page published, dark, video plays in place
  EVIDENCE: https://claude.ai/artifact/32GURaZ824mYuHNznRSzMW
- [ ] G6: Ralph OKs this exact cut, then CURRENT file in Drive and app status done
