# Weekly content batch (Ralph's own: @azariah2244 / Instagram)
Audience (Ralph 2026-11-16, tapped "Sellers first, 70/30"): from week 2, about 70% of posts for TikTok Shop affiliates and online sellers (their problems, product videos), about 30% broader AI-for-creators tips that still lead to the AI Product Video Kit. Scripts start from the affiliate research (Dayone-ai research/audience-tiktok-affiliates-2026-11-16/REPORT.md).

Status: 2026-11-25: week 3 R1-R3 + part 2s P1-P3 all approved, in Drive (https://drive.google.com/drive/folders/1cs_dS-3GXQbl6ZeDfl4n-8QxkAN4zHDR) and scheduled 7 PM ET: R1 11-24 (live), P1 11-25, R2 11-26, P2 11-27, R3 11-28, P3 11-29 (week3/post/log.md, week3p2/post/log.md). Cost: 13+13 Flow clips + 1 redo, ~1,970 ElevenLabs credits. Next: week 4 you-decide scripts from the IG growth session.

Ralph 2026-11-15: 2 AI twin videos a week, all 3 formats as one weekly batch, first batch mixes kit promos + AI tips. Twin style B (cinematic cards + pop-out words + subtitles) for combined and singles.

Steps per week (WEEK = folder, e.g. week1):
1. Write WEEK/scripts.json (twin shots with room query + angle; faceless lines with bg query + card; carousel slides). Humanizer voice, grade <= 6, no price, CTA "DM me KIT" for kit pieces.
2. `python3 checks.py scripts WEEK` -> SCRIPTS_OK (no 6-word run or close hook vs Grace's private material).
3. Twin: `python3 batch.py rooms WEEK` -> look at contact sheets, pick rooms with no people and no brand text (inpaint logos), write WEEK/rooms/picks.json -> `python3 batch.py kit WEEK` -> KITS_OK. Ralph makes the clips in Flow; then finish with ralph/twin-shorts (ElevenLabs STS to his clone, edit.py --plan, motion2 cards, ai_finish).
4. Faceless: `python3 batch.py bg WEEK` -> pick videos (WEEK/bg/picks.json, download) -> `faceless.py vo` (cbx venv) -> `faceless.py render` (musetalk venv) -> HOOK_OK + FACELESS_OK.
5. Carousels: `carousel.py WEEK` (musetalk venv) -> CAROUSELS_OK.
6. One review page per week; post only on Ralph's OK (TikTok via Zernio).
Media stays out of git (Drive via tools/media).

## Week 3 on: format change (Ralph 2026-11-22, tapped "Twin + you-decide stories", from the IG growth session session_01Y1Pt3p5PxcufXxpzcjg8Ee)
From week 3, the @realgoodhustles reels are AI-twin "you decide" stories. Each one shows a real money spot in an AI side hustle (mostly AI product videos for TikTok Shop) and asks "comment A or B". The next reel shows what happened and leads to the kit. Same audience and the same 70/30 sellers plan; only the format changes. Scripts: the daily task "RGH IG growth: daily" writes 3 every Monday in JOB/remakes/ (Dayone-ai products/ai-on-autopilot/research/ig-growth-2026-11-22/). Use those, or our own in the same format. Rule: Dayone-ai rules/rgh-posts.md. Why: choice stories got a median of 143 views and 20 s watch; twin tip reels got 4-21 views and about 2 s watch.

## TikTok captions and comments (Ralph 2026-11-24, tapped "Say \"comment CHECK\"", "Reply with the link", "Delete them")
- @azariah2244 has no TikTok bio link (TikTok allows one only at 1,000 followers; 717 on 2026-11-24). TikTok captions end with a comment keyword ("comment CHECK"), never "link in bio"; Instagram and Facebook keep "link in bio".
- CHECK replies (each on Ralph's OK): "Here you go 🔍 Free 7-point check: dayoneai.gumroad.com/l/flagcheck (copy it into your browser). Pause on 3 frames before you post!" via Zernio `POST /inbox/comments/{videoId}` (accountId, commentId, message).
- Scam spam ("@GEORGE_AGENCY :Help", fake account-recovery tags): TikTok refuses deleting other people's comments (40002 "comment_id is invalid"), so hide them: `POST /inbox/comments/{videoId}/{commentId}/hide` {accountId} -> hidden true. 2026-11-24: W2 T1 had 24 comments, 2 real CHECKs (replied), 22 spam (hidden).
- Instagram captions (Ralph 2026-11-25, via the IG growth session): Instagram auto-DMs the free flag-check link to anyone who comments FLAG, so every Instagram caption from week 3 on ends "Comment FLAG for the free check" (replaces "link in bio"). The spoken "DM me KIT" stays; TikTok "kit" DMs on @azariah2244 get the kit link automatically. Rule: Dayone-ai rules/rgh-posts.md.
- Facebook (Ralph 2026-11-25: "Make more twin videos for Facebook after we see what the numbers look like. Not now"): after week 3 (R1-R3 + P1-P3) has run, compare their Facebook views (and whether the part 2s hold R1-R3 viewers), then propose more twin videos for Facebook with those numbers. No new twin batch for Facebook before that.
- Instagram phone-post test (Ralph 2026-11-29, tapped "You post next 2 from phone"): the next 2 twin reels for Instagram (W3 P3 = test 1, then the next one = test 2) are NOT posted by API or scheduled task. Send Ralph on Telegram (chat 7628331161) the video (under 50 MB: re-encode with crf 21, maxrate 14M), then the Instagram caption alone in a <pre> block, with "Post this in the Instagram app (original audio, Share to feed on), at the same time as TikTok." TikTok (Zernio) and Facebook unchanged. After both, send the post times to the RGH IG growth session (session_01Y1Pt3p5PxcufXxpzcjg8Ee) for the view comparison.
