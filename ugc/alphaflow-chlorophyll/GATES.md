# GATES: AlphaFlow Chlorophyll, 5 script angles (Shot Cam alpha-flow-chlorophyll-complex-4585-script)

- [x] G1: The whole script gate passes on the current scripts
  CHECK: python3 ../../grace/gate.py . | head -1
  EXPECT: GATE OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=e4de8bc85ee26bce4448cbf86c90202dcfcd7fe53036d2797c4852e921488d05; exit=0; EXPECT=matched; output-sha256=17d7419abd3ee07a10276fb03038a1f7a573452bb442c51c465a56b80793a248; output-bytes=239; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/alphaflow-chlorophyll; path=ea59a34a941a/16 entries
- [x] G2: Five scripts, five different hook ids, every spoken line has a shot, and no banned claim is in a script
  CHECK: python3 check.py scripts
  EXPECT: SCRIPTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=575dd20d8ad534c7fe27c46eb76879a6a992184be8ba133d9e2d0d193c31667f; exit=0; EXPECT=matched; output-sha256=0b7e99be3d630e38f023794098a7dfe8b574585860a3a4bc4f96d52faf47f190; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/alphaflow-chlorophyll; path=ea59a34a941a/16 entries
- [x] G3: Page is dark in light mode, fits 390 px with no sideways scroll, and all five scripts and the photo show
  CHECK: python3 check.py page
  EXPECT: PAGE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=426ea9be424233a02caf5fb544b05251a7e2fcde77008afddffb2c5449e43507; exit=0; EXPECT=matched; output-sha256=27d70e7b791ffa73931451a64ea1ef4afc0a7ed7269e41c2931f328955f4092c; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/alphaflow-chlorophyll; path=ea59a34a941a/16 entries
- [x] G4: Nothing went to Grace or into Shot Cam: the live record still has no shots and is still waiting
  CHECK: python3 check.py record
  EXPECT: RECORD_UNTOUCHED
  EVIDENCE: automatic-evidence=v1; definition-sha256=9105084290d3ae69260dc8b637e8e3871241d823bfb25f4f5344d8ffbaa02409; exit=0; EXPECT=matched; output-sha256=101b67992b8b5f0dc070dc98e9257339cde39bd4e955f0e20585cb4550fad489; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/alphaflow-chlorophyll; path=ea59a34a941a/16 entries
