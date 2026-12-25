# Production Book / plan message: Liapu drain unclogger powder, Grace V1 (voiceover over Grace's own footage)

Saved as BOOK.md (`python3 grace/gate.py ugc/liapu-drain-powder --book-init`). His OK is recorded with `--approve-book "<his words>"`; no paid call runs before it.

Sent to Ralph: https://claude.ai/artifact/V15JVvkt5kC62qiUy6khrc (review page v1, 2026-12-24)

## 1. Job
- Client / own content: Grace (her TikTok account)  Product: Liapu Powerful Plastic Household Drain Unclogger Powder Cleaner, 320 g bottle (TikTok Shop link from Ralph)  Route: voiceover cut over Grace's own original footage (ugc-take-combos cutting rules; no AI clips)
- Job folder: `ugc/liapu-drain-powder/`  Target length: about 27 s  Shots: 8 (3 hand, 5 hand-free)

Product open: product-first (a visible-result cleaner: the dark drain ring is on screen from frame 0, the bottle at 4.4 s)
Product screen: 4.1 stars (2.3K ratings, below our 4.4 line: flagged), 26.4K sold, price band about $21 (never said), shipping $6.09 on the listing, pain step 2-3, lane home/cleaning (one of Grace's three); commission not on the page (Ralph checks Creator Center)
Remake of: n/a (a new product from Grace's own footage; not a remake of a Grace winner)
VO music test: make a version with no music under the voice and one with music, free, result logged in PLAYBOOK results and the job README

## 2. Gate result (`python3 grace/gate.py ugc/liapu-drain-powder` -> GATE OK, 2026-12-24)
| Proof | File | Result |
|---|---|---|
| Playbook rules read | research/playbook_notes.md | OK |
| Coach research (tag/shop/discover + video x3) | research/coach_research.md, tag_ranked.txt, shop.log (shop worked; tag and viral blocked, so camofox read #draincleaner, 11 videos pulled) | OK |
| Daily viral board | research/viral/viral-2026-12-24.json | OK |
| Product facts (source) | research/product_facts.md, product_truth.json | OK |
| Hooks modeled on named winners | research/hooks.md (H062 used, H011, H008) | OK |
| Humanizer | research/humanizer_report.md | OK |
| Readability (grade) | research/readability_v1.txt: grade 3.3 | OK |
| Banned-phrase check | gate.py | OK |
| Audience, research, creator pathway, line audit | audience.md, RESEARCH.md, creator_pathway.md (#84 The Real Culprit), line_audit.md | OK |

## 3. Script (final, Humanized), 467 characters
You know that moment when you look at your tub drain and wish you hadn't?
That's hair, grease and soap scum building up where you can't see it.
This powder goes after exactly that, so you're not scrubbing.
Add water and watch it fizz right around the drain.
I stood there watching the whole thing, which is a little embarrassing.
Do your drains before New Year's company shows up.
Grab a couple, one for the tub and one for the kitchen sink.
It's in the orange cart.
Source of each line: research/line_sources.md (hook H062 word for word with the blank filled; culprit from the bottle's tags; fizz from her footage; confession per PLAYBOOK §1; urgency = New Year's 2026-12-31; CTA per PLAYBOOK §4 and the listing's 1-12 piece options).

## 4. Shot list (source = Grace's original, VID_20261223_204705854.mp4)
| # | Window (s) | VO words | On screen | Face? | VO or lip sync | Prompt notes |
|---|---|---|---|---|---|---|
| 1 | 95.6-100.0 | You know that moment ... wish you hadn't? | dark gunk ring around the drain, close | no | VO | no prompt (existing footage) |
| 2 | 91.0-94.4 | That's hair, grease and soap scum ... | bottle label close, hand | no | VO | none |
| 3 | 12.0-15.3 | This powder goes after exactly that ... | bottle in hand, tub behind | no | VO | none |
| 4 | 109.0-111.9 | Add water and watch it fizz ... | bubbles at the drain | no | VO | none |
| 5 | 120.0-123.8 | I stood there watching the whole thing ... | foam ring at the drain | no | VO | none |
| 6 | 70.0-72.8 | Do your drains before New Year's company ... | whole tub, bright | no | VO | none |
| 7 | 77.6-80.9 | Grab a couple, one for the tub ... | tub with faucet | no | VO | none |
| 8 | 7.8-10.3 | It's in the orange cart. | bottle in hand, label to camera | no | VO | none |
Outfit: none visible  Setting: Grace's one bathroom, one tub  Nails / person details: only a hand holding the bottle (brown complexion)  Real product confirmed (top, cap, label): white round bottle, white screw cap, blue LIAPU label, 320 g, read from her footage at full size

## 5. Order of work
Voice first (one ElevenLabs call, echo gate, STT stutter check), then cut S1+S2 as the test window with every check (flash, sync, words, levels, edges at 2x), then the rest; earshot sound check; coach compare vs the 5.3M winner; review page; Drive (Ralph sees the cut first). Original is downloaded and size-checked (408,712,991 bytes = Drive).
Free fixes planned: bicubic scale, slight brightness/neutral grade, cuts on word starts, optional 1.0x stabilization only if shake shows; AI finish NOT applied (real footage).

## 6. Cost (one total)
| Item | Qty x unit | $ |
|---|---|---|
| ElevenLabs Grace VO (plan characters) | 467 chars x 1 take | 0.00 |
| Cut, grade, music (free list), QC | free tools | 0.00 |
Total Kie: $0  ElevenLabs: 467 chars (a redo would be another 467, asked first)  Contingency redos (each asked separately): $0
Month so far (`python3 grace/spend.py`): $4.84 of $100

TOTAL: $0

**Approve?**

## 7. Questions (all of them, now; asked by tap after Ralph says he has read the page)
1. Voice: Grace clone v5 (recommended) or Grace records it herself.
2. Pour shot: ask Grace for a 5 s pour clip (free), or cut as is.
3. Ask Grace for a photo of the bottle's NOTE (how-to / warnings) to add one true line.
4. The listing is 4.1 stars with mixed reviews: go ahead anyway?

## 8. Prompts (final, written with prompt-master; every reference named)
| Item | Model | Prompt file / text |
|---|---|---|
| none | n/a | no image or video generation: every shot is Grace's own footage |
| Grace VO | ElevenLabs "Grace cloned v5" KI3g39BKXX7dow9OHoHI | the script in section 3, Grace voice settings (rules/working-rules.md) |
