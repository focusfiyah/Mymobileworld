"""Full Script Bank (portal /portal/challenge) as readable Markdown + HTML: every field of every template.
Reads $CP2_WORK/portal/api.json (the /api/portal/challenge/templates response). Output: $CP2_WORK/out/portal/script-bank-FULL.md and .html"""
import json,os,html
W=os.environ.get('CP2_WORK','/tmp/claude-0/-home-user/8790296a-1c93-53a3-9f65-670d83b1e8f9/scratchpad/r2')
a=json.load(open(W+'/portal/api.json'))
T=json.loads(a['https://www.mycreatorpathway.com/api/portal/challenge/templates'])['templates']
SRC={'trendhack':'TrendHack Picks','nati':"Nati's Viral Templates",'founders':'Founding Member Templates','gibran':'Evergreen Templates','evergreen':'Evergreen Templates'}
def L(x):
    if isinstance(x,str): return x
    return json.dumps(x,ensure_ascii=False)
def bul(xs): return '\n'.join('- '+L(x) for x in xs)+'\n' if xs else ''
def tpl(t):
    o=[f"\n---\n\n## {t['n']}. {t['name']}\n"]
    o.append(f"*{t.get('tagline','')}*\n\nBest for: **{t.get('bestFor','')}** | Good for: {t.get('goodFor','')} | Source: {SRC.get(t.get('source'),t.get('source'))} | Added {t.get('addedOn','')} | Categories: {', '.join(t.get('categories') or []) or 'none'}\n")
    if t.get('concept'): o.append('\n### The idea\n\n'+'\n\n'.join(t['concept'])+'\n')
    if t.get('formula'): o.append('\n### The formula (parts in order)\n\n'+'\n'.join(f'{i+1}. {x}' for i,x in enumerate(t['formula']))+'\n')
    if t.get('architecture'): o.append('\n### Architecture\n\n'+L(t['architecture'])+'\n')
    if t.get('fillIn'): o.append('\n### Fill it in\n\n'+t['fillIn']+'\n')
    for s in t.get('steps') or []:
        o.append(f"\n**{s.get('title','')}**\n\n{s.get('lead','')}\n")
        if s.get('lines'): o.append('\nTemplate lines:\n'+bul(s['lines']))
        if s.get('examples'): o.append('\nExamples:\n'+bul(s['examples']))
        for k,v in s.items():
            if k not in('title','lead','lines','examples') and v: o.append(f"\n{k}: {L(v)}\n")
    ex=t.get('example') or {}
    if ex:
        o.append('\n### Example script\n\n'+' | '.join(f"{k}: {ex[k]}" for k in ex if k!='lines' and ex[k])+'\n')
        if ex.get('lines'): o.append('\n'+bul(ex['lines']))
    if t.get('why'):
        o.append('\n### Why it works\n')
        for w in t['why']: o.append(f"\n**{w.get('title','')}**\n\n"+'\n'.join(w.get('lines') or [])+'\n')
    if t.get('takeaway'): o.append('\n### Takeaway\n\n'+'\n\n'.join(t['takeaway'])+'\n')
    if t.get('watch'):
        o.append('\n### Watch it work (the real videos this came from)\n')
        for w in t['watch']: o.append(f"- {w.get('handle') or w.get('creator')}: {w.get('views'):,} views, first line \"{w.get('firstLine','')}\" {w.get('url','')}\n" if isinstance(w.get('views'),int) else f"- {L(w)}\n")
    if t.get('film'): o.append('\n### Before you film\n\n'+L(t['film'])+'\n')
    if t.get('checklist'):
        o.append(f"\n### Checklist\n\n{t.get('checklistLead','')}\n\n"+'\n'.join(f"- [ ] **{c.get('title','')}** {c.get('line','')}" for c in t['checklist'])+'\n')
    if t.get('bank'): o.append('\n### Bank\n\n'+L(t['bank'])+'\n')
    return ''.join(o)
groups={}
for t in T: groups.setdefault(t.get('source'),[]).append(t)
head=f"# The Script Bank (everything, {len(T)} templates)\n\nFrom mycreatorpathway.com/portal/challenge, Grace's login, pulled 2026-11-29. Every field of every template: idea, formula, fill-in lines with examples, example script, why it works, takeaway, the real videos it came from (views), checklist.\n\n## Contents\n\n"
toc=''
for g,ts in groups.items(): toc+=f"**{SRC.get(g,g)}** ({len(ts)}): "+'; '.join(f"{t['n']}. {t['name']}" for t in ts)+'\n\n'
body=''.join(tpl(t) for t in sorted(T,key=lambda x:x['n']))
open(W+'/out/portal/script-bank-FULL.md','w').write(head+toc+body)
print(len(T),'templates',len(head+toc+body.split()) if False else len((head+toc+body).split()),'words')
