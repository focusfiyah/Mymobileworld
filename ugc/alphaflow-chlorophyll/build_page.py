import html, sys
from data import *
e = html.escape
FROM = {1:"The hook idea comes from the 2.7M view chlorophyll video. “Listen” and the close are Grace's own words from her videos.",
2:"Opens the same way as her Mute video, which sold. The lunch line comes from people who shower, put on deodorant and still worry.",
3:"“You could not pay me to drink” is how she opened her energy drink video.",
4:"People keep asking this in the comments of chlorophyll videos. The top one has 80 likes.",
5:"Built like her wag bag video with 17.4K views: “You brought the water, you brought the batteries...”"}
CAP = {int(l[1]): l[4:] for l in (J/"captions.md").read_text().splitlines() if l}
out = []
for n,(t,L) in lines().items():
    s = shots(n)
    rows = "".join(f"<li><b>{'Close' if k=='CTA' else k.capitalize()}</b><p>{e(x['line'])}</p><small>{e(x['direction'])}</small></li>" for (k,_),x in zip(L,s))
    al = "".join(f"<p>{e(x)}</p>" for _,x in ALT[n])
    full = "\n".join(l for _,l in L)
    out.append(f"""<section class="band" id="v{n}"><div class="in"><header><h2>{n}. {e(t)}</h2><p>{FROM[n]}</p>
<dl><div><dt>Length</dt><dd>about {round(words(n)/3.4)} s</dd></div><div><dt>Film it in</dt><dd>{ROOM[n]}</dd></div></dl>
<button data-n="{n}">Copy script</button></header>
<div><ol>{rows}</ol><div class="x"><p><b>Two other hooks to film</b></p>{al}<p><b>Caption:</b> {e(CAP[n])}</p><p><b>On-screen text, only if you say yes:</b> {e(TXT[n])}</p></div></div>
<pre hidden id="t{n}">{e(full)}</pre></div></section>""")
nav = "".join(f'<a href="#v{n}">{n}. {e(t)}</a>' for n,(t,_) in lines().items())
fl = ""
def sent():
    x=[q for n in lines() for q in re.split(r"(?<=[.!?])\s+"," ".join(l for _,l in lines()[n][1])) if q]
    return round(sum(len(q.split()) for q in x)/len(x))
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>AlphaFlow script angles</title>
<meta name="claude:search" content="Review page with five short video scripts for AlphaFlow chlorophyll capsules, split into hook, body and close. Each has filming directions, two spare hooks, a caption and a copy button. Dark green page with a photo of the jar.">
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
li b{{color:#e9c766;font-size:15px}}ol{{margin:0;padding:0;list-style:none}}li{{padding:0 0 14px}}li p{{font-size:20px;line-height:1.35;margin:0}}small{{font-size:15px;color:#a9cdb6}}
.x{{background:#04190f;border-radius:10px;padding:16px 18px;margin-top:8px;font-size:16px}}.x p:last-child{{margin:0}}
table{{border-collapse:collapse;width:100%}}td{{padding:12px 16px 12px 0;vertical-align:top;border-top:1px solid #2b5d47}}td:first-child{{font-weight:600;width:38%}}a{{color:#e9c766}}
.big{{background:#e9c766;color:#07261b;border-radius:10px;padding:20px;margin:0 0 24px}}.big p:last-child{{margin:0}}.big a{{color:#07261b}}
@media(max-width:700px){{.top .in,section[id] .in{{grid-template-columns:minmax(0,1fr)}}.top img{{max-height:320px}}td{{display:block;width:auto!important;padding:10px 0 0}}td+td{{border:0;padding:2px 0 12px}}}}
</style></head><body>
<div class="top"><div class="in"><div class="t"><h1>AlphaFlow scripts, rewritten in Grace's words</h1><p>These replace the first five. I read 27 of Grace's own videos before writing them, including the ones that sold.</p><p>I'd film number 1 first. Grace still has the old five, so nothing new has gone to her.</p><nav>{nav}</nav></div><img src="jar.jpg" alt="AlphaFlow Chlorophyll Complex jar next to a glass of water"></div></div>
<div class="band"><div class="in"><h2>Why the first ones sounded wrong</h2><table><tr><td>Grace, 27 videos</td><td>About 13 words a sentence. She runs thoughts together with “and”, “but” and “so”.</td></tr><tr><td>My first five</td><td>About 6 words a sentence. It sounded like a list being read out.</td></tr><tr><td>These five</td><td>About SENT words a sentence, 24 to 28 seconds, close to the length of her videos that sold.</td></tr></table></div></div>
{''.join(out)}
<div class="band"><div class="in"><h2>Before this gets filmed</h2><p>One serving has 8 mg of copper, 889% of the daily value. The <a href="https://ods.od.nih.gov/factsheets/Copper-HealthProfessional/">adult limit</a> is 10 mg a day from all food and supplements. Grace has already been told.</p><p>I dropped the “Turn the jar around” script. It told buyers to know what's inside and never mentioned the copper.</p><p>The hooks on 1, 4 and 5 are new, not from the hook library, so they need your OK. Each script has library hooks as backups.</p><p>No script says Grace has used AlphaFlow. “I want my greens” in 3 and “I love smelling good” in 5 are her opinions, so she should be fine saying them.</p><p>Cost so far: $0.</p></div></div>
<script>{{document.querySelectorAll('button[data-n]').forEach(b=>b.onclick=async()=>{{try{{await navigator.clipboard.writeText(document.getElementById('t'+b.dataset.n).textContent);b.textContent='Copied'}}catch{{const p=document.getElementById('t'+b.dataset.n);p.hidden=false;p.style.whiteSpace='pre-wrap';b.textContent='Select the text below'}}setTimeout(()=>b.textContent='Copy script',2500)}})}}</script></body></html>"""
(J/"page/index.html").write_text(page.replace("SENT",str(sent())))
