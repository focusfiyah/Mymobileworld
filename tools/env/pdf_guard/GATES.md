# GATES: MarkItDown guard in every session (Ralph 2026-12-11)

- [ ] G1: guard passes all tests on the source copy (Read, Bash, Drive, fail-open, user settings, idempotent)
  CHECK: python3 tools/env/pdf_guard/test_pdf_guard.py /home/user/claude-skills/skills/markitdown/scripts/read_guard.py
  EXPECT: PDF_GUARD_TESTS_OK
- [ ] G2: the deployed copies in Mymobileworld, Dayone-ai, jean-rameau and tax-bot equal the source
  CHECK: cmp /home/user/claude-skills/skills/markitdown/scripts/read_guard.py .claude/skills/markitdown/scripts/read_guard.py && cmp /home/user/claude-skills/skills/markitdown/scripts/read_guard.py /home/user/Dayone-ai/.claude/skills/markitdown/scripts/read_guard.py && cmp /home/user/claude-skills/skills/markitdown/scripts/read_guard.py /home/user/jean-rameau/.claude/skills/markitdown/scripts/read_guard.py && cmp /home/user/claude-skills/skills/markitdown/scripts/read_guard.py /home/user/tax-bot/.claude/skills/markitdown/scripts/read_guard.py && echo COPIES_SAME
  EXPECT: COPIES_SAME
- [ ] G3: all four repos' settings run the guard on Read, Bash and Drive, plus the Drive type recorder
  CHECK: python3 -c "import json;[(lambda h:(any('read_guard' in json.dumps(g) and 'Bash' in g['matcher'] and 'Read' in g['matcher'] and 'Google_Drive' in g['matcher'] for g in h['PreToolUse']) and any('read_guard' in json.dumps(g) for g in h['PostToolUse'])) or exit(1))(json.load(open(p))['hooks']) for p in ['.claude/settings.json','/home/user/Dayone-ai/.claude/settings.json','/home/user/jean-rameau/.claude/settings.json','/home/user/tax-bot/.claude/settings.json']];print('WIRED_4')"
  EXPECT: WIRED_4
- [ ] G4: this container's user settings carry the guard (written by user_hooks.py)
  CHECK: python3 -c "import json,os;h=json.load(open(os.path.expanduser('~/.claude/settings.json')))['hooks'];print('USER_WIRED' if any('read_guard' in json.dumps(g) and 'Bash' in g.get('matcher','') for g in h.get('PreToolUse',[])) and any('read_guard' in json.dumps(g) for g in h.get('PostToolUse',[])) else 'MISSING')"
  EXPECT: USER_WIRED
- [ ] G5: the environment setup script runs user_hooks.py at startup
  MANUAL: get_environment 2026-12-11 shows "python3 Mymobileworld/tools/env/user_hooks.py" in My World's setup script
- [ ] G6: live in a /home/user session: Read PDF, pdftotext PDF and Drive read of a PDF refused; .md read after md.sh
  MANUAL: done in session 01Y1Pt3pSyFR7Y67Kr37o4KH 2026-12-11 (all three refused, MD_OK then "already converted" pointer)
- [ ] G7: rule text updated in working-rules, Dayone-ai CLAUDE.md and the memory files of both repos
  CHECK: grep -l "Enforced in every session" rules/working-rules.md /home/user/Dayone-ai/CLAUDE.md handoff/REMEMBER_ME.txt handoff/GLOBAL_MEMORY.md handoff/CLAUDE_PREFERENCES.txt /home/user/Dayone-ai/handoff/REMEMBER_ME.txt | wc -l
  EXPECT: ^6$
- [ ] G8: live doc points to the new id
  CHECK: cat handoff/LIVE_DOC.txt
  EXPECT: ^1Wj-41y-W9ft7Kx3V5xYCuuO2T2fxjw1KF-kBh2ubdyI
- [ ] G9: tax-bot keeps working: its tests, privacy check and the OpenTax draft gate (now through MarkItDown)
  CHECK: cd /home/user/tax-bot && bash tools/run_tests.sh 2>&1 | tail -1 && python3 tools/privacy_check.py | tail -1 && grep -c "md.sh out/gate_ot" GATES-opentax.md
  EXPECT: TESTS_OK[\s\S]*NO_PII[\s\S]*^1$
- [ ] G10: a grep that only mentions pdftotext/.pdf is not blocked; pdftotext on an unconverted PDF is
  MANUAL: live in session 01Y1Pt3pSyFR7Y67Kr37o4KH 2026-12-11 (grep returned 1; pdftotext on out/gate_ot/copy.pdf refused)
