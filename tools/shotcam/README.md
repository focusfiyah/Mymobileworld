# Shot Cam

Our own filming app for Grace (iPhone) and Ralph (Android), inspired by Brooke Hall's IRIS. Open https://shotcam-azariah.netlify.app on the phone.

Status note (2026-12-26, first real use): direct upload and Freestyle published (6b3043255bd87674138100ee, SHOTCAM_LIVE_OK). Grace's first video (MantraBand bracelet, 8 clips) went from handover to first cut in its own session; not yet tried: sending from the app on her iPhone.

Status (2026-12-26): app, editor and stage notes built and live, $0. Freestyle live. Left: the pickup line in the hourly Telegram check (gate G8, only Ralph can add it, in that conversation), then one real product on Grace's iPhone, timed (gate G9; link and steps sent to her on Telegram 2026-12-26, message 1559, waiting on her). Plan: https://claude.ai/artifact/GEAzcFQRkMgtMn1fcC7ppz

## What it does
- Home: To film, Editing, Ready tabs. New video: paste the product link, pick a kind.
  - **Quick cuts**: silent, 7, 15 or 25 s with 6, 10 or 14 shots (Ralph 2026-12-30), music added in TikTok. Shots start and stop by themselves (4 s each). Videos made at 10 s before then stay 10 s. Freestyle with no sound has the same three lengths.
  - **I have my own script**: pasted, kept word for word, on camera or voiceover.
  - **Freestyle**: filmed any way they like, in the app or picked from the camera roll (up to 20), with their voice or silent; we make the best version of it.
  - **Tell me what to film**: Azariah writes the script and shots, the shots then appear in the app.
- "Review and send" uploads from the app itself in 4 MB pieces to the site's store (`/api/take`), resumes after a dropped signal, and only says Sent when the server has every byte. Nobody picks a folder (Ralph 2026-12-26, after the phone's share menu put Grace's first clips in her own Drive). `store.py pull` downloads them; they are filed in the shared Drive folder "Shot Cam takes" (1J4cLHJTbiW4OYZDLyyMdjqZ8rITEi2nU) / product / date and type, then `store.py filed` empties the store. Names: `<video id> S03 take2.mp4`. Sending costs well under 1 Netlify credit per video.
- "check Shot Cam" typed to Azariah picks up work right away. The hourly Telegram check picks up new requests and takes, one session per product: `INTAKE.md`.
- `autocut.py` makes the first cut and checks itself. `styles/` holds each person's settings and notes; add a line when they give a note on a cut.
- `store.py status` moves the video in the app and speaks the stage on Ralph's wrist.
- A finished video shows as a green "New" card and the app opens on Ready until it is watched (Ralph 2026-12-26, after Grace saw nothing). It counts as ready only when it has a link she can open. "Turn on" registers the phone for alerts (`/api/alerts`, `site/sw.js`); `store.py status` then sends each alert once (`/api/nudge`). On iPhone alerts work only from the Home Screen icon. Signing keys: store key `vapid`, made by `store.py alertkey`; making new ones would switch off every phone.
- Saved products (Ralph 2026-12-27: no typing a product twice): New video lists every product used on that phone; a tap fills in link, name and "must show" notes. The script starts empty because it is a different video. Kept on the phone, filled from its saved videos.
- Review before sending (Grace, 2026-12-27): "Review and send" plays every clip back to back in filming order; tap one to play it, film it again (the old take goes only once the new one is kept) or delete it. Nothing uploads before Send.
- False starts (walking stick, 2026-12-27): the transcriber skips a line she restarts when it hears the whole file, so `autocut.py` hears each stretch of the chosen take on its own, keeps the last full try of every part, prints what it left out, and fails on extra words or a stray sound under 0.35 s (a double "because" reached Ralph in V1). Pauses are measured 16 dB under her voice and stay under about 0.2 s (Ralph 2026-12-27: "the editing needs to be tight"). Freestyle only warns (`check: maybe a false start`). Zoom between cuts is off (`punch` 1.0): it cropped the top of the cane.
- Scripts tab (Ralph 2026-12-27: "saves the scripts with the corresponding video and product ... so she doesn't have to start from scratch"): every video this phone knows keeps its product, script and shots there. Film it again makes a new video (`from` = the first one, `redo` = the shots picked, `change` = what is different); the first video is never touched. Change the words opens a new video with the script filled in. `store.py refilm` joins a part refilm with the first video's clips.
- New video always opens blank, and a new link clears the last name (Grace's iPhone, 2026-12-29: the old name stayed, and at exactly 80 characters the box's `maxlength` ignored every key, so it looked locked). No `maxlength` on boxes the app fills in; the name is cut to 80 on save.
- Delete (Ralph 2026-12-30: Grace put in a wrong link and could not remove it): a bin on every video and saved product, Delete this video inside a video, an X on the link box; one confirm each. The clips on that phone go; the saved record is only hidden (`deleted_at`, `/api/list` answers 410), because anyone with the link could call it. `store.py restore <id>` brings it back.
- Edit details and Product brief (Ralph 2026-12-30: Grace forgot the brief and had no way to add it): inside a video until it is done; changes link, name, brief and must-show, never the script, shots or clips. `/api/edit` keeps the last 5 versions in `before`; if a session already has the video, `store.py inbox` shows it again once with `edited`. The brief is pasted text only.
- Play in the last look (Ralph 2026-12-30: on Grace's iPhone, play did nothing): the player was locked while clips were sending, and any refusal was hidden. Now it plays during sending (only delete and film again are locked), plays from a copy in memory without `#t=`, retries once, then says so. `store.py played <id>` shows whether it played on the phone. No iPhone here: the report from her phone is the proof.

## Files
`site/` page, `functions/` + `lib/core.mjs` API, saved videos in Netlify Blobs (`store.py`), `deploy.sh` publishes (15 of 300 monthly credits, so only when the app changes; log it in `../websites/README.md`). `dev_server.mjs` runs it all locally.

## Check
`test_app.py` APP_TEST_OK, `test_shotcam.py` SHOTCAM_TEST_OK, `check_live.py` SHOTCAM_LIVE_OK, `test_store.py` STORE_TEST_OK, `test_alerts.py` ALERTS_TEST_OK, `test_products.py` PRODUCTS_TEST_OK, `test_review.py` REVIEW_TEST_OK, `test_tries.py` TRIES_TEST_OK, `test_scripts.py` SCRIPTS_TEST_OK, `test_newproduct.py` NEWPRODUCT_TEST_OK, `test_delete.py` DELETE_TEST_OK, `test_edit.py` EDIT_TEST_OK, `test_play.py` PLAY_TEST_OK, `test_lengths.py` LENGTHS_TEST_OK, `autocut.py` CUT_OK on real takes.

## Decisions
- Page camera (red button) for most shots; Phone camera button for hero close-ups (Ralph 2026-11-11). Measured on his OnePlus: page 1080x1920 28.8 fps 11.6 Mbit/s, phone camera 29.6 fps 17.5 Mbit/s.
- Full-quality takes go to Drive, never Telegram (464x848).
- Link in the app, not sent separately; own-script option; one final test instead of separate ones; first Netlify account (focusfiyah); spoken wrist note at each stage (Ralph 2026-12-26).
- The Netlify badge cannot be turned off on the free plan: every screen keeps a 68 px strip clear.
- iPhone HDR footage is tone mapped, or it looks pale.
