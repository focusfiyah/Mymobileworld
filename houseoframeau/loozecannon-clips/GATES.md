# GATES: LoozeCannon clipping challenge (HofR), 2026-12-06

- [ ] G1: cut.py renders a 1080x1920 clip with the hook whole from frame 0
  CHECK: python3 cut.py /tmp/claude-0/s/718873700315/scratchpad/lc/src/7694942661513350414/video.mp4 20 38 "Gate test hook text" /tmp/g1.mp4 && ffprobe -v error -select_streams v -show_entries stream=width,height -of csv=p=0 /tmp/g1.mp4 && python3 ../../tools/hookcheck/hook_check.py /tmp/g1.mp4 --hook 60,380,960,300 --white
  EXPECT: 1080,1920[\s\S]*HOOK_OK
- [ ] G2: every clip in out/ passes the hook check (one HOOK_OK per clip, no HOOK_FAIL)
  CHECK: for f in out/*.mp4; do python3 ../../tools/hookcheck/hook_check.py "$f" --hook 60,380,960,300 --white | tail -1; done | sort | uniq -c
  EXPECT: ^\s*\d+ HOOK_OK\s*$
- [ ] G3: manual: every clip is a TikTok LIVE moment of @loozecannon1 (no KICK, BIGO or other platform branding), shows the "tap Go LIVE" CTA in its last 3 s, English, looked at on the frame sheet
- [ ] G4: manual: 3 clips a day on the review page before Ralph sees them; Drive only after his OK
- [ ] G5: manual: approved clips in Drive (HofR LoozeCannon folder) with a caption each; Ralph posts through the challenge's Create button
