# LoozeCannon clipping challenge (House of Rameau)

Status (2026-12-06 04:30 UTC): plan approved. Source = recordings of his TikTok LIVE (@loozecannon1, 1.8M followers;
he posts "8:30 PM EST" live times). Scheduled task "LoozeCannon LIVE check" (trig_013VFj9uB25m1b4EvjiJ2kgh) checks hourly
6pm-11pm ET, records 30 min when he is live, turns itself off after Dec 9. Next: first live recording -> 3 clips -> review page.
Cost: $0.

Challenge (Ralph's screenshot): Dec 2-9 2026, $15 per 1K "Go LIVE" link taps, up to $180 per video, $100K pool.
Guidelines (only 3): 1 show how fun going LIVE can be (his best LIVE moments), 2 direct viewers to tap the "Go LIVE" link,
3 English or Espanol. Needs 1,000 followers: HofR is the only account that qualifies (Ralph 2026-12-06).
Ralph's picks (tapped 2026-12-06): TikTok + record LIVEs, 3 clips a day, he posts each via the challenge's Create button
(the paid link attaches there; API posting has no field for it, not tested).

Sources tested 2026-12-06: his TikTok downloads 1080x1920 (yt-dlp); TikTok LIVE recording works (yt-dlp tiktok:live said
"not currently live"); YouTube replays blocked (bot check). His posts are mostly promos (KICK/BIGO streams, tickets): do not use.
Tool: `cut.py SRC START END "HOOK" OUT.mp4` (hook from frame 0, CTA "Your turn: tap Go LIVE" last 3 s, loudnorm -14).
