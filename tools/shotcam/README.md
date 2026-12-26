# Shot Cam

Our own filming app for Grace (iPhone) and Ralph (Android), inspired by Brooke Hall's IRIS. Open https://shotcam-azariah.netlify.app on the phone.

Status note (2026-12-26, first real use): Grace's 8 bracelet clips (i-love-you-to-the-moon-and-bac-6625-quick) went to a folder in her own Drive, because the phone's share menu picks the folder and the app cannot see which. Fixed, tested, not published: a Send again button, and takes can only be deleted from the phone once the edit has started.

Status (2026-12-26): app, editor and stage notes built and live, $0. Freestyle is built and tested but not published yet (held for Ralph's changes, one publish for all). Left: that publish, the pickup line in the hourly Telegram check (gate G8, only Ralph can add it, in that conversation), then one real product on Grace's iPhone, timed (gate G9; link and steps sent to her on Telegram 2026-12-26, message 1559, waiting on her). Plan: https://claude.ai/artifact/GEAzcFQRkMgtMn1fcC7ppz

## What it does
- Home: To film, Editing, Ready tabs. New video: paste the product link, pick a kind.
  - **Quick cuts**: silent, 7 or 10 s, music added in TikTok. Shots start and stop by themselves (4 s each).
  - **I have my own script**: pasted, kept word for word, on camera or voiceover.
  - **Freestyle**: filmed any way they like, in the app or picked from the camera roll (up to 20), with their voice or silent; we make the best version of it.
  - **Tell me what to film**: Azariah writes the script and shots, the shots then appear in the app.
- Takes go to Drive folder "Shot Cam takes" (1J4cLHJTbiW4OYZDLyyMdjqZ8rITEi2nU, anyone with the link can edit) as `<video id> S03 take2.mp4`; the id carries the product, so any folder works.
- "check Shot Cam" typed to Azariah picks up work right away. The hourly Telegram check picks up new requests and takes, one session per product: `INTAKE.md`.
- `autocut.py` makes the first cut and checks itself. `styles/` holds each person's settings and notes; add a line when they give a note on a cut.
- `store.py status` moves the video in the app and speaks the stage on Ralph's wrist.

## Files
`site/` page, `functions/` + `lib/core.mjs` API, saved videos in Netlify Blobs (`store.py`), `deploy.sh` publishes (15 of 300 monthly credits, so only when the app changes; log it in `../websites/README.md`). `dev_server.mjs` runs it all locally.

## Check
`test_app.py` APP_TEST_OK, `test_shotcam.py` SHOTCAM_TEST_OK, `check_live.py` SHOTCAM_LIVE_OK, `test_store.py` STORE_TEST_OK, `autocut.py` CUT_OK on real takes.

## Decisions
- Page camera (red button) for most shots; Phone camera button for hero close-ups (Ralph 2026-11-11). Measured on his OnePlus: page 1080x1920 28.8 fps 11.6 Mbit/s, phone camera 29.6 fps 17.5 Mbit/s.
- Full-quality takes go to Drive, never Telegram (464x848).
- Link in the app, not sent separately; own-script option; one final test instead of separate ones; first Netlify account (focusfiyah); spoken wrist note at each stage (Ralph 2026-12-26).
- The Netlify badge cannot be turned off on the free plan: every screen keeps a 68 px strip clear.
- iPhone HDR footage is tone mapped, or it looks pale.
