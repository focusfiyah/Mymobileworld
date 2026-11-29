"""Gate checks for Creator Pathway round 2. Usage: python3 verify.py <gate>. Work dir: env CP2_WORK."""
import json,os,sys,glob,re
W=os.environ.get('CP2_WORK','/tmp/claude-0/-home-user/8790296a-1c93-53a3-9f65-670d83b1e8f9/scratchpad/r2')
REPO=os.environ.get('CP2_REPO','/home/user/Mymobileworld')
g=sys.argv[1];bad=[]
def J(p): return json.load(open(p))
if g=='skool_tree':
    T=J(W+'/tree.json')
    if len(T)<10: bad.append(f'{len(T)} courses')
    for t in T:
        if len(t['lessons'])!=t['numModules']: bad.append(f"{t['title']} {len(t['lessons'])}/{t['numModules']}")
    if sum(len(t['lessons']) for t in T)<237: bad.append('lessons<237')
elif g=='skool_content':
    T=J(W+'/tree.json'); n=0
    for t in T:
        for l in t['lessons']:
            p=f"{W}/lessons/{l['id']}.json"
            if not os.path.exists(p): bad.append('nolesson '+l['title']); continue
            r=J(p)
            if r.get('err'): bad.append('err '+l['title']); continue
            m=r['module']['metadata']
            if m.get('hasAccess')!=1: continue  # locked (Pro): stated, not bypassed
            if r.get('video') and not (os.path.exists(f"{W}/tx/{l['id']}.txt") and os.path.getsize(f"{W}/tx/{l['id']}.txt")>=10): bad.append('notx '+l['title'])
            if m.get('videoLink') and not os.path.exists(f"{W}/loom/{m['videoLink'].rstrip('/').split('/')[-1]}.txt"): bad.append('noloom '+l['title'])
            for x in (json.loads(m['resources']) if m.get('resources') else []):
                fid=x.get('file_id')
                if fid and not [f for f in os.listdir(W+'/files') if f.startswith(fid)]: bad.append('nofile '+str(x.get('file_name')))
elif g=='community':
    P=set()
    for f in glob.glob(W+'/feed/p*.json'):
        for t in J(f)['postTrees']: P.add(t['post']['id'])
    if len(P)<2400: bad.append(f'{len(P)} posts')
    miss=[]
    for f in glob.glob(W+'/feed/p*.json'):
        for t in J(f)['postTrees']:
            if int(t['post']['metadata'].get('comments') or 0)>0 and not os.path.exists(f"{W}/comments/{t['post']['id']}.json"): miss.append(t['post']['id'])
    if miss: bad.append(f'{len(miss)} posts without comments file')
elif g=='portal':
    pg=J(W+'/portal/pages.json'); ap=J(W+'/portal/api.json')
    if len(pg)<20: bad.append(f'{len(pg)} pages')
    bad+=[u for u,v in pg.items() if v.get('err')]
    if len(ap)<12: bad.append(f'{len(ap)} api responses')
elif g=='whatsnew':
    p=W+'/out/INDEX.md'
    if not os.path.exists(p) or 'New lessons since' not in open(p).read(): bad.append('INDEX has no whats-new section')
elif g=='master':
    for p in ['INDEX.md','skool/01-tiktok-shop.md','skool/05-script-templates.md','community/001.md','portal/script-bank.md','portal/hook-library.md']:
        if not os.path.exists(f'{W}/out/{p}') or os.path.getsize(f'{W}/out/{p}')<2000: bad.append(p)
    s=J(W+'/out/stats.json')
    if s['lessons']<237 or s['posts']<2400: bad.append(str(s))
    if not os.path.exists(W+'/drive_upload.json'): bad.append('no drive_upload.json (Drive link record)')
elif g=='analysis':
    fs=[x for x in glob.glob(W+'/findings/*.md') if os.path.getsize(x)>2500]
    if len(fs)<10: bad.append(f'{len(fs)} findings files >2.5KB (need 10)')
    a=open(REPO+'/research/creator-pathway/ANALYSIS.md').read()
    if '## Round 3' not in a: bad.append('ANALYSIS.md has no Round 3 section')
elif g=='used':
    p=REPO+'/research/creator-pathway/round2/USED.md'
    if not os.path.exists(p): bad.append('no USED.md')
    else:
        rows=[l for l in open(p) if l.startswith('| ') and not l.startswith('| item') and not l.startswith('|--')]
        if len(rows)<8: bad.append(f'only {len(rows)} used rows')
        for l in rows:
            cells=[c.strip() for c in l.strip().strip('|').split('|')]
            f=cells[2].split(':')[0].strip()
            if not os.path.exists(os.path.join(REPO,f)) and not os.path.exists(f): bad.append('missing file '+f)
else: print('unknown gate'); sys.exit(2)
print('\n'.join(map(str,bad[:25])))
print(f'{g.upper()}_OK' if not bad else f'{g.upper()}_FAIL {len(bad)}')
sys.exit(1 if bad else 0)
