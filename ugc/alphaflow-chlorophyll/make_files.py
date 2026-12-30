import json
from data import *
A = {1:dict(b="Clean adults who still worry they smell",p="I do everything right and I still can't trust myself around people",c="The worry comes back daily, so the fix is a daily step",o="No age, gender or body part in the hook",e="The worry itself; the viewer is told they are not dirty",x="'Support' only; shower and deodorant stay in the story",r="Capsule count said once",pp=1,sp=2),
2:dict(b="People who keep changing deodorant",p="Nothing I put on lets me stop thinking about it",c="Deodorant works outside; this is the part you swallow",o="'Stronger deodorant' is a habit most people know",e="Deodorant used alone",x="Says keep the deodorant, so no whole result is credited to the pill",r="'Backup' appears once; 'spare' used earlier",pp=2,sp=2),
3:dict(b="People who quit green powders",p="I never stick to the healthy thing",c="The drink is the part people quit, and a capsule removes it",o="Greens, no brand or diet named",e="The powder and the shaker",x="Breath line uses the listing's 'support'",r="Taste named as pain, then answered once",pp=2,sp=3),
4:dict(b="Anyone holding chlorophyll pills and unsure",p="I don't want to take it wrong",c="Answers the exact question, then shows the product",o="No qualifier",e="Mixed advice online",x="How-to only, no result claimed",r="Swallow is in the hook and the answer on purpose",pp=1,sp=2),
5:dict(b="Shoppers who don't trust supplement labels",p="I can't tell what I'm really buying",c="Shows the exact amounts out loud",o="Any chlorophyll buyer",e="Big front-of-jar numbers",x="Amounts and testing only",r="Turn the jar said once",pp=1,sp=3)}
la = ["# Line audit"]; ls = ["# Source of every line"]
for n,(t,L) in lines().items():
    a=A[n]
    la += [f"\n## V{n} {t}",f"Buyer: {a['b']}",f"Pain: {a['p']}",f"Connection: {a['c']}",f"Outsider test: {a['o']}",f"Common enemy: {a['e']}",f"Contradiction check: {a['x']}",f"Repetition pass: {a['r']}",f"Pain points: {a['pp']}",f"Selling points: {a['sp']}","| Line | Mark | Shot |","|---|---|---|"]
    la += [f"| {l} | {'YELLOW' if (n,i) in ((1,3),(2,2),(4,1)) else 'GREEN'} | {d[0]} |" for i,(l,d) in enumerate(zip(L,D[n]))]
    la += ["Cut: day counts, star rating, price and Cardi B lines (product_facts.md)"]
    ls += [f"\n## V{n} {t}"]+[f"- {l} <- {d[3]}" for l,d in zip(L,D[n])]
    (J/f"shots_v{n}.json").write_text(json.dumps(shots(n),indent=1))
(J/"research/line_audit.md").write_text("\n".join(la)); (J/"research/line_sources.md").write_text("\n".join(ls))
(J/"research/hooks.md").write_text("""# Hooks: spoken and on-screen options (text is burned in only on Ralph's yes)
| V | Spoken A (used) | Spoken B | Spoken C | Text option | Modeled on |
|---|---|---|---|---|---|
| 1 | H062 line in the script | H064 Please tell me I'm not the only one who sniffs their shirt | NEW: You're not dirty. | Is that me? | @notgabbysanmiguel 2.7M |
| 2 | H080 line in the script | H007 You've been putting up with this for way too long | H018 | Your deodorant needs help | @amanda_homeschool 258K |
| 3 | H017 line in the script | H015 | H079 | Skip the shaker | @ohsoitsjocelyn 1.1M |
| 4 | H028 line in the script | H026 | H020 | Open it or swallow it? | @joniaalillian 1.8M and its comments |
| 5 | H027 line in the script | H024 | H105 | Read the back first | @herfantasybox 204K |
""")
(J/"research/humanizer_report.md").write_text("""# Humanizer pass on scripts.md and captions.md (2026-12-30)
Read against the 26 patterns. Changed while drafting: "You reapply" to "You put on more" (plain word); "backup in your bag" to "spare" (repeat); "Somebody finally put the greens in a capsule" to "So skip the shaker" (sales line, and not true that it is new); "can hide a lot" to "only tells you so much" (accused other brands).
Kept on purpose: the three "Two hundred" fragments in V5 (they are the three real amounts) and short spoken fragments, because this is speech.
Final check: no dashes, no not-X-but-Y line, no hype words, no claim added.
""")
(J/"research/creator_pathway.md").write_text("""# Creator Pathway round 3 (2026-12-30)
Lane: other (OUT OF LANE for Grace: outdoors, baby/kids, home/cleaning). Flagged to Ralph.
Product screen: OUT OF LANE | pain step 4 (daily, private) | belief low (comments split, evidence weak) | friction medium | stars 4.8 (94 reviews; the 5 on page one are all from free product) | units sold 538 (below the 10,000 floor) | shipping free y | price band top of the under-$40 band | commission % not shown | recent-video GMV not known | brand pushes creators y (creator program) | creators on it 14 videos found, best 523 views | format story, V4 and V5 demo | trust source product | 3 features: body odor support, 200 mg each of three greens, outside lab testing; flag risk: odor and detox claims | would she use it at home: not confirmed
Template: #58 If There's A ___ Use It (V4 body); V1 #50 The Annoying Moment, V2 #31 The Old Way Callout, V3 #35 Whoever Invented This, V5 #1 The Reverse Objection
Authority: product (exact amounts, outside lab testing) and real public comments; no personal claim until Grace confirms one
Pre-script checklist: audience = clean people who still worry; one idea per video; hook = library id each; trust = plain facts; product after the pain, except V4 and V5 where it is the subject; retention = each line opens the next; CTA = January (V2, V3), two people two jars (V4)
Violation check: no word from the risky list is in the scripts. "Body odor support" and "helps support fresher breath" follow the listing. No day count, no price, no celebrity, no other brand named.
""")
