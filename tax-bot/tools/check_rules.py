"""Every 2026 number in taxbot/rules_2026.py must carry a source link."""
import sys
sys.path.insert(0, '.')
from taxbot.rules_2026 import R
bad = [k for k, (val, src) in R.items() if not (isinstance(src, str) and ('irs.gov' in src or 'law.cornell.edu' in src or 'ssa.gov' in src))]
print('RULES_SOURCED', len(R)) if not bad else print('UNSOURCED', bad)
