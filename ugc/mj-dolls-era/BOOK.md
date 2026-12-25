# Production Book: MJ plush dolls "each doll in its era" (HofR V1), 2026-12-03

Sent to Ralph: https://claude.ai/artifact/GFjqYAj5JaruQrbwJrbheX (Round 8), 2026-12-03

## 1. Job
- Client / own content: House of Rameau (Ralph + Grace)  Product: 28 cm plush MJ dolls, 6 looks (listing https://www.tiktok.com/t/ZT95jgNhNWKRH-0ECEG/, Lume Trove)  Route: blank-face ref > Revana Seedance 2.0 Mini (refs mode) > real printed face pasted back free (ugc/_tests/mj-doll-revana, round 5 approved)
- Job folder: `ugc/mj-dolls-era/`  Target length: 26 s  Shots: 7 clips

Product open: product-first (the dolls are the result, on screen from frame 0)
Product screen: lane gift (out of Grace's 3 lanes; HofR) | pain step 1 nice to have (flagged) | belief high | friction low (free shipping, shop 4.9) | 32 sold on this listing, category top 6,466 | under $20 | commission not shown | busy niche, last-60-day videos 16.1M/4.4M/3.9M | demo | trust = product | features: six looks, bendable wire, 6-pc set; flag: celebrity likeness, so no "official" claim
Remake of: n/a (new concept, Ralph's idea)
VO music test: n/a (no voiceover)

## 2. Gate result (`python3 grace/gate.py ugc/mj-dolls-era` = GATE OK, 2026-12-03)
| Proof | File | Result |
|---|---|---|
| Playbook rules read | research/playbook_notes.md | OK |
| Coach research (tag/shop/discover + video x3) | research/coach_research.md (coach tag empty, camofox read 30 videos) | OK |
| Daily viral board | research/viral/viral-2026-12-03.json (camofox, coach empty) | OK |
| Product facts (source) | research/product_facts.md, product_truth.json | OK |
| Hooks modeled on named winners | research/hooks.md (H055 picked) | OK |
| Humanizer | research/humanizer_report.md | OK |
| Readability (grade) | research/readability_v1.txt, grade 2.0 | OK |
| Banned-phrase check | gate | OK |

## 3. Script (on-screen text only, no voiceover)
"I already know exactly who would love this" (H055 word for word, frame 0, held 3.4 s) / years 1982, 1984, 1987, 1992, 2000s, Now / "Get all six. It's in the orange cart."
Source of each line: research/line_sources.md

## 4. Shot list (all hand-free; every shot moves: stop-motion pose to pose)
| # | Window (s) | VO words | On screen | Face? | VO or lip sync | Prompt notes |
|---|---|---|---|---|---|---|
| S1 | 0.0-3.4 | none | hook + 1982 | printed face pasted back | none | red cardigan + plaid shirt, on the record-player stand, real Pexels room |
| S2 | 3.4-6.6 | none | 1984 | pasted | none | navy sequin military jacket, red velvet curtain, real Pexels |
| S3 | 6.6-9.8 | none | 1987 | pasted | none | Bad doll, city street at night, room still from Ralph's Gemini app |
| S4 | 9.8-13.0 | none | 1988 | pasted | none | all-white doll (Smooth Criminal / Moonwalker year, Ralph 2026-12-03), 1930s golden club hall, real Pixabay pb_398845 |
| S5 | 13.0-16.2 | none | 1992 | pasted | none | Dangerous doll, concert stage, room still from Ralph's Gemini app |
| S6 | 16.2-19.4 | none | 2000s | pasted | none | black zip jacket + jeans, photo studio, real Pixabay |
| S7 | 19.4-25.8 | none | Now / Get all six. It's in the orange cart. | pasted x6 | none | all six on a sage shelf, bright living room, real Pexels (riskiest) |
Outfit: each doll's own print, from the real sheets  Setting: one room per era (Ralph's exception)  Person details: n/a, no hands or people  Real product confirmed: printed flat face, black fabric back of head, long thin legs, mitten hands, wire skeleton (product_truth.json)

## 5. Order of work
Stop-motion test on S3 (Bad doll, our proven ref) first, $0.25, once Ralph's Gemini street still is back, with the face paste. Pass = batch S1, S2, S4, S5, S6. Fail = smooth plush dance (A) with the same prompts minus the stop-motion lines.
Free fixes planned: face paste per pose (track.py + paste3.py, re-locked at each pose jump), mitten.py on drawn fingers, crop, retime, AI finish. Sound: 3 versions (era songs review-only; Big Michael from 2:15 all the way; silent).

## 6. Cost (one total)
| Item | Qty x unit | $ |
|---|---|---|
| Room stills (street, stage) from Ralph's Gemini app | 2 x $0 | 0.00 |
| Clips S1-S6, Seedance 2.0 Mini 5 s 720p | 6 x $0.25 | 1.50 |
| Clip S7 group, 7 s | 1 x $0.35 | 0.35 |
| Room for one likely redo (the group $0.35, or one single $0.25), asked first | | 0.43 |
Total Revana: $1.85 planned + $0.43 redo room. ElevenLabs: 0.
Month so far (`python3 grace/spend.py`): $0.92 of $100 (Revana balance $9.58)

TOTAL: $2.28

Ralph's answers 2026-12-03: "Approve $2.28"; rooms "My Gemini app, $0"; white doll "1988: Wore the white suit and fedora in the "Smooth Criminal" short film and Moonwalker..." (own shot, paid from the $0.08 saved and the redo room, total unchanged).

## 7. Questions (all of them, now)
1. Answered 2026-12-03 (see section 6).

## 8. Prompts (final, written with prompt-master; every reference named)
| Item | Model | Prompt file / text |
|---|---|---|
| S1-S7 clips; S3/S5 room stills via Ralph's Gemini app | revana seedance-2.0-mini / Gemini app | shots.json (lint PROMPT_LINT_OK, marked checked 2026-12-03) |
