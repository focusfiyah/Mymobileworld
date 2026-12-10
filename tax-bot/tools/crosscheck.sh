#!/usr/bin/env bash
# Runs every made-up individual client through our engine and PolicyEngine-US. Prints CROSSCHECK_OK only if every row agrees and NY tax was produced.
cd "$(dirname "$0")/.."
bash tools/pe_python.sh - <<'PY'
import json,glob
from taxbot.prepare import prepare
bad=[];n=0
for f in sorted(glob.glob('examples/*.json')):
    org=json.load(open(f))
    if 'entity_type' in org: continue
    d=prepare(org); n+=1
    for r in d['crosscheck']:
        if r['ok'] is not True: bad.append((f,r['item'],r['ours'],r['pe']))
    if org.get('state')=='NY' and not d['ny_lines']: bad.append((f,'no NY return'))
    if not d['crosscheck']: bad.append((f,'cross-check did not run',d['pe_error']))
for b in bad: print('DIFF',b)
print('CROSSCHECK_OK',n,'clients') if not bad and n else print('CROSSCHECK_FAIL',len(bad))
PY
