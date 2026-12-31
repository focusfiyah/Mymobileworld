# GATES: Knit wide leg jumpsuit, Shot Cam quick2 (Grace, silent quick cuts)

- [x] G1: cut passes autocut's own checks
  CHECK: python3 ../../tools/shotcam/autocut.py /tmp/women-s-four-season-knit-plain-8340-quick2.json /tmp/claude-0/s/977518275211/scratchpad/takes /tmp/claude-0/s/977518275211/scratchpad/recheck
  EXPECT: CUT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=77ea06bc40992a50b1b5aa39825b173dc5ae69eeefab67f1bda9d4bf40a3e097; exit=0; EXPECT=matched; output-sha256=ed03f842a1f1d5f9e86d7fe00cb25085d32f2e7c6a3cf1c298104790a6d25af7; output-bytes=603; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/knit-jumpsuit-shotcam; path=0c4094d31627/16 entries
- [x] G2: finished file is 1080x1920, 6.5-8 s, no audio
  CHECK: python3 -c "import subprocess as s;o=s.check_output(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height:format=duration','-of','csv=p=0','/tmp/claude-0/s/977518275211/scratchpad/out/cut.mp4']).decode().split();print('SPEC_OK' if o[0]=='video,1080,1920' and len(o)==2 and 6.5<=float(o[1])<=8 else o)"
  EXPECT: SPEC_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=2f18c66b4747a518fc333132bc3c97def645993a2bc7c239fc964d8af30b910d; exit=0; EXPECT=matched; output-sha256=b2f2f578ce2787456311e4f021313c4b8223dcffddedfe5b5c93ee8f115a7938; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/knit-jumpsuit-shotcam; path=0c4094d31627/16 entries
- [x] G3: every frame looked at; product shown, moving product-in-hand ending, no still life
  EVIDENCE: looked at full 15 fps strip + shot 5 frames; side close-up zoomed 7% to drop a cut-off mouth
- [x] G4: originals in Drive, all six sizes match, then filed
  EVIDENCE: 6 of 6 sizes match in Drive folder 1610wm7wHC0XnmKhTO5ZmUujsNrYB6Qwv; FILED 6
- [x] G5: cut playable on a dark private review page, record status ready
  EVIDENCE: https://claude.ai/artifact/FVbLXAM2veso23phCjitZc (bg rgb(17,17,17) in light mode); status ready
