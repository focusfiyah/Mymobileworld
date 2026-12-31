# GATES: Retro Underarm Bag quick cut

- [x] G1: cut is 1080x1920, 7 s, no audio
  CHECK: ffprobe -v error -show_entries stream=codec_type,width,height -show_entries format=duration -of csv=p=0 /tmp/claude-0/s/964360853135/scratchpad/bag/OUT/cut.mp4 | tr '\n' ' '
  EXPECT: /^video,1080,1920 7\.0/
  EVIDENCE: automatic-evidence=v1; definition-sha256=ec6e22b2798e1b38f0e746b50e7225b5cf5705b75e58855a4e02d48258ab705a; exit=0; EXPECT=matched; output-sha256=02b319469b3814b731e5cbf757d2e9eb6b0eec3874854e28748db93dc319e555; output-bytes=25; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/retro-underarm-bag; path=56d24e4341f4/16 entries
- [x] G2: no black or frozen stretch
  CHECK: test $(ffmpeg -i /tmp/claude-0/s/964360853135/scratchpad/bag/OUT/cut.mp4 -vf blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-60dB:d=0.5 -an -f null - 2>&1 | grep -cE "black_start|freeze_start") -eq 0 && echo CLEAN
  EXPECT: CLEAN
  EVIDENCE: automatic-evidence=v1; definition-sha256=edcd3afd2c7fb55d5c9227e0a747f6b9f6067b899d276d0dbaf138aecd0b90b8; exit=0; EXPECT=matched; output-sha256=0b98843240a0b1a2384483206c02be8968dd809eb73838820be24cb7d6d6aeb9; output-bytes=6; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/retro-underarm-bag; path=56d24e4341f4/16 entries
- [x] G3: all 6 originals are in Drive with matching sizes and the record is filed
  EVIDENCE: 6 uploads, sizes equal the local files; store.py FILED 6
- [x] G4: every frame of the final cut looked at (15 fps strip)
  EVIDENCE: every.jpg 15 fps strip read: same person, room, product in every shot
- [x] G5: review page published, dark, and the app shows ready
  EVIDENCE: https://claude.ai/artifact/K5E4LRYMkWcXUx8knx8ELJ ; light-mode render BG rgb(17,17,17); SAVED ready
