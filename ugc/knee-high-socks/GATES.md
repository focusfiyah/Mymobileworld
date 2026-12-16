# GATES: Knee-High Socks 4 Pairs V1 (edit of Grace's original)

- [x] G1: cut is 7-20 s
  CHECK: python3 -c "import subprocess;d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','out/KneeHigh_V1.mp4']));print('DUR_OK' if 7<=d<=20 else 'DUR_BAD')"
  EXPECT: DUR_OK
- [x] G2: 1080x1920 H.264 from the HD original
  CHECK: ffprobe -v error -select_streams v -show_entries stream=codec_name,width,height -of csv=p=0 out/KneeHigh_V1.mp4
  EXPECT: h264,1080,1920
- [x] G3: silent audio (Grace adds music)
  CHECK: bash -c "ffmpeg -v info -i out/KneeHigh_V1.mp4 -af volumedetect -f null - 2>&1 | grep max_volume"
  EXPECT: max_volume: -91
- [x] G4: no frozen frames
  CHECK: python3 qc_misc.py out/KneeHigh_V1.mp4
  EXPECT: FREEZES_NONE
- [x] G5: no on-screen text drawn
  CHECK: python3 qc_misc.py out/KneeHigh_V1.mp4
  EXPECT: NOTEXT_OK
- [x] G6: every feature shown (pattern, 4 colours, 3/4 length stretch, cuff lining, texture, stack) [manual: proof/cut_sheet.png]
- [x] G7: Drive CURRENT only after Ralph's OK on this cut [manual, pending]

EVIDENCE G6 2026-12-16: proof/cut_sheet.png: cream pattern, 4 colours, black+grey pattern, 3/4 stretch, cuff lining, texture, stack. Icon gone (qc_icon ICON_OK).
EVIDENCE G7 2026-12-16: Ralph said 'Yes, upload it to Drive'; Drive id 1deI2i7xd0I5RtqbMuCLUnddehsmkR9wP size 24466464 = local.
