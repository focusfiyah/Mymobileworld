"""Builds the ONE master set (Markdown) from the round-2 pull. Work dir from env CP2_WORK (default: scratchpad r2).
Skool: classroom (10 courses), community posts + comments, files (MarkItDown). Portal: every tool's data.
Usage: python3 build_master.py   -> $CP2_WORK/out/..."""
import json,glob,os,re,html
W=os.environ.get('CP2_WORK','/tmp/claude-0/-home-user/8790296a-1c93-53a3-9f65-670d83b1e8f9/scratchpad/r2')
O=W+'/out'; os.makedirs(O+'/skool',exist_ok=True); os.makedirs(O+'/community',exist_ok=True); os.makedirs(O+'/portal',exist_ok=True)
NEW='2026-11-09'
def pm(n,lvl=0):
    if isinstance(n,list): return ''.join(pm(x,lvl) for x in n)
    if not isinstance(n,dict): return ''
    t=n.get('type');c=n.get('content') or []
    if t=='text':
        s=n.get('text','')
        for m in n.get('marks') or []:
            if m['type']=='bold': s=f'**{s}**'
            elif m['type']=='italic': s=f'*{s}*'
            elif m['type']=='link': s=f"[{s}]({(m.get('attrs') or {}).get('href','')})"
        return s
    if t=='heading': return '\n'+'#'*(2+int((n.get('attrs') or {}).get('level',2)))+' '+pm(c)+'\n'
    if t=='paragraph': return pm(c)+'\n\n'
    if t in('bulletList','orderedList'): return ''.join(('- ' if t=='bulletList' else f'{i+1}. ')+pm(x).strip()+'\n' for i,x in enumerate(c))+'\n'
    if t=='listItem': return pm(c)
    if t=='hardBreak': return '\n'
    if t=='blockquote': return '> '+pm(c).strip()+'\n\n'
    return pm(c)
def body(desc):
    if not desc: return ''
    if desc.startswith('[v2]'):
        try: return pm(json.loads(desc[4:])).strip()
        except Exception: return desc[4:]
    return desc
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')[:50]
# ---- files index (md text by file id)
fmd={}
for f in glob.glob(W+'/filesmd/*.md'): fmd[os.path.basename(f).split('__')[0]]=open(f).read()
# ---- classroom
T=json.load(open(W+'/tree.json')); L={}
for f in glob.glob(W+'/lessons/*.json'):
    r=json.load(open(f)); L[r['id']]=r
index=[];newl=[]
for k,co in enumerate(T):
    out=[f"# {co['title']}\n\nSkool classroom course `{co['name']}`, {len(co['lessons'])} lessons. Pulled 2026-11-29 (round 2).\n"]
    for les in co['lessons']:
        r=L.get(les['id'],{}); mod=r.get('module') or {}; m=mod.get('metadata',{})
        txt=body(m.get('desc',''))
        tx=''
        for p in (f"{W}/tx/{les['id']}.txt",f"{W}/loom/{(m.get('videoLink') or '').rstrip('/').split('/')[-1]}.txt"):
            if os.path.exists(p) and os.path.getsize(p)>0: tx=open(p).read(); break
        acc='' if m.get('hasAccess')==1 else '\n**Locked for Grace\'s plan (no access): text not available.**\n'
        out.append(f"\n---\n\n## {' > '.join(les['path'][1:]+[les['title']]) if len(les['path'])>1 else les['title']}\n\n*lesson id {les['id']} | created {str(les.get('createdAt'))[:10]} | updated {str(les.get('updatedAt'))[:10]}*{acc}\n\n{txt}\n")
        if tx: out.append(f"\n### Video transcript (word for word)\n\n{tx}\n")
        elif r.get('video') or m.get('videoLink'): out.append("\n*Video: no transcript.*\n")
        for x in (json.loads(m['resources']) if m.get('resources') else []):
            fid=x.get('file_id'); 
            out.append(f"\n### File: {x.get('file_name') or x.get('title')} ({x.get('title','')})\n\n"+(fmd.get(fid,'*(see Files folder; no text extracted)*') if fid else f"Link: {x.get('link') or x}")+"\n")
        isnew=(str(les.get('createdAt'))[:10]>=NEW)
        if isnew: newl.append((co['title'],les['title'],str(les.get('createdAt'))[:10]))
        index.append((co['title'],les['title'],len(txt.split()),len(tx.split()),'NEW' if isnew else ''))
    open(f"{O}/skool/{k:02d}-{slug(co['title'])}.md",'w').write('\n'.join(out))
# ---- community
P={}
for f in glob.glob(W+'/feed/p*.json'):
    for t in json.load(open(f))['postTrees']: P[t['post']['id']]=t['post']
def comments(nodes,d=0):
    s=''
    for n in nodes:
        p=n['post'];u=(p.get('user') or {}).get('name','?')
        s+=f"{'  '*d}- **{u}** ({str(p.get('created_at'))[:10]}): {html.unescape(p['metadata'].get('content','')).strip()}\n"
        s+=comments(n.get('children') or [],d+1)
    return s
posts=sorted(P.values(),key=lambda p:p['createdAt'],reverse=True)
chunk=[];ci=1;wc=0;ncm=0;newp=0
def flush():
    global chunk,ci,wc
    if chunk: open(f"{O}/community/{ci:03d}.md",'w').write(f"# Community posts, part {ci}\n\n"+'\n'.join(chunk)); ci+=1; chunk=[];wc=0
for p in posts:
    m=p['metadata'];pid=p['id']
    cf=f"{W}/comments/{pid}.json"; cm=json.load(open(cf))['comments'] if os.path.exists(cf) else []
    def cnt(ns): return sum(1+cnt(n.get('children') or []) for n in ns)
    ncm+=cnt(cm)
    pd=f"{W}/postd/{pid}.json"; att=''
    if os.path.exists(pd):
        mm=((json.load(open(pd)).get('post') or {}).get('metadata') or {})
        try: att=', '.join(a['metadata'].get('file_name','') for a in json.loads(mm.get('attachmentsData') or '[]'))
        except Exception: pass
    ptx=''
    if os.path.exists(f"{W}/tx/{pid}.txt"): ptx='\n\n**Video transcript:** '+open(f"{W}/tx/{pid}.txt").read()
    s=f"## {m.get('title','(no title)')}\n\n*{(p.get('user') or {}).get('name','?')} | {p['createdAt'][:10]} | {m.get('upvotes',0)} upvotes | {m.get('comments',0)} comments | id {pid}"+(' | NEW' if p['createdAt'][:10]>=NEW else '')+f"*\n\n{html.unescape(m.get('content','')).strip()}"+(f"\n\nAttachments: {att}" if att else '')+ptx+("\n\n**Comments:**\n\n"+comments(cm) if cm else '')+'\n\n---\n'
    if p['createdAt'][:10]>=NEW: newp+=1
    chunk.append(s); wc+=len(s.split())
    if wc>60000: flush()
flush()
# ---- portal
A={u.split('.com')[1]:json.loads(t) for u,t in json.load(open(W+'/portal/api.json')).items()}
def blocks(bs):
    s=''
    for b in bs or []:
        if isinstance(b,str): s+=b+'\n\n'
        elif isinstance(b,dict):
            for k,v in b.items(): s+=(f"**{k}:** {v}\n" if isinstance(v,str) else f"**{k}:** {json.dumps(v,ensure_ascii=False)}\n")
            s+='\n'
    return s
tm=A['/api/portal/challenge/templates']
o=[f"# Script Bank ({len(tm['templates'])} templates)\n\nFrom mycreatorpathway.com/portal/challenge. Updated {tm.get('updatedAt')}.\n"]
for t in tm['templates']:
    o.append(f"\n---\n\n## {t['n']}. {t['name']}\n\n*{t.get('tagline','')}* | best for: {t.get('bestFor','')} | good for: {t.get('goodFor','')} | categories: {', '.join(t.get('categories') or [])} | added {t.get('addedOn','')}\n\n"
      f"**Concept**\n\n"+'\n'.join('- '+x if isinstance(x,str) else '- '+json.dumps(x,ensure_ascii=False) for x in t.get('concept') or [])+"\n\n**Formula**\n\n"+'\n'.join('- '+x if isinstance(x,str) else '- '+json.dumps(x,ensure_ascii=False) for x in t.get('formula') or [])+f"\n\n**Example**\n\n{json.dumps(t.get('example'),ensure_ascii=False,indent=1)}\n\n**How to film:** {t.get('film','')}\n")
open(O+'/portal/script-bank.md','w').write(''.join(o))
ul=A['/api/portal/ugc/lessons']; o=['# UGC lessons (portal)\n']
for sec in ('ugc','trybe','trybe_full'):
    o.append(f"\n## Section: {sec}\n")
    for l in ul[sec]: o.append(f"\n### {l['title']}\n\n{blocks(l.get('blocks'))}")
o.append('\n## Trybe next steps\n\n'+json.dumps(ul['trybe_next'],ensure_ascii=False,indent=1))
open(O+'/portal/ugc-lessons.md','w').write(''.join(o))
st=A['/api/portal/ugc/styles']; o=['# UGC Styles (12)\n\n'+json.dumps(st['steps'],ensure_ascii=False)+'\n']
for s in st['styles']: o.append(f"\n---\n\n## {s['name']}\n\n{s['line']}\n\n**When:** {s['when']}\n\n**Film:** {json.dumps(s['film'],ensure_ascii=False)}\n\n**Angles:** {json.dumps(s['angles'],ensure_ascii=False)}\n\n**Hooks:** {json.dumps(s['hooks'],ensure_ascii=False)}\n\n**Template:** {json.dumps(s['template'],ensure_ascii=False)}\n\n**Examples:** {json.dumps(s['examples'],ensure_ascii=False)}\n")
open(O+'/portal/ugc-styles.md','w').write(''.join(o))
h=A['/api/portal/hooks']; o=[f"# Hook Library (portal)\n\nTotal in library {h['total']} (viral {h['counts']['viral']}, product {h['counts']['product']}, if-you {h['counts']['ifyou']}, curiosity {h['counts']['curiosity']}); Grace's plan unlocks {sum(len(v) for v in h['books'].values())} in 4 books of 10 plus {len(h['hooks'])} evergreen hooks. Locked: {h['locked']}.\n\n## Evergreen hooks\n"]
for x in h['hooks']: o.append(f"\n- [{x['category']}] {x['text'].strip()}  \n  template: {x['template']}  | {x.get('views')} views | @{x.get('author')} | {x.get('url')}\n")
for b,v in h['books'].items(): o.append(f"\n## Book: {b}\n\n"+'\n'.join('- '+(json.dumps(i,ensure_ascii=False) if not isinstance(i,str) else i) for i in v)+'\n')
open(O+'/portal/hook-library.md','w').write(''.join(o))
tp=A['/api/portal/ugc/templates']; o=['# Answer a Brand (reply templates)\n\n'+json.dumps(tp['doc'],ensure_ascii=False,indent=1)+'\n\n## Rules\n']
for r in tp['rules']: o.append(f"\n### {r['n']}. {r['title']}\n\n{blocks(r.get('blocks') or [r])}")
for pt in tp['parts']: o.append(f"\n## Part {pt['n']}: {pt['title']}\n\n{json.dumps(pt['scenarios'],ensure_ascii=False,indent=1)}\n")
o.append('\n## Guide: what brands say and how to answer\n\n'+'\n'.join(f"- **{g['says']}** -> {json.dumps(g['answer'],ensure_ascii=False)} (to: {g['to']})" for g in tp['guide']))
o.append('\n\n## Checklist\n\n'+'\n'.join('- '+(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False)) for x in tp['checklist'])+'\n\n## Final\n\n'+'\n'.join('- '+(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False)) for x in tp['final']))
open(O+'/portal/answer-a-brand.md','w').write(''.join(o))
rm=A['/api/portal/roadmap-new']; txt=re.sub(r'<[^>]+>','\n',rm.get('html',''))
open(O+'/portal/roadmap-grace.md','w').write('# Grace roadmap (portal)\n\n'+html.unescape(re.sub(r'\n\s*\n+','\n\n',txt)))
pg=json.load(open(W+'/portal/pages.json')); o=['# Portal pages (visible text)\n']
for u,v in pg.items(): o.append(f"\n---\n\n## {u}\n\n{v.get('text','')}\n")
open(O+'/portal/pages-text.md','w').write(''.join(o))
open(O+'/portal/grace-account-data.json','w').write(json.dumps({k:A[k] for k in ('/api/pathway/answers','/api/pathway/interview','/api/portal/ugc/portfolio-review')},ensure_ascii=False,indent=1))
# ---- INDEX
tot=sum(1 for _ in L)
ix=[f"# Creator Pathway master index (pulled 2026-11-29)\n\nOne set from two sites: skool.com/creator-pathway-9391 (classroom, community, files) and mycreatorpathway.com/portal (Grace's tools). Items marked NEW were created on or after {NEW} (the first pull).\n\n## Classroom ({tot} lessons)\n\n| course | lesson | text words | transcript words | |\n|---|---|---|---|---|\n"]
ix+= [f"| {a} | {b} | {c} | {d} | {e} |\n" for a,b,c,d,e in index]
ix.append(f"\n## Community\n\n{len(P)} posts, {ncm} comments in out/community/*.md ({newp} posts since {NEW}).\n\n## Portal\n\nscript-bank.md ({len(tm['templates'])} templates), ugc-lessons.md, ugc-styles.md, hook-library.md, answer-a-brand.md, roadmap-grace.md, pages-text.md, grace-account-data.json.\n\n## New lessons since {NEW}\n\n"+'\n'.join(f"- {a} > {b} ({c})" for a,b,c in newl)+'\n')
open(O+'/INDEX.md','w').write(''.join(ix))
json.dump({'lessons':tot,'posts':len(P),'comments':ncm,'newposts':newp,'newlessons':len(newl)},open(O+'/stats.json','w'))
print(json.load(open(O+'/stats.json')))
