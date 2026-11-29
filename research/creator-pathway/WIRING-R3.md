# Round 3 wiring: every item gets a home

Rule used for the last column. NO = purely additive reference material or a free check (a new template file, a word list that only WARNS, a checklist, a tracker field, a QC row). YES = it changes a standing rule, a gate that blocks work, the hook library, a live account or page, or sends something out. Nothing below has been done: no repo file was edited. Ready-to-copy files are in `wire/` (names use `__` for `/`). After any rule change: rerun `tools/brain/short_memory.py`, update the four handoff memory files, merge to main (CLAUDE.md "Saving rule changes").

Paths are Mymobileworld unless stated. "Decision N" points to `R3-DECISIONS.md`.

## A. New files (copy from `wire/`)

| # | Item | File to change | Exact change | Tap? |
|---|---|---|---|---|
| 1 | Pitch, reply and rate kit | `grace/deals/ugc-kit/PITCH_TEMPLATES.md` | copy `wire/grace__deals__ugc-kit__PITCH_TEMPLATES.md` as is | no |
| 2 | Violation words (warning list) | `grace/research/VIOLATION_WORDS.md` | copy `wire/grace__research__VIOLATION_WORDS.md` | no |
| 3 | Pre-script checklist | `grace/research/PRE_SCRIPT_CHECKLIST.md` | copy `wire/grace__research__PRE_SCRIPT_CHECKLIST.md` | no |
| 4 | Diagnosis ladder | `grace/research/DIAGNOSIS_LADDER.md` | copy `wire/grace__research__DIAGNOSIS_LADDER.md` | no |
| 5 | Product screen v2 | `grace/research/PRODUCT_SCREEN.md` | copy `wire/grace__research__PRODUCT_SCREEN.md` | no |
| 6 | Hook candidates | `grace/hooks/HOOK_CANDIDATES.md` | copy `wire/grace__hooks__HOOK_CANDIDATES.md` (status CANDIDATE; not read by any builder) | no |
| 7 | Portfolio gates | `grace/portfolio/UGC_PORTFOLIO_GATES.md` | copy `wire/grace__portfolio__UGC_PORTFOLIO_GATES.md`; then append its section 5 gates P1 to P10 to `grace/portfolio/GATES.md` | no |
| 8 | Template picker | `grace/research/TEMPLATE_PICKER.md` | copy `wire/grace__research__TEMPLATE_PICKER.md` | no |
| 9 | Grace's avatar | `grace/AVATAR.md` | copy `wire/grace__AVATAR.md` (no email or phone in it); remove Section 8 reply before any copy goes anywhere | no |
| 10 | Round 3 pages | `research/creator-pathway/` | save R3-ANALYSIS, R3-GRACE, R3-RALPH, R3-DECISIONS, R3-WIRING; append a one-paragraph "Round 3" link to `ANALYSIS.md`; fix `RALPH.md` item 5 source ("Founding Modules, Product Selection", not Stage 3) | no |

## B. Grace's deals kit (`grace/deals/ugc-kit/`)

| # | Item | File | Exact change | Tap? |
|---|---|---|---|---|
| 11 | Reply scenarios | `REPLY_TEMPLATES.md` | add templates 5 to 12 from PITCH_TEMPLATES §5 (ambassador or affiliate, free sample to paid, usage, Spark or whitelisting, raw footage, scope grew, keep the rate cut the scope, ad used without pay) and the 7 rules as the file header | no |
| 12 | Rate reference | `RATE_CARD.md` | under Tier 2 add a block "Course reference" (ladder, package tiers, add-on lines, usage per period) with sources; do NOT fill the Tier 2 blanks (decision 12) | no |
| 13 | Fill Tier 2 blanks | `RATE_CARD.md` | set hook +$25, raw +$50, usage priced per 30 days, rush; raise weekly targets | YES (decision 12) |
| 14 | Re-pitch line | `REPITCH.md` | replace "template 3" with the reactivation line; keep "Shnuggle: follow up, do not re-pitch"; add column "named contact" check | no |
| 15 | Lead sources | `LEADS.md` | add column "Found via"; add Instagram "similar accounts", Meta Ad Library, "UGC creators needed" on X, Vidsy, SHOUT, Clip UGC, Influee, Kora, Brkaway, Fiverr | no |
| 16 | Checklists | `README.md` | add: safety check (domain, "[brand] scam", no checks, invoice after approval), "final number in writing before filming", "pitch not sent until 3 concepts file exists", "paid posts carry Paid partnership label or #ad", "do not give paid ad rights to existing Shop videos", "ask where found" | no |
| 17 | Weekly pitch numbers | `README.md`, Telegram plan | 5 to 10 pitches, 5 applications | YES (decision 12) |
| 18 | Trybe reference | `TRYBE.md` (new) | summarize pay formats, vetting (score 75+), 15 to 20 applications, work 3, 10 tests each, strip price and orange cart for Meta | no |
| 19 | Trybe test, applications | Grace's accounts | any sign-up or application | YES |
| 20 | Pitch sends | Telegram or email to brands | every send | YES (each, existing rule) |

## C. Hooks and captions

| # | Item | File | Exact change | Tap? |
|---|---|---|---|---|
| 21 | Caption library | `grace/hooks/CAPTIONS.md` (new) | five buckets, emotion-emoji table, 10-point check, "8 words or fewer", "never answers the spoken hook"; header: "used only on Ralph's yes (decision 1)" | no |
| 22 | Hook tags | `grace/hooks/hooks.json` | add fields `type` (pain, curiosity, both, visual), `you_first`, `call_out`, `emotion` (time, money, effort, insecurity), `negative`, `audience`; tag the 154 existing hooks (`build.py` rebuild) | YES (library structure) |
| 23 | Hook-use notes | `grace/hooks/HOOKS.md` "How to use" | add: line 2 must not answer the hook; prefer you-first; the hook's emotion must fit the product; "can Grace say it"; name the buyer first | no |
| 24 | Candidate batch B3 | `grace/hooks/hooks.json` | add approved patterns from HOOK_CANDIDATES, each marked `NEW (Creator Pathway round 3)` after humanizer and `hook_similarity.py` | YES (decision 6) |
| 25 | Hook plan options | `grace/PLAYBOOK.md` §3 | one negative-frame option per plan; three hooks (pain, identity, dream outcome); stadium test per line | no |
| 26 | Warning list on "cheaper" hooks | line audit | WARN on cheaper, cheapest, lowest, best price, today only (true and checked only) | no |
| 27 | Reword or remove "cheaper" hooks | `grace/hooks/` | change library lines | YES (decision 3) |

## D. Script gate and templates

| # | Item | File | Exact change | Tap? |
|---|---|---|---|---|
| 28 | Line audit columns | `grace/research/LINE_AUDIT_TEMPLATE.md` | add: job (attention, retention, belief, action), helium or needle, shrinks the room, words over 10, shot it sits on, objection present, bridge present, hook promise survives, authority type and position | no (template only) |
| 29 | Gate enforces the new columns | `grace/gate.py` `line_audit` | require the helium tag and the over-10-words flag; fail if missing | YES |
| 30 | Pre-script step | `grace/gate.py` (new step `pre_script`) | require `research/viral_checklist.md` with 7 headings and the FINAL QUESTION answered | YES |
| 31 | Research template | `research/RESEARCH.md` template | add: 3 buy and 3 avoid reasons, alternatives and our difference, "what do they complain about out loud", 3 or more private behaviors with URLs, 3 buyer words, authority type with source, trust source, angle, `Honest link:` | no |
| 32 | Gate requires `Honest link:` and `Authority:` | `grace/gate.py` `check_method` | require both lines | YES |
| 33 | Banned phrases, warning mode | `grace/gate.py` | print WARN (not block) for the VIOLATION_WORDS rows and for "Save yourself the money", "Congrats", "Run don't walk", "Best Amazon find", "My new favorite product", "I found the BEST", "You NEED this", "girlies", "your mama never told you" | no |
| 34 | Banned phrases, blocking | `grace/gate.py` | move the same list from WARN to FAIL | YES |
| 35 | Plan lines | `ugc-product-ad` `templates/plan-message.md` and BOOK template | add `Lane:`, `Trust source:`, `Framework:` (demo or story), `Authority:`, `Format:`, `Scenario 1/2/3:`, `Variable changed:`, `Set:`, `UGC build or organic build:`, the three questions (type, who builds trust, product before or after trust), `Belongs here:` and `Outfit:` per room | no |
| 36 | Gate requires `Lane:` | `grace/gate.py` `test_book_cp` | require `Lane:` (outdoors, baby/kids, home/cleaning, OUT OF LANE; OUT OF LANE needs a Ralph note) | YES |
| 37 | Template picker step | `grace/PLAYBOOK.md` §4 | add: body formula from `TEMPLATE_PICKER.md`, hook from the library (course hooks never used) | no |
| 38 | Product screen step | `grace/PLAYBOOK.md` §4 step 1 and BOOK `Product screen:` | point to PRODUCT_SCREEN.md; show all numbers and conflicts | no |
| 39 | Screen thresholds changed | `grace/PLAYBOOK.md`, gate | change the flag numbers | YES (decision 9) |
| 40 | Closing shape | `grace/PLAYBOOK.md` §4 step 6 | loop-close then "It's in the orange cart." as the default | YES (decision 2) |
| 41 | Product timing wording | `grace/PLAYBOOK.md` "Creator Pathway decisions" (1), CLAUDE.md bullet | replace "7 to 10 s" with the balloon rule | YES (decision 7) |
| 42 | Kids row | `grace/PLAYBOOK.md` "Creator Pathway decisions" | add row: baby and kid products, ONE true story line then the demo; kids on the Shop account plan B | no |
| 43 | Remake recipe | BOOK `Variable changed:`, `Set:`; PLAYBOOK decisions (2) | adopt the 5-version recipe; rule 6 unchanged | YES (decision 5) |
| 44 | Bad-shot and good-shot pairs | `ugc-product-ad` skill shot list, plan "pair" column | add pairs with the extra clip cost line | YES (decision 4) |
| 45 | Split screen test | one ad | build a split-screen ad | YES (decision 4) |
| 46 | Honest-limit or authority lines | script template | allow earned or borrowed authority with a source file | YES (decision 10) |

## E. QC and tracking

| # | Item | File | Exact change | Tap? |
|---|---|---|---|---|
| 47 | QC rows | `ugc-product-ad` `templates/qc-report.md` | add: clear focal point in frame 1; glare; centered; background noise, corners, colour clash; compared next to the top video for this exact product; movement completes across the cut, same object in the same hand; close-up sharp; cut watched "as a stranger"; sound check keeps the hook word audible | no |
| 48 | Results log | `grace/PLAYBOOK.md` §7, grace-sales-tracker (via skill-smith) | add fields from DIAGNOSIS_LADDER §5 (diagnosis tag, format column, commission percent per sale, posts so far, avg watch, finish rate, why-it-worked, old-video-resurfaced) | no |
| 49 | Stop rules | `grace/PLAYBOOK.md` §8 | add: 20 posts per product, 5 or 6 versions, judge after 2 to 3 days | no |
| 50 | Weekly report | weekly learning report template | add Ring 1 / Ring 2 table, diagnosis row, "What's Viral" row | no |
| 51 | Posting checklist for Grace | Grace job README | Video Precheck, commission check, link title neutral (never LOW STOCK), do not delete a flagged video, kid shots plan B | no |
| 52 | Room kind | `grace/rooms/README.md` | add "car interior" (real Pexels or Pixabay photo, not all-white, `free-assets` `rooms.py` search "car interior") | no |
| 53 | Voice notes | `grace/voice/README.md` | delivery note per script (pain lines a bit tired, intro calm; expert ends down; lived slower); "never speed up Grace's voice" | no |

## F. Ralph's own work

| # | Item | File | Exact change | Tap? |
|---|---|---|---|---|
| 54 | Twin emotion line | `ralph/content-batch/batch.py` | add an EMOTION field per line next to ACCENT; pace rule unchanged | no |
| 55 | Twin 1.0x test | `ralph/twin-shorts/pace.py` | run one cut at 1.0x with the same pause trim, compare | YES (decision 8) |
| 56 | Low-polish twin test | `ralph/twin-shorts/` | one cut without motion cards | YES (decision 8) |
| 57 | RGH checklist | Dayone-ai `rules/rgh-posts.md` | add: two hook jobs, strongest line first, diagnosis tag, comment-reply videos, account hygiene, "trial reels" note | no |
| 58 | Day One title test | Dayone-ai `rules/day-one-videos.md` | one problem-style opener test next to the "How to use X" title | no |
| 59 | Story series | Dayone-ai `rules/story-series.md` | list "skit answers an objection" as an idea | no |
| 60 | Pitching AI ads | `research/creator-pathway/RALPH.md` | extend item 28 with PITCH_TEMPLATES §1 and the pick-5 routine (results only, no Grace identity) | no |
| 61 | Policy-watch prompt | on request | run weekly on request; a SCHEDULED version needs Ralph's OK | YES (scheduled) |

## G. Grace's account and portfolio

| # | Item | File or place | Exact change | Tap? |
|---|---|---|---|---|
| 62 | Portfolio fixes | Grace's page (Cloudflare copy; Netlify copy) | apply the six fixes in UGC_PORTFOLIO_GATES §4 as ONE batch; Netlify deploy budget rule | YES |
| 63 | Submit portfolio for review | mycreatorpathway.com/submitportfolio | send | YES |
| 64 | Account name and UGC account | TikTok, @SheWithTheGlow | name and bio change, new UGC account | YES (decision 11) |
| 65 | TrendHack invite | Telegram to Grace | ask whether she accepted the invite before signing up at trendhack.com | YES (outward message) |
| 66 | Reply to her sales-psychology question | Telegram | send AVATAR §8 | YES |
| 67 | Roadmap day-25 reminder | scheduled task | any reminder | YES (scheduled) |

## H. Brain and memory

| # | Item | File | Exact change | Tap? |
|---|---|---|---|---|
| 68 | Brain notes | obsidian-vault `Brain/Jobs/Creator Pathway round 3.md`, `Brain/Jobs/Grace avatar.md`, hub links, `Brain/Sessions/` log | write with Status, numbers, dated Lessons; run `tools/brain/check.py --terms "creator pathway balloon violation proof value ask avatar lanes"` until BRAIN_OK | no |
| 69 | Short memory | `tools/brain/short_memory.py` | rerun after any YES row is applied | no |
