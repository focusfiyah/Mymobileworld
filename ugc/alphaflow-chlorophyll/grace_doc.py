"""Grace's copy of the scripts as HTML for a Google Doc (lines come from scripts.md)."""
from data import *
o = ["<html><body><h1>AlphaFlow Chlorophyll: 5 new scripts for your review</h1>",
"<p>These replace the first five. We went back to your own videos and rewrote them to sound like you.</p>",
"<p>Each one is about 24 to 28 seconds, you on camera with the jar. Film the hook, body and close as separate takes. Change any words that don't feel like you, and please wait to film until they're final.</p>",
"<p><b>Before you take them:</b> one serving (2 capsules) has 8 mg of copper, 889% of the daily value. The adult limit is 10 mg a day from all food and supplements. The listing says to ask a health professional first if you're pregnant, nursing or on prescribed medication.</p>"]
for n,(t,L) in lines().items():
    o.append(f"<h2>{n}. {t}</h2><p><b>Film it in:</b> {ROOM[n]}</p>")
    prev = None
    for (k,l),s in zip(L,shots(n)):
        o.append((f"<h3>{'Close' if k=='CTA' else k.capitalize()}</h3>" if k != prev else "") + f"<p>{l}<br><i>{s['direction']}</i></p>"); prev = k
    o.append("<h3>Two other hooks to try</h3>" + "".join(f"<p>{x}</p>" for _,x in ALT[n]))
print("".join(o)+"</body></html>")
