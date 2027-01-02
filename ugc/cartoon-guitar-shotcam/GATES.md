# Gates: Cartoon guitar, Grace Shot Cam freestyle
- [x] G1: originals are in Drive and sizes match
  CHECK: test -f /tmp/claude-0/s/485218277618/scratchpad/filed.ok && echo FILED_OK
  EXPECT: FILED_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=4bc8aa3cb4f066015074629f3290548447215c3d63e9bd556e7984e4dd7a28e5; exit=0; EXPECT=matched; output-sha256=a4b0a8608e8b138de3c01dba7df69bf346c5fb30a7bb3ee3902ae1ea4b32964a; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/cartoon-guitar-shotcam; path=e10e38399c96/16 entries
- [x] G2: autocut's own checks pass on the final cut
  CHECK: cat /tmp/claude-0/s/485218277618/scratchpad/cut.log
  EXPECT: CUT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=f3b83337ccaf0d4e3dfd41f8b32f21264624aa973ad2087cb4f4d4aa26a44841; exit=0; EXPECT=matched; output-sha256=4c15dbbc9b3291aa2dd85baa47a3f9f12302296286e1267f4e01fb85e4903fa9; output-bytes=393; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/cartoon-guitar-shotcam; path=e10e38399c96/16 entries
- [x] G3: manual: every tile of the sheet looked at, best hook first, no leftovers, no gap over 0.2 s, joins checked by transcript and earshot (not by ear)
  EVIDENCE: 36-tile sheet viewed; hook is product lighting up in a hand; longest pause 0.16 s; transcript matches her lines; earshot critique ran
- [x] G4: manual: cut is on the review page and the video status is ready
  EVIDENCE: review page https://claude.ai/artifact/L7PUzxdQ25Np8K4sHT763t; store.py status ready SAVED
