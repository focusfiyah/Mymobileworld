"""Write Ralph's user-level Claude Code hooks into ~/.claude/settings.json (idempotent). Run by the cloud environment's
setup script (Ralph 2026-11-14 weekly audit): sessions that open across all repos (/home/user) skip each repo's own
SessionStart hooks, so playwright, camofox, broll and the Telegram hello never ran there. In-repo sessions keep using
the repo hooks (the command exits at once there, so nothing runs twice).
2026-12-11 (Ralph: "any PDF comes along, it's not being touched by a session until it's converted into a markdown"):
the MarkItDown guard (markitdown skill scripts/read_guard.py) now runs in every session too, not only in
Mymobileworld, Dayone-ai and jean-rameau; before this, sessions at /home/user, claude-skills and the vault read PDFs.

  python3 Mymobileworld/tools/env/user_hooks.py     -> USER_HOOKS_OK
"""
import json, os

HOOKS = "/home/user/Mymobileworld/.claude/hooks"
SKIP_OWN = 'case "$CLAUDE_PROJECT_DIR" in /home/user/Mymobileworld*|/home/user/Dayone-ai*) exit 0;; esac; '
# Repos whose own .claude/settings.json already runs the guard (no double run there)
GUARD_OWN = ('case "$CLAUDE_PROJECT_DIR" in /home/user/Mymobileworld*|/home/user/Dayone-ai*|/home/user/jean-rameau*|/home/user/tax-bot*) '
             'exit 0;; esac; ')
GUARD = (GUARD_OWN + 'for f in /home/user/Mymobileworld/.claude/skills/markitdown/scripts/read_guard.py '
         '/home/user/Dayone-ai/.claude/skills/markitdown/scripts/read_guard.py; do '
         '[ -f "$f" ] && exec python3 "$f"; done; true')
# event -> list of (matcher or None, command)
WANT = {
    "UserPromptSubmit": [(None, f'f={HOOKS}/context_watch.py; [ -f "$f" ] && python3 "$f" || true')],
    "SessionStart": [(None, SKIP_OWN +
                      'for h in browser_setup camofox_setup broll_setup telegram_hello; do '
                      f'f={HOOKS}/$h.sh; [ -f "$f" ] && CLAUDE_PROJECT_DIR=/home/user/Mymobileworld bash "$f"; done; true')],
    "PreToolUse": [("Read|Bash|mcp__Google_Drive__read_file_content", GUARD)],
    "PostToolUse": [("mcp__Google_Drive__.*", GUARD)],
}
p = os.path.expanduser("~/.claude/settings.json")
os.makedirs(os.path.dirname(p), exist_ok=True)
d = json.load(open(p)) if os.path.exists(p) else {}
for event, wanted in WANT.items():
    groups = d.setdefault("hooks", {}).setdefault(event, [])
    for matcher, cmd in wanted:
        if cmd == GUARD:   # drop an older guard entry whose command text changed
            groups[:] = [g for g in groups if not any("read_guard.py" in h.get("command", "") and h.get("command") != cmd
                                                      for h in g.get("hooks", []))]
        if cmd not in [h.get("command") for g in groups for h in g.get("hooks", [])]:
            g = {"hooks": [{"type": "command", "command": cmd, "timeout": 10} if matcher else
                           {"type": "command", "command": cmd}]}
            if matcher:
                g = {"matcher": matcher, **g}
            groups.append(g)
json.dump(d, open(p, "w"), indent=2)
print("USER_HOOKS_OK")
