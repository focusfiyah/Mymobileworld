# Gates: Valentine's jeans V1

- [x] G1: cut is 1080x1920, 15 s, no audio, no black or frozen stretch
  CHECK: python3 -c "import sys;sys.path.insert(0,'tools/shotcam');import autocut;e,d=autocut.check('ugc/valentines-heart-jeans/review/valentines-jeans-v1.mp4',15.0,True);print('CUT_CLEAN' if not e else e)"
  EXPECT: CUT_CLEAN
  CWD: ../..
  EVIDENCE: automatic-evidence=v1; definition-sha256=5f28b11c5ec61acf29d3afaeed8278f9304ebf469433fdce3d2dae22c647955d; exit=0; EXPECT=matched; output-sha256=c7e5a065e51b96df1de9ac3afee51d536af8bd669ad6c874ce8744ad063ceb45; output-bytes=10; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=e8eeb8c9963d/16 entries
- [x] G2: the app record for this video reads done
  CHECK: python3 tools/shotcam/store.py get valentines-day-elegant-casual-2484-quick /tmp/vj.json >/dev/null && python3 -c "import json;print('STAGE='+json.load(open('/tmp/vj.json'))['stage'])"
  EXPECT: STAGE=done
  CWD: ../..
  EVIDENCE: automatic-evidence=v1; definition-sha256=721fbbf1dd3166252aa0010c06331760b0e7d2f4ebe6a7665c63c3ba338e936d; exit=0; EXPECT=matched; output-sha256=37e7e77b40ec24c25c1364e360a2c1018d077290686504522ff90d51b6e91a17; output-bytes=11; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=e8eeb8c9963d/16 entries
- [x] G3: every frame looked at: same person and room, no on-screen text, product in every shot
  EVIDENCE: 15 fps sheet of the final cut (225 frames) looked at: same person, sweater, jeans and hall, no text, jeans in every frame.
- [x] G4: originals in Drive, 12 files, every size equal to the local file
  EVIDENCE: 12 uploads returned sizes equal to the local files; store.py filed printed FILED 12.
- [x] G5: review page published, dark, video plays in place
  EVIDENCE: https://claude.ai/artifact/32GURaZ824mYuHNznRSzMW
- [x] G6: Ralph OKs this exact cut, then CURRENT file in Drive and app status done
  EVIDENCE: Ralph 2027-01-02 "Approved"; Drive file 24027213 bytes = local; store.py status done printed SAVED.
