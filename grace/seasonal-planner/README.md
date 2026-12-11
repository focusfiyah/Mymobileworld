# TikTok Shop seasonal planner (Grace idea, 2026-11-29)

Status (2026-12-11): DONE. Live app https://ahead-of-the-game.netlify.app (backup Netlify, deploy #12) with Holiday countdown + 7-Product Focus (3 proven/2 seasonal/1 trending/1 new test, GMV in Results) + Copy/Paste my data between Safari and the Home Screen app. Grace confirmed 2026-12-11 (group msg 1183): "the seasonal planner works on my Home Screen now". site/ is the source (make_site.py is the old one-time converter; do not rerun it). Tests: test_site.js, test_focus.js, test_move.js. Open only if asked: real cross-device sync (needs a server), the sellable product plan, moving to the primary Netlify.
Older status: free countdown sheet done and in Drive (https://drive.google.com/drive/folders/1lT3eJl2VYLkBFysWSSvaoiky9VwySoD0); Grace answered on Telegram; selling it as a product waits on Ralph's OK. Cost $0.

- `build.py` -> countdown.xlsx (uploaded to Drive as a Google Sheet). `check_dates.py` -> DATES_OK vs Nager.Date.
- Brain note: Brain/Jobs/TikTok Shop seasonal planner.md
