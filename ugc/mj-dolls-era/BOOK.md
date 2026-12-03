# Production Book: MJ plush dolls "each doll in its era" (HofR V1), 2026-12-03

Sent to Ralph: https://claude.ai/artifact/GFjqYAj5JaruQrbwJrbheX (Round 8), 2026-12-03

## 1. Job
- Client / own content: House of Rameau (Ralph + Grace)  Product: 28 cm plush MJ dolls, 6 looks (listing https://www.tiktok.com/t/ZT95jgNhNWKRH-0ECEG/, Lume Trove)  Route: blank-face ref > Revana Seedance 2.0 Mini (refs mode) > real printed face pasted back free (ugc/_tests/mj-doll-revana, round 5 approved)
- Job folder: `ugc/mj-dolls-era/`  Target length: 23 s  Shots: 6 clips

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
| S1 | 0.0-3.4 | none | hook + 1982 | printed face pasted back | none | red cardigan doll on the record-player stand, real Pexels room |
| S2 | 3.4-6.6 | none | 1984 | pasted | none | navy sequin doll, red velvet curtain, real Pexels photo |
| S3 | 6.6-9.8 | none | 1987 | pasted | none | Bad doll, city street at night, AI room still |
| S4 | 9.8-13.0 | none | 1992 | pasted | none | Dangerous doll, concert stage, AI room still |
| S5 | 13.0-16.6 | none | 2000s | pasted x2 | none | black zip + white suit dolls together, studio, real Pixabay photo |
| S6 | 16.6-23.0 | none | Now / Get all six. It's in the orange cart. | pasted x6 | none | all six on a sage shelf, bright living room, real Pexels photo (riskiest) |
Outfit: each doll's own print, from the real sheets  Setting: one room per era (Ralph's exception)  Person details: n/a, no hands or people  Real product confirmed: printed flat face, black fabric back of head, long thin legs, mitten hands, wire skeleton (product_truth.json)

## 5. Order of work
Stop-motion test on S3 (Bad doll, our proven ref) first, $0.25, with the face paste. Pass = batch S1, S2, S4, S5, S6. Fail = smooth plush dance (A) with the same prompts minus the stop-motion lines.
Free fixes planned: face paste per pose (track.py + paste3.py, re-locked at each pose jump), mitten.py on drawn fingers, crop, retime, AI finish. Sound: 3 versions (era songs review-only; Big Michael from 2:15 all the way; silent).

## 6. Cost (one total)
| Item | Qty x unit | $ |
|---|---|---|
| Room stills (street, stage), Revana Nano Banana Pro | 2 x $0.04 | 0.08 |
| Clips S1-S5, Seedance 2.0 Mini 5 s 720p | 5 x $0.25 | 1.25 |
| Clip S6 group, 7 s | 1 x $0.35 | 0.35 |
| Likely redos (one single clip + the group), each asked first | $0.25 + $0.35 | 0.60 |
Total Revana: $1.68 planned + $0.60 redo room. ElevenLabs: 0. Free option: the 2 room stills from your Gemini app ($0).
Month so far (`python3 grace/spend.py`): $0.92 of $100 (Revana balance $9.58)

TOTAL: $2.28

**Approve?**

## 7. Questions (all of them, now)
1. Approve the plan and $2.28 (stop-motion test on S3 first)?
2. Room stills: Revana $0.08, or your Gemini app ($0)?
3. The white suit doll: keep it with the black zip doll under "2000s", or give it its own year?

## 8. Prompts (final, written with prompt-master; every reference named)
| Item | Model | Prompt file / text |
|---|---|---|
| S1-S6 clips, 2 room stills | revana seedance-2.0-mini / nano-banana-pro | shots.json (lint PROMPT_LINT_OK, marked checked 2026-12-03) |
