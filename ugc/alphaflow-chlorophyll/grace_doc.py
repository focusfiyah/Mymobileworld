"""Grace's copy of the 5 scripts as HTML for a Google Doc (lines come from scripts.md)."""
import html
from data import *
e = html.escape
ME = {1:"I check my shirt too.",2:"There's one in my bag right now.",3:"My shaker is in the sink right now.",4:"Mine sit right next to my coffee.",5:"I turned mine around first."}
R = {1:"Bathroom",2:"Bedroom",3:"Kitchen",4:"Living room",5:"Parked car"}
o = ["<html><body><h1>AlphaFlow Chlorophyll: 5 scripts for your review</h1>",
"<p>Each one is 21 to 25 seconds, you on camera. Tell us which ones you like and what you'd change. Please wait to film until they're final.</p>",
"<h2>Please read first</h2><p>One serving (2 capsules) has 8 mg of copper, 889% of the daily value. The NIH limit for adults is 10 mg a day from all food and supplements. The listing says to ask a health professional before use if you are pregnant, nursing or taking prescribed medication.</p>",
"<h2>Changed from the brand's brief</h2><p>The Cardi B hook is out because her video is for Her Fantasy Box, a different brand. The 7 to 14 days line is out because the listing gives no number of days. One jar is 60 days, not a month. There are no prices.</p>"]
for n,(t,L) in lines().items():
    o.append(f"<h2>{n}. {e(t)}</h2><p><b>Film it in:</b> {R[n]}</p>")
    o += [f"<p>{e(s['line'])}<br><i>{e(s['direction'])}</i></p>" for s in shots(n)]
    o.append(f"<p><b>Add this only if it's true for you:</b> {e(ME[n])}</p>")
o.append("</body></html>")
print("".join(o))
