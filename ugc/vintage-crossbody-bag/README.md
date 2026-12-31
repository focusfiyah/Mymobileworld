# Vintage PU Leather Crossbody Bag (Grace, Shot Cam quick cuts)

Status: done. V1 stays: Ralph approved it, and Grace chose to leave the video as is (msg 1676, 2026-12-31, relayed by the Telegram check) instead of adding a shoulder clip. In Drive "Grace Tiktok assets" / Vintage PU Leather Crossbody Bag (Grace) (13PvviBqN6izp5hbFuSE-v-SAoOl9-g12) as "CURRENT - Crossbody Bag V1.mp4", takes in Originals. Next: nothing. Cost: $0.

- Shot Cam id: vintage-casual-pu-leather-cros-9906-quick
- Review page: https://claude.ai/artifact/CKxvp1q4xX291b6GSvdoFd
- Originals (10, sizes checked): that product folder / Originals (189aSoi3D8pUug6pGp26Arvx3lqYTepJb) / 2026-12-31 quick cuts (17tvg2h52X8mh6xqw4o9jFf-cTeibkT18)
- Rebuild the cut: `store.py pull <id> TAKES`, `autocut.py LIST.json TAKES OUT`, then the grade:
  `ffmpeg -i OUT/cut.mp4 -vf "eq=gamma=1.12:saturation=0.98,colorbalance=rm=-0.025:bm=0.035:rh=-0.015:bh=0.02" -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart final.mp4`
- QC: CUT_OK 15.00 s 10 shots; graded file 15.00 s, no audio track, no black or frozen stretch; frames looked at (4 fps): same bag, person, outfit and room, ends on the bag moving in her hand. Sound check not run: silent video.
