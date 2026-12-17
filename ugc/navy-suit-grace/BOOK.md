# Production Book / plan message: Navy 3-piece suit, Grace V1 (faceless re-edit)

Saved as BOOK.md (`python3 grace/gate.py ugc/navy-suit-grace --book-init`). His OK is recorded with `--approve-book "<his words>"`; no paid call runs before it.

Sent to Ralph: https://claude.ai/artifact/PSxXhCB4qdekHcgRFWjCa1 (review page v1, 2026-12-17)

## 1. Job
- Client / own content: Grace (her TikTok account)  Product: Men's 3-piece bundled suit set, Navy (TikTok Shop 1730359267029914514)  Route: re-edit of the approved suit-twin footage (ralph/suit-twin/clips), faceless crops, Grace VO (ElevenLabs), cut builder copied from ralph/suit-twin/cut/build.py
- Job folder: `ugc/navy-suit-grace/`  Target length: about 20 s  Shots: 8 (5 source clips, S6 dropped)

Product open: product-first (a suit is a visible result: the set is on screen from frame 0)
Product screen: 4.4 stars, 1.1K reviews, 7.8K sold, free shipping, price band under $100 (never said), pain step 2 (event coming, old suit), lane gift: OUT of Grace's three core lanes (flag to Ralph)
Remake of: n/a (a Grace version of Ralph's approved twin video, not a Grace winner; every shot re-cropped faceless, new order, new grade, new music, new script and voice)
VO music test: free second render with no music under the voice next to the music mix ($0), result logged in PLAYBOOK results and the job README

## 2. Gate result (`python3 grace/gate.py ugc/navy-suit-grace` -> GATE OK, 2026-12-17)
| Proof | File | Result |
|---|---|---|
| Playbook rules read | research/playbook_notes.md | OK |
| Coach research (tag/shop/discover + video x3) | research/coach_research.md, tag_ranked.txt (coach blocked; camofox read #menssuit + #husbandoutfit, 38 videos; 5 pulled with video) | OK |
| Daily viral board | research/viral/viral-2026-12-17.json (camofox #tiktokshopfashion, 25 videos) | OK |
| Product facts (source) | research/product_facts.md, product_truth.json | OK |
| Hooks modeled on named winners | research/hooks.md (H077 used, H132, H056) | OK |
| Humanizer | research/humanizer_report.md | OK |
| Readability (grade) | research/readability_v1.txt: grade 1.8 | OK |
| Banned-phrase check | gate.py | OK |
| Audience, research, creator pathway, line audit | audience.md, RESEARCH.md, creator_pathway.md (#31 The Old Way Callout), line_audit.md | OK |

## 3. Script (final, Humanized), 346 characters
Maybe the problem is not your husband.
It's that same old suit he wears to every party.
So I got him this three-piece set.
Vest and tie for dinner. Jacket and jeans on Friday.
Now he's the best-dressed man in every room, and I'm a little jealous.
New Year's Eve is two weeks away.
It comes in ten colors, so get him two.
It's in the orange cart.
Source of each line: research/line_sources.md (hook H077 word for word, blank filled; pain from voc.md; brag per PLAYBOOK §1; urgency = 2026-12-31; ten colors from the listing).

## 4. Shot list (all faceless crops below the chin, checked: no face, mouth or beard in any frame)
| # | Window (s) | VO words | On screen | Face? | VO or lip sync | Prompt notes |
|---|---|---|---|---|---|---|
| 1 | 0-2 | Maybe the problem is not your husband. | S2a: hands buttoning the one button, chest-down, hallway | no | VO | no prompt (existing clip), crop 1.85x |
| 2 | 2-4.5 | It's that same old suit he wears to every party. | S5a: close-up, hand on the button, lapels | no | VO | crop 1.07x, starts at 1.5 s (beard before) |
| 3 | 4.5-6.5 | So I got him this three-piece set. | S1a: hallway walk-in, jacket, vest, pants, shoes | no | VO | crop 1.71x |
| 4 | 6.5-8 | Vest and tie for dinner. | S3: vest + tie at the rooftop table | no | VO | crop 1.81x, 0-3.9 s only (he leans in after) |
| 5 | 8-9.5 | Jacket and jeans on Friday. | S4: jacket open over white tee, jeans, white sneakers walking | no | VO | crop of 720p, 2.6x (softest shot) |
| 6 | 9.5-13 | Now he's the best-dressed man in every room, and I'm a little jealous. | S1b: walking closer down the hallway | no | VO | second half of S1 |
| 7 | 13-15 | New Year's Eve is two weeks away. | S2b: standing, buttoned, hands down | no | VO | second half of S2 |
| 8 | 15-20 | It comes in ten colors, so get him two. It's in the orange cart. | S5b: close-up, hand flat on the jacket | no | VO | second half of S5 |
Outfit: navy suit set as in the twin video (black single-breasted jacket, navy peak lapels, navy U vest, navy trousers, white shirt, black tie)  Setting: hotel hallway, rooftop dinner, street (existing footage)  Person details: no face anywhere; hands only  Real product confirmed: footage approved by Ralph on the twin job (QC_CLIPS.md)
Different from the twin: shot order (twin S1-S2-S3-S4-S5-S6), framing (chest-down crops, no face), grade (brighter, a touch cooler neutral), music (a new Mixkit track, not "Cat Walk" 371), voice (Grace, not Ralph), script.

## 5. Order of work
Voice first (one ElevenLabs call), then cut S1+S2 lines as the test window with every check, then the rest; QC (2x edges, face scan, REMOVED.md, earshot, gate --stage cut with tiktok.py compare vs the 1.1M "how i would dress my husband"), then the review page.
Free fixes planned: bicubic scaling (lanczos rang on the source's sharp edges); S3 cut at 3.9 s; S5 starts at 1.5 s; whole cut 1.1x like the twin build; ai_finish.sh last.

## 6. Cost (one total)
| Item | Qty x unit | $ |
|---|---|---|
| ElevenLabs Grace VO (plan characters, starter plan) | ~350-400 chars x 1 take | 0.00 |
| Crops, cut, grade, music (Mixkit free), QC | free tools | 0.00 |
Total Kie: $0  ElevenLabs: ~350-400 chars (a redo would be another ~350, asked first)  Contingency redos (each asked separately): $0
Month so far (`python3 grace/spend.py`): $4.84 of $100

TOTAL: $0

**Approve?**

## 7. Questions (all of them, now)
1. Script OK as written, with hook H077 "Maybe the problem is not your husband" (or swap to H132 "You will want this ready before New Year's Eve")?
2. Go ahead with the one Grace voice call (~350-400 ElevenLabs characters, $0 cash)?
3. The product is out of Grace's three core lanes (gift for him): OK to make it for her account?

## 8. Prompts (final, written with prompt-master; every reference named)
| Item | Model | Prompt file / text |
|---|---|---|
| none | n/a | no image or video generation: every shot is existing footage, cropped |
| Grace VO | ElevenLabs "Grace cloned v5" KI3g39BKXX7dow9OHoHI | the script in section 3, settings as in the Grace voice rule (rules/working-rules.md) |
