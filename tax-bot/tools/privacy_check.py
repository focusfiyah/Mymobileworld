"""No client data in git: clients/ and out/ ignored, no SSN- or EIN-shaped numbers in tracked files."""
import re, subprocess, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
gi = (root / '.gitignore').read_text() if (root / '.gitignore').exists() else ''
problems = [p for p in ('clients/', 'out/') if p not in gi]
files = subprocess.run(['git', 'ls-files', '--others', '--cached', '--exclude-standard', '.'], cwd=root, capture_output=True, text=True).stdout.split()
ssn = re.compile(r'\b\d{3}-\d{2}-\d{4}\b'); ein = re.compile(r'\b\d{2}-\d{7}\b')
for f in files:
    p = root / f
    if p.is_file() and p.suffix in ('.py', '.json', '.md', '.html', '.csv', '.sh', '.txt'):
        t = p.read_text(errors='ignore')
        if ssn.search(t) or ein.search(t):
            problems.append(f)
print('NO_PII', len(files), 'files') if not problems else print('PII_RISK', problems)
