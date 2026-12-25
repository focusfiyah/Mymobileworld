# LoozeCannon clipping challenge (House of Rameau)

Status (2026-12-07 04:45 UTC): round 1 (lc1-3) + round 2 (lc4_panic, lc5_helmet, lc6_top5, from his 2nd LIVE that night,
3-person grid, cut with --grid) on review
https://claude.ai/artifact/6p2HP5BJKi2oUPRUK1qiaD, waiting on Ralph's OK; then Drive + he posts via Create. Cost $0.
Recording lesson: ffmpeg -c copy into .ts dropped the stream's new SPS when it changed at ~293 s (picture smeared for the
rest, audio fine): record to .flv (or re-encode) next time. Round 2 recorded to .flv: all 1800 s clean. Logged-out viewers get cut at 60 s: use -reconnect flags.
Scheduled task "LoozeCannon LIVE check" (trig_013VFj9uB25m1b4EvjiJ2kgh) hourly 6-11pm ET, off after Dec 9.

Challenge (Ralph's screenshot): Dec 2-9 2026, $15 per 1K "Go LIVE" link taps, up to $180 per video, $100K pool.
Guidelines (only 3): 1 show how fun going LIVE can be (his best LIVE moments), 2 direct viewers to tap the "Go LIVE" link,
3 English or Espanol. Needs 1,000 followers: HofR is the only account that qualifies (Ralph 2026-12-06).
Ralph's picks (tapped 2026-12-06): TikTok + record LIVEs, 3 clips a day, he posts each via the challenge's Create button
(the paid link attaches there; API posting has no field for it, not tested).

Sources tested 2026-12-06: his TikTok downloads 1080x1920 (yt-dlp); TikTok LIVE recording works (yt-dlp tiktok:live said
"not currently live"); YouTube replays blocked (bot check). His posts are mostly promos (KICK/BIGO streams, tickets): do not use.
Tool: `cut.py SRC START END "HOOK" OUT.mp4` (hook from frame 0, CTA "Your turn: tap Go LIVE" last 3 s, loudnorm -14).
