import html,datetime
from scripts import V
why=["Fits your sellers audience.","Fits your sellers audience. Happened 23 November: the check caught an Indian accent.","Fits your sellers audience. Happened 24 November.","Off your sellers lane. The fix is sent but not tested, and the script says so.","Off your sellers lane. The episode is the 10:34 rebuild waiting for you."]
o='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Azariah calls me: 5 scripts</title><meta name="claude:search" content="Five short video scripts where an AI assistant phones its owner with real news. A dark one-page review sheet with shot notes."><style>:root{color-scheme:dark}body{margin:0;background:#0d1117;color:#e6edf3;font:17px/1.5 system-ui,sans-serif}main{max-width:640px;margin:auto;padding:20px 16px 60px}h1{font-size:25px}h2{font-size:19px;margin-top:28px}.c{background:#161b22;border:1px solid #30363d;border-radius:10px;padding:10px 14px}p{margin:8px 0}b.a{color:#6cb6ff}b.r{color:#7ee787}small{color:#9da7b3}</style></head><body><main><h1>"Azariah calls me": 5 scripts</h1>
<p>About 20 to 30 seconds each. Every piece of news really happened.</p>
<p><b>How we film it, $0:</b> you shoot on your phone, playing an "Azariah is calling" screen that I make. I add the screen recordings and a free voice for Azariah. Your lines are your own voice.</p>
'''
for i,(n,h,shot,lines) in enumerate(V):
    o+=f'<h2>{i+1}. {n}</h2><small>{why[i]}</small><p><small><b>Shots:</b> {html.escape(shot)}</small></p><div class="c">'
    for w,l in lines: o+=f'<p><b class="{"a" if w=="A" else "r"}">{"Azariah" if w=="A" else "You"}:</b> {html.escape(l)}</p>'
    o+='</div>'
o+='<h2>Order</h2><p>Start with 2 (wrong accent), then 1 and 3. Keep 4 and 5 as spares, because your account works best with one audience.</p><p><small>Checks: all five opening lines pass the hook score (52 to 87 out of 100), reading level under grade 2.</small></p></main></body></html>'
open('review.html','w').write(o)
