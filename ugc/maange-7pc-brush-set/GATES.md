# Gates: MAANGE 7pc brush set, Shot Cam quick cut

- [x] G1: cut passes autocut's own check (1080x1920, length, no audio, no black/frozen)
  CHECK: ffprobe -v error -select_streams v -show_entries stream=codec_type,width,height -of csv=p=0 /tmp/claude-0/s/120123758880/scratchpad/maange/out/cut.mp4
  EXPECT: video,1080,1920
  EVIDENCE: automatic-evidence=v1; definition-sha256=ab028841ccd2f8e077a6237c64fef1a6e0260a143bc6e5e00d846ae3ee67b76b; exit=0; EXPECT=matched; output-sha256=d1425e33539fcd05cfa541e5cc824ca299b32b4550efa4edb60b728bbe005e23; output-bytes=16; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/maange-7pc-brush-set; path=1d34a8076d9c/16 entries
- [x] G2: cut is silent
  CHECK: node -e "const s=require('child_process').execSync('ffprobe -v error -show_entries stream=codec_type -of csv=p=0 /tmp/claude-0/s/120123758880/scratchpad/maange/out/cut.mp4').toString();console.log(s.includes('audio')?'HAS_AUDIO':'SILENT_OK')"
  EXPECT: SILENT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=6e3a1c8846e3ca18fffd4429f1f13f2ed159ff7c68df745e9023c84139fab4e1; exit=0; EXPECT=matched; output-sha256=6aae704ed4638a1eebc8e3da8375e5f707edf2df877cc7cef8d888e9ba9490eb; output-bytes=10; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/maange-7pc-brush-set; path=1d34a8076d9c/16 entries
- [x] G3: originals filed in Drive, every size matches the local file (manual)
  EVIDENCE: 10 of 10 uploads returned sizes equal to local ls -l; store.py printed FILED 10
- [x] G4: every tile of the frame sheet looked at, weak shots swapped (manual)
  EVIDENCE: sheet.jpg read, S02 and S09 strips read; no swaps, record had one take per shot
- [x] G5: review page published and checked dark (manual)
  EVIDENCE: artifact 56p4HZfrtdqywyC5YJK2R2; body rgb(17, 17, 17) with browser in light mode
- [x] G6: record status set ready (manual)
  EVIDENCE: store.py printed SAVED ... ready
- [x] G7: approved cut in "Grace Tiktok assets" as CURRENT, clips in its Originals, Grace told, record done (manual)
  EVIDENCE: Drive size 14134882 equals local; 10 clips listed in the moved folder; Telegram ok message 1636; store.py SAVED done, PHONE_ALERT alerted 1
- [x] G8: v2 opens on the bag drop from frame 0, passes autocut check, on the review page (manual)
  EVIDENCE: open.jpg frames show the bag dropping brushes from frame 0; check() returned no errors at 15.0 s; artifact version 1798719725-4b37
- [x] G9: MAANGE 30pc/22pc not affected; takes checked for the bag drop (manual)
  EVIDENCE: all 10 takes read as contact sheets; only S01 take1 has the bag drop
- [x] G10: approved v2 is CURRENT in Drive, v1 in Older versions, Grace and Ralph told, record done (manual)
  EVIDENCE: Drive size 14959229 equals local; folder lists CURRENT, Originals, Older versions (v1); both Telegram sends ok; store.py SAVED done
- [x] G11: v3 shows both bristle strokes, keeps the bag-drop opening, 17 s, passes check, on the review page (manual)
  EVIDENCE: end.jpg shows both strokes of S10; check() no errors at 17.0 s; artifact version 1798750669-5813; Grace answered (ok True)
- [x] G12: approved v3 is CURRENT in Drive, v2 in Older versions, Grace and Ralph told, record done (manual)
  EVIDENCE: Drive size 16886266 equals local; folder lists CURRENT, Originals, Older versions (v1, v2); both Telegram sends ok; store.py SAVED done
