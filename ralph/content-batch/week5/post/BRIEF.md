# Week 5 posting brief (R7, R8, R9)

Ralph 2026-12-13 tapped "Approve all 3 (Recommended)" and "Same slots as week 4 (Recommended)":
TikTok @azariah2244 (CHECK captions), Instagram @realgoodhustles + Facebook RG Hustles (FLAG captions),
one video every other day at 7 PM ET, separate posting session, live alert on Telegram + phone push, $0.

| Piece | When (America/New_York) | Drive file id (final, AI finish done) | Size (bytes) |
|---|---|---|---|
| R7 "$300 a day?" | Mon 2026-12-14 19:00 | 1yASItsW2K9GF8Cn2SvvjTNca0lOx4TOC | 76686917 |
| R8 "Five photos or one video?" | Wed 2026-12-16 19:00 | 1K7gVQZS2F4iFbMUkExvKp6z9NtjgZrTR | 63764229 |
| R9 "$0 and one tool" | Fri 2026-12-18 19:00 | 1P_TC-9OXKEhqV9sg7z_-JqZ7yMlWscfE | 86792611 |

Drive folder: https://drive.google.com/drive/folders/1coECDx8CNS6MRrTZfS67cTyqqVbsgBko
Captions: `captions.json` here (`tt` = TikTok, `meta` = Instagram + Facebook), used word for word.

## Steps (same methods as week 4: `../../week4/post/`)
1. Test each route with one small real request first (Zernio GET, Facebook page read, Instagram account read, Telegram getMe, a 1-minute send_later wake). Report any that fail; do not guess.
2. Download each final from Drive (Composio GOOGLEDRIVE_DOWNLOAD_FILE, account googledrive_lin-ernst); check the size matches the table.
3. TikTok: schedule all 3 with Zernio (copy `../../week4/post/zernio_sched.py`: W5 names, WHEN above, `video_made_with_ai: True`); save ids in `ids.json`.
4. Facebook RG Hustles: schedule all 3 for the same times (week 4 method), save ids.
5. Instagram: post at each time with the method used for week 4 R5/R6 (timer at 18:59 ET; these timers are part of the schedule Ralph OK'd).
6. About 10 minutes after each post time, check every platform for real (Zernio GET /posts/{id}; Facebook GET /<id>?fields=status,permalink_url; Instagram media list) and send Ralph ONE Telegram message (chat 7628331161) with each live link; "done" and ✅ only for what is live, anything not live named with what failed. Plus one phone push.
7. Log every step in `log.md` here, commit and push to main. End each turn with one `RESULT:` line.

No paid calls. Nothing outside this table gets posted.
