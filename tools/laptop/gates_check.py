"""Checks for GATES.md (laptop workshop rule, 2026-12-04). usage: python3 gates_check.py G1|G2|G3|G4|G7"""
import sys, re, filecmp, subprocess, pathlib
H = pathlib.Path(__file__).parent
M, D = pathlib.Path('/home/user/Mymobileworld'), pathlib.Path('/home/user/Dayone-ai')
g = sys.argv[1]
if g == 'G1':
    t = (H / 'README.md').read_text()
    assert all(k in t for k in ['Laptop handoff', 'laptop done', 'LAPTOP CARD', 'Google Drive for desktop'])
elif g == 'G2':
    for r in (M, D): assert 'Laptop workshop' in (r / 'CLAUDE.md').read_text(), r
elif g == 'G3':
    for r in (M, D):
        h = r / 'handoff'
        for f in ['REMEMBER_ME.txt', 'REMEMBER_ME_paste.txt', 'GLOBAL_MEMORY.md', 'CLAUDE_PREFERENCES.txt']:
            assert 'Laptop workshop' in (h / f).read_text(), h / f
        s = (h / 'MEMORY_SHORT.txt').read_text()
        assert 'laptop' in s.lower() and len(s) <= 2000, (h, len(s))
        assert filecmp.cmp(h / 'REMEMBER_ME.txt', h / 'REMEMBER_ME_paste.txt', shallow=False), h
elif g == 'G4':
    assert re.search(r'Drive folder id: [A-Za-z0-9_-]{20,}', (H / 'README.md').read_text())
elif g == 'G7':
    for r in (M, D):
        subprocess.run(['git', '-C', str(r), 'fetch', '-q', 'origin', 'main'], check=True)
        assert 'Laptop workshop' in subprocess.run(['git', '-C', str(r), 'show', 'origin/main:CLAUDE.md'], capture_output=True, text=True, check=True).stdout, r
print(g + '_PASSED')
