import html, sys
from data import *
e = html.escape
META = {1:("Template: The Annoying Moment","It names the worry people don't say out loud, then takes the shame off. The closest winner has 2.7M views.","bathroom","I check my shirt too."),
2:("Template: The Old Way Callout","It starts from what they already buy, and tells them to keep it. No spend or price line.","bedroom","There's one in my bag right now."),
3:("Template: Whoever Invented This","It's for people who quit green powders. The claims here are the lightest of the five.","kitchen","My shaker is in the sink right now."),
4:("Template: If There's A ___, Use It","It answers what people really ask under chlorophyll videos. The two top questions have 92 and 80 likes.","living room","Mine sit right next to my coffee."),
5:("Template: The Reverse Objection","It's for people who don't trust supplements. It says the exact amounts out loud.","parked car","I turned mine around first.")}
BRIEF = {1:"The Testimony",2:"The Comparison",3:"The Routine",4:"The Reply",5:"The Science Drop"}
CAP = {int(l[1]): l[4:] for l in (J/"captions.md").read_text().splitlines() if l}
TXT = {1:"Is that me?",2:"Your deodorant needs help",3:"Skip the shaker",4:"Open it or swallow it?",5:"Read the back first"}
out = []
for n,(t,L) in lines().items():
    s = shots(n); m = META[n]; sec = round(sum(len(l.split()) for l in L)/3.4)
    rows = "".join(f"<li><p>{e(x['line'])}</p><small>{e(x['direction'])}</small></li>" for x in s)
    out.append(f"""<section class="band" id="v{n}"><div class="in"><header><h2>{n}. {e(t)}</h2><p>{e(m[1])}</p>
<dl><div><dt>Brief format</dt><dd>{BRIEF[n]}</dd></div><div><dt>Length</dt><dd>about {sec} s</dd></div><div><dt>Film it in</dt><dd>{m[2]}</dd></div></dl>
<button data-n="{n}">Copy script</button></header>
<div><ol>{rows}</ol><div class="x"><p><b>Only if it's true for Grace:</b> {e(m[3])}</p><p><b>Caption:</b> {e(CAP[n])}</p><p><b>On-screen text, only if you say yes:</b> {e(TXT[n])}</p></div></div>
<pre hidden id="t{n}">{e(chr(10).join(L))}</pre></div></section>""")
nav = "".join(f'<a href="#v{n}">{n}. {e(t)}</a>' for n,(t,_) in lines().items())
FLAGS = [("Cardi B hook","Out. Her video (9.5M views) is for Her Fantasy Box, a competitor."),
("Neutralizes odor from the inside","Out. The listing only says “body odor support”, with the FDA star. Examine.com, which reviews supplement studies, found no convincing evidence that chlorophyll reduces body odor."),
("Works in 7 to 14 days","Out. The listing gives no number of days."),
("One bottle lasts a month","Wrong. It's 120 capsules at 2 a day, so 60 days."),
("“This is what is causing the smell”","Out. The listing doesn't name a cause."),
("“I had bad body odor”, “I finally tried it”","Out until Grace says it's true for her."),
("$40 a month on deodorant, the price, link in bio","Out. No prices, and we close in the orange cart."),
("“Game changer”","Out. It's on our banned list.")]
fl = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in FLAGS)
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AlphaFlow script angles</title>
<meta name="claude:search" content="Review page with five short video scripts for AlphaFlow chlorophyll capsules. Each script has its shot directions, caption and a copy button. It also lists which brand brief claims did not hold up. Dark green page with a photo of the jar.">
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark}}*{{box-sizing:border-box;min-width:0}}html{{scroll-padding-top:16px}}
body{{margin:0;background:#07261b;color:#eef6ef;font:17px/1.55 Outfit,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(32px,5vw,64px) max(5vw,16px)}}.band:nth-of-type(even){{background:#0c3526}}.in{{max-width:1120px;margin:auto}}
h1{{font-size:clamp(34px,6vw,52px);line-height:1.05;margin:0 0 16px;text-wrap:balance}}h2{{font-size:clamp(26px,4vw,36px);line-height:1.1;margin:0 0 12px;text-wrap:balance}}p{{margin:0 0 12px;max-width:68ch}}
.top{{padding:0;background:#0f4a34}}.top .in{{max-width:none;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)}}.top .t{{padding:clamp(28px,5vw,64px) max(5vw,16px);align-self:center}}.top img{{width:100%;height:100%;max-height:560px;object-fit:cover;display:block}}
nav{{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px}}nav a{{color:#07261b;background:#e9c766;padding:10px 14px;border-radius:8px;text-decoration:none;font-weight:600;min-height:44px}}
section[id] .in{{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.4fr);gap:clamp(20px,4vw,56px)}}
dl{{margin:16px 0}}dl div{{display:flex;gap:12px;padding:6px 0}}dt{{width:7em;color:#a9cdb6}}dd{{margin:0;font-weight:600}}
button{{font:600 17px Outfit,system-ui,sans-serif;background:#e9c766;color:#07261b;border:0;border-radius:8px;padding:12px 20px;min-height:44px;cursor:pointer}}:focus-visible{{outline:3px solid #fff;outline-offset:2px}}
ol{{margin:0;padding:0;list-style:none}}li{{padding:0 0 14px}}li p{{font-size:20px;line-height:1.35;margin:0}}small{{font-size:15px;color:#a9cdb6}}
.x{{background:#04190f;border-radius:10px;padding:16px 18px;margin-top:8px;font-size:16px}}.x p:last-child{{margin:0}}
table{{border-collapse:collapse;width:100%}}td{{padding:12px 16px 12px 0;vertical-align:top;border-top:1px solid #2b5d47}}td:first-child{{font-weight:600;width:38%}}a{{color:#e9c766}}
.big{{background:#e9c766;color:#07261b;border-radius:10px;padding:20px;margin:0 0 24px}}.big p:last-child{{margin:0}}.big a{{color:#07261b}}
@media(max-width:700px){{.top .in,section[id] .in{{grid-template-columns:minmax(0,1fr)}}.top img{{max-height:320px}}td{{display:block;width:auto!important;padding:10px 0 0}}td+td{{border:0;padding:2px 0 12px}}}}
</style></head><body>
<div class="top"><div class="in"><div class="t"><h1>Five scripts for the AlphaFlow capsules</h1><p>Grace asked for 5 angles. There's one here for each video format in the brand's brief, all written for her on camera, 21 to 25 seconds.</p><p>I'd start with number 1. It has the strongest pain. Nothing has gone to Grace or into Shot Cam.</p><nav>{nav}</nav></div><img src="jar.jpg" alt="AlphaFlow Chlorophyll Complex jar next to a glass of water"></div></div>
<div class="band"><div class="in"><h2>Check this before Grace films</h2><div class="big"><p><b>One serving has 8 mg of copper, 889% of the daily value.</b> The <a href="https://ods.od.nih.gov/factsheets/Copper-HealthProfessional/">NIH limit for adults</a> is 10 mg a day from everything they eat and take. The listing also says to ask a health professional first if you're pregnant, nursing or on prescribed medication.</p><p>Grace should know this before she takes them on camera. Script 5 shows the back of the jar, so viewers will be able to read it too.</p></div>
<p>The product is also outside Grace's three lanes (outdoors, baby and kids, home and cleaning). It has 538 sold and 4.8 stars from 94 reviews. The five reviews I could read all came from creators who got it free, so I left the stars out of the scripts. The top chlorophyll pill on TikTok Shop has 499,560 sold.</p></div></div>
{''.join(out)}
<div class="band"><div class="in"><h2>What I took out of the brand's brief</h2><table>{fl}</table><p style="margin-top:20px">The three sample scripts and the competitor videos never came through. The paste only has their titles, so I found the top chlorophyll videos myself.</p></div></div>
<div class="band"><div class="in"><h2>What I'll ask you after you've read this</h2><p>Which scripts are approved, and which one goes first.</p><p>Whether Grace has taken these herself. The “only if it's true” lines stay out until she says so.</p><p>Whether you want on-screen text. It's off for now.</p><p>Scripts 2 and 3 mention January, so they should go up in the first half of the month. Cost so far: $0.</p></div></div>
<script>{{document.querySelectorAll('button[data-n]').forEach(b=>b.onclick=async()=>{{try{{await navigator.clipboard.writeText(document.getElementById('t'+b.dataset.n).textContent);b.textContent='Copied'}}catch{{const p=document.getElementById('t'+b.dataset.n);p.hidden=false;p.style.whiteSpace='pre-wrap';b.textContent='Select the text below'}}setTimeout(()=>b.textContent='Copy script',2500)}})}}</script></body></html>"""
(J/"page/index.html").write_text(page)
