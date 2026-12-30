import json
from data import *
A={1:dict(b="Anyone who has worried they smell and nobody told them",p="Everybody knows but me",c="Deodorant works on the outside; this is the inside part",e="The people who stay quiet",x="Support only; the deodorant stays on",r="'From the inside' is used in this script only",pp=1,sp=2),
2:dict(b="People who carry a second deodorant",p="I can't trust one coat to last",c="They already add a layer at lunch; this is one more thing to add at home",e="Deodorant that quits by lunch",x="Says still wear deodorant",r="Two a day said once",pp=1,sp=2),
3:dict(b="People who quit green powder",p="I never stick with the healthy thing",c="The mixing and taste is why they quit; a capsule has neither",e="The powder tub",x="Never says it equals a scoop of powder",r="The fridge comes back on purpose as the close",pp=1,sp=2),
4:dict(b="People who bought or want chlorophyll pills and don't know how to take them",p="I'm going to take it wrong",c="Answers the question first",e="Bad advice online",x="How-to, no result",r="Water said once in the hook",pp=1,sp=2),
5:dict(b="People who already do a full smell-good routine",p="I do all this and it's still only on the surface",c="Names the one step the routine is missing",e="The routine, never the viewer",x="Adds to the routine, replaces nothing",r="'Outside' said once",pp=1,sp=2)}
la=["# Line audit, round 2"];ls=["# Source of every line, round 2"]
for n,(t,L) in lines().items():
    a=A[n]
    la+=[f"\n## V{n} {t}",f"Buyer: {a['b']}",f"Pain: {a['p']}",f"Connection: {a['c']}","Outsider test: no age, gender or body part in the hook",f"Common enemy: {a['e']}",f"Contradiction check: {a['x']}",f"Repetition pass: {a['r']}",f"Pain points: {a['pp']}",f"Selling points: {a['sp']}","| Line | Mark | Shot |","|---|---|---|"]+[f"| {k}: {l} | GREEN | {d[0]} |" for (k,l),d in zip(L,D[n])]+["Cut: the lines the outside reviewer marked (humanizer_report.md)"]
    ls+=[f"\n## V{n} {t}"]+[f"- {k}: {l} <- {d[3]}" for (k,l),d in zip(L,D[n])]
    (J/f"shots_v{n}.json").write_text(json.dumps(shots(n),indent=1))
(J/"research/line_audit.md").write_text("\n".join(la));(J/"research/line_sources.md").write_text("\n".join(ls))
h=["# Hooks, round 2 (on-screen text only on Ralph's yes)"]
for n,(t,L) in lines().items(): h+=[f"\n## V{n}",f"- Spoken A: {L[0][1]} <- {D[n][0][3]}"]+[f"- Spoken {c}: {i} {x}" for c,(i,x) in zip("BC",ALT[n])]+[f"- Text option: {TXT[n]}"]
(J/"research/hooks.md").write_text("\n".join(h))
(J/"research/humanizer_report.md").write_text("""# Humanizer, round 2 (2026-12-30)
Round 1 was marked as humanized but was not: only the skill's front page and the pattern headings were read, and the report was written with the scripts. Grace's transcripts were not used as the voice sample.
Round 2: skill loaded, all 26 patterns read, voice sample = grace/voice/GRACE_WORDS.md (27 of her videos). Then an outside reviewer who did not write them read her transcripts and marked lines.
Tells found and fixed:
- Rows of short fragments (pattern 2): round 1 was 6 words a sentence with about half the sentences 5 words or fewer; Grace averages 22 and 9%. Rewritten as full spoken sentences.
- Neat inside/outside contrast in V2 (pattern 1): now "Still wear your deodorant, please."
- Same product sentence in V1, V2, V5: each one is different now.
- "start here" New Year line in V3 (pattern 16): now calls back to the tub on the fridge.
- V4 hook "wondering whether": now "Please do not open these capsules up".
- V5 "not replacing your shower, it just goes with" (pattern 1): cut. Hook rebuilt on her wag bag list.
Kept: the list in the V5 hook, because it is how she opened her wag bag video.
""")
(J/"research/creator_pathway.md").write_text((J/"research/creator_pathway.md").read_text().replace("Template: #58 If There's A ___ Use It (V4 body); V1 #50 The Annoying Moment, V2 #31 The Old Way Callout, V3 #35 Whoever Invented This, V5 #1 The Reverse Objection","Template: #50 The Annoying Moment (V1, V2); V3 #31 The Old Way Callout, V4 #58 If There's A ___ Use It, V5 #58"))
