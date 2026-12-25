# Weekly: Mon 2026-11-30 to Sun 12-06 (week 49)

## Grace and products
- **Ahead of the Game (Grace's seasonal planner app):** grew from the 10-Product Focus System (Dec 1) to a 7-Product Focus with 3/2/1/1 slots plus GMV (Dec 5), with Copy/Paste my data to move your data between the Home Screen app and the browser. Built from Grace's messages 960, 1055-1056, 1061-1062, 1068.
- **AI twin product videos (you as host):** Tiger Eye Necklace done, media in Drive (round 3: frame-exact trims fixed lip drift, per-frame zoom, VAD pause trimming, B6 L-cut). Sleep Earbuds round 2: new A1_v2 and B1_v2, both cuts TWIN_OK, plus your 4 phone shots and black earbud set in the product truth.
- **Revana (new route):** tested against Kie stills (LGXNDS refs) and clips; Mini passed, Wan failed twice (2 of 2). Saved as the default route for stills and clips on Dec 1 (your call).

## New rules (all saved to both repos and the live doc)
- **Laptop work:** the phone runs the workshop, the laptop builds, Drive carries it; one laptop session per subject; the laptop session reports done itself with send_message; one trust card per laptop job (the Laptop hub was dropped, it cannot relay); the laptop talks at every step; Claude saves all Blender work on the laptop.
- **AI twin:** every kit, clip and cut passes `tools/twin/twin_check.py` (face matched to your photos); a face lock in every twin prompt; keep the grey at the chin by default (no grey only on a job where you say so); twin videos end with a comment + follow ask; weather outside and story characters + action rules.
- **TAAFT free video** works alongside Flow for face shots, hard shots and low credits.
- Shorts get their own 9:16 cover (`produce.py --cover`, `yt.py` sets it).

## Day One AI
- Published: Notion Notetaker, Synthesia review, Synthesia Syren update (3-min cap is free plan only), Qwen 4 35B, ElevenLabs Flows. Seed Audio 1.5 uploaded private (voiced, video + Short). Silent drafts: Amazon Ergo, FLUX 3.1 on Higgsfield.
- RGH Instagram routine ran daily (new targets added Dec 2 and Dec 6); R4 phone test numbers logged Dec 5.

## Skills acquired (★ = new this week)
| Skill | What it does |
|---|---|
| ★ blender-* (28) | Blender 3D scenes and rigs, saved on the laptop |
| ★ reanimate | rebuild a motion from a reference frame by frame |
| ★ motion-design | timing, easing and choreography rules |
| ★ mg-styles | 15 motion-graphics looks with director prompts |
| ★ X-article skills | added from your X articles (claude-skills 8a43a87) |
| updated | thumbnail-looks (repeat_window), Openverse in free-assets |

## Skill-use check (your 2026-11-14 rule)
Job READMEs and gates on main name: earshot 7, transcribe 6, and 0 for markitdown (a Read hook enforces it), ffmpeg-skill, gauntlet-review, reference-breakdown, reanimate, motion-design and mg-styles. The count did not move since last week, so the new twin jobs (Tiger Eye, Sleep Earbuds) logged their sound check in their QC proofs rather than their READMEs; treat this as a rough floor.

## Gotchas
- `requests` is missing in fresh containers: `pip install --break-system-packages requests` before `handoff/live_rules.py`.
- The Drive connector can't trash docs Composio created, so old "Ralph standing rules (live)" copies stay (newest wins).

## Next
- Reviews: Sleep Earbuds round 2 cuts, Tiger Eye final.
- Emails to you stay paused; phone push only. Three scheduled task prompts still say "push + email" (spam hide, Diaspo reminders): their sessions follow the new rule.
- December Kie cap is $100: run `python3 grace/spend.py` before each plan.
