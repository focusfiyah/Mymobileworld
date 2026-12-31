# Vintage PU Leather Crossbody Bag (Grace, Shot Cam quick cuts)

Status: waiting on Grace (2026-12-31): she asked (msg 1673) to add a clip of her putting the bag over her shoulder, turned to the side; none of the 10 takes shows it, asked her to upload it to Originals; on Ralph's "Ask Grace" also asked her (msg 1675) to choose: send the clip or keep V1. If clip: add it, keep every clip, review page, Ralph OKs before it replaces CURRENT (V1, approved, in Drive 13PvviBqN6izp5hbFuSE-v-SAoOl9-g12). Cost: $0.

- Shot Cam id: vintage-casual-pu-leather-cros-9906-quick
- Review page: https://claude.ai/artifact/CKxvp1q4xX291b6GSvdoFd
- Originals (10, sizes checked): that product folder / Originals (189aSoi3D8pUug6pGp26Arvx3lqYTepJb) / 2026-12-31 quick cuts (17tvg2h52X8mh6xqw4o9jFf-cTeibkT18)
- Rebuild the cut: `store.py pull <id> TAKES`, `autocut.py LIST.json TAKES OUT`, then the grade:
  `ffmpeg -i OUT/cut.mp4 -vf "eq=gamma=1.12:saturation=0.98,colorbalance=rm=-0.025:bm=0.035:rh=-0.015:bh=0.02" -an -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -movflags +faststart final.mp4`
- QC: CUT_OK 15.00 s 10 shots; graded file 15.00 s, no audio track, no black or frozen stretch; frames looked at (4 fps): same bag, person, outfit and room, ends on the bag moving in her hand. Sound check not run: silent video.
