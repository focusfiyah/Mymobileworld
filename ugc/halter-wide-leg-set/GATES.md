# Gates: halter set quick cut

- [x] G1: 11 originals filed in the dated Drive folder at matching sizes
  EVIDENCE: 2027-01-01 Drive listing: all 11 names present, each size equal to the local file; store.py filed printed FILED 11
- [x] G2: cut is 1080x1920, 30 fps, 15 s, silent
  CHECK: ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate:format=duration -of csv=p=0 /tmp/sc5827/out/cut.mp4 | tr '\n' ' '
  EXPECT: video,1080,1920,30/1 15.000000
  EVIDENCE: automatic-evidence=v1; definition-sha256=3132d2dba8f48a874c94246c5a63bfd5c147eeecf6cc58581349d1d55e82e7ae; exit=0; EXPECT=matched; output-sha256=bc6298022d82d6e43e054c663657596daf5c7c27149b80fe0a66c939fe71b687; output-bytes=31; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/halter-wide-leg-set; path=bca0418066ab/16 entries
- [x] G3: same person, outfit and room in every shot, no black or frozen stretch
  EVIDENCE: 2027-01-01 frame sheet every 1/6 s looked at; autocut.check printed CUT_OK
- [x] G4: review page dark in a light-mode browser and record set to ready
  EVIDENCE: 2027-01-01 body background rgb(16, 17, 20); store.py printed SAVED ready
