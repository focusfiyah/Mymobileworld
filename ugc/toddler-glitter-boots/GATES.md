# Gates: Toddler glitter ankle boots, Shot Cam quick cuts (Grace)

OWNS: ugc/toddler-glitter-boots/**

- [x] G1: cut passes autocut's own checks (1080x1920, length, silent, no black/frozen)
  CHECK: grep -c '"CUT_OK"\|CUT_OK' /tmp/claude-0/s/432429168943/scratchpad/boots/autocut.log
  EXPECT: 1
  EVIDENCE: automatic-evidence=v1; definition-sha256=37dcc083d9ad9da4aac63bed6cb98f23421b3c4b92bc4dac0bc1238aa82e2986; exit=0; EXPECT=matched; output-sha256=4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865; output-bytes=2; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/toddler-glitter-boots; path=386888d8d27d/16 entries
- [x] G2: originals in Drive with sizes equal to local, then marked filed
  EVIDENCE: 10/10 Drive sizes equal to local (search of folder 1ptJ1YZ5...), store.py filed: FILED 10
- [x] G3: every tile of the sheet and the frame strip looked at (same product, no thumb/blur/dead shot)
  EVIDENCE: sheet.jpg and 4 fps strip viewed: same pair in every shot, no dead or thumb shot; shot 8 has no size comparison
- [x] G4: cut playable on a private dark review page; status ready; phone push sent
  EVIDENCE: artifact H4U1yejHn6tNsBj5spYGpf published dark; SAVED ready; Mobile push requested

- [x] G5: V2 shows the zipper going all the way down; 15 s, silent, autocut check clean
  EVIDENCE: S05 8 fps strip shows the pull travel 0.4-1.75 s; autocut.check returned no problems, 15.0 s; 4 fps strip of V2 viewed
