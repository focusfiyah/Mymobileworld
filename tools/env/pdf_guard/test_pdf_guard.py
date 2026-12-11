"""Tests for the MarkItDown guard (Ralph 2026-12-11: no session touches a PDF until it is converted).

  python3 tools/env/pdf_guard/test_pdf_guard.py [GUARD_PATH]   -> PDF_GUARD_TESTS_OK
Runs the guard with a temporary HOME, so the real ~/.cache/markitdown log is untouched.
"""
import json, os, subprocess, sys, tempfile

GUARD = sys.argv[1] if len(sys.argv) > 1 else "/home/user/claude-skills/skills/markitdown/scripts/read_guard.py"
USER_HOOKS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "user_hooks.py")
home = tempfile.mkdtemp()
work = tempfile.mkdtemp()
env = dict(os.environ, HOME=home)
pdf = os.path.join(work, "spec sheet.pdf"); open(pdf, "w").write("%PDF-1.4\n")
fails = []


def run(payload, cmd=None, extra_env=None):
    e = dict(env, **(extra_env or {}))
    args = cmd or [sys.executable, GUARD]
    r = subprocess.run(args, input=json.dumps(payload), capture_output=True, text=True, env=e)
    return r.stdout.strip()


def pre(tool, inp):
    return run({"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": inp, "cwd": work})


def check(name, out, want_deny, word=None):
    denied = '"deny"' in out
    if denied != want_deny or (word and word not in out):
        fails.append(f"{name}: got {out[:160]!r}")


def log(status, src, out):
    os.makedirs(os.path.join(home, ".cache/markitdown"), exist_ok=True)
    open(os.path.join(home, ".cache/markitdown/log.tsv"), "a").write(f"{status}\t{src}\t{out}\n")


# Read
check("read unconverted pdf", pre("Read", {"file_path": pdf}), True, "md.sh")
check("read docx", pre("Read", {"file_path": os.path.join(work, "a.docx")}), True)
check("read md", pre("Read", {"file_path": os.path.join(work, "a.md")}), False)
check("read png", pre("Read", {"file_path": os.path.join(work, "a.png")}), False)
# Bash
check("pdftotext", pre("Bash", {"command": f'pdftotext "{pdf}" -'}), True)
check("cat relative", pre("Bash", {"command": "cat 'spec sheet.pdf'"}), True)
check("python fitz", pre("Bash", {"command": f"python3 -c \"import fitz; fitz.open('{work}/b.pdf')\""}), True)
check("python docx", pre("Bash", {"command": "python3 -c \"from docx import Document; Document('c.docx')\""}), True)
check("pdftoppm pages", pre("Bash", {"command": f"pdftoppm -png '{pdf}' page"}), True)
check("md.sh allowed", pre("Bash", {"command": f"bash md.sh '{pdf}' out.md"}), False)
check("cp allowed", pre("Bash", {"command": f"cp '{pdf}' /tmp/x/"}), False)
check("upload allowed", pre("Bash", {"command": f"curl -F file=@'{pdf}' https://example.com"}), False)
check("plain bash", pre("Bash", {"command": "git log | head -5"}), False)
check("grep pattern", pre("Bash", {"command": "grep -rn 'pdftotext\\|\\.pdf' GATES*.md"}), False)
check("grep for pdf file", pre("Bash", {"command": f"grep -c x '{pdf}'"}), False)
check("ls pdfs", pre("Bash", {"command": "ls *.pdf | head"}), False)
check("timeout pdftotext", pre("Bash", {"command": f"timeout 60 pdftotext -layout '{pdf}' - | grep Total"}), True)
check("tesseract", pre("Bash", {"command": f"cd {work} && tesseract 'spec sheet.pdf' out"}), True)
check("python heredoc fitz", pre("Bash", {"command": f"python3 - <<'X'\nimport fitz\nprint(fitz.open('{work}/b.pdf')[0].get_text())\nX"}), True)
check("python no doc lib", pre("Bash", {"command": f"python3 tools/redact.py '{pdf}' out"}), False)
orig = os.path.join(work, "clients/C09/originals/w2.pdf")
check("tax original read", pre("Read", {"file_path": orig}), True, "redact.py")
check("tax original no md.sh hint", pre("Read", {"file_path": orig}), True, "Never convert")
check("docx name no reader", pre("Bash", {"command": "mv a.docx b.docx"}), False)
# After conversion: Read points to the .md; EMPTY (scanned) and LOOK let it through
log("OK", os.path.realpath(pdf), "/x/spec.md")
check("read converted", pre("Read", {"file_path": pdf}), True, "/x/spec.md")
scan = os.path.join(work, "scan.pdf"); log("EMPTY", os.path.realpath(scan), "/x/scan.md")
check("read scanned", pre("Read", {"file_path": scan}), False)
check("pdftoppm scanned", pre("Bash", {"command": f"pdftoppm -png {scan} p"}), False)
# Drive: types learned from any Drive tool result (JSON inside a text block)
files = {"files": [{"id": "PDF1", "mimeType": "application/pdf"},
                   {"id": "DOC1", "mimeType": "application/vnd.google-apps.document"},
                   {"id": "XLS1", "mimeType": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"}]}
run({"hook_event_name": "PostToolUse", "tool_name": "mcp__Google_Drive__search_files", "tool_input": {},
     "tool_response": [{"type": "text", "text": json.dumps(files)}], "cwd": work})
check("drive pdf", pre("mcp__Google_Drive__read_file_content", {"fileId": "PDF1"}), True, "download_file_content")
check("drive xlsx", pre("mcp__Google_Drive__read_file_content", {"fileId": "XLS1"}), True)
check("drive gdoc", pre("mcp__Google_Drive__read_file_content", {"fileId": "DOC1"}), False)
check("drive unknown 1st", pre("mcp__Google_Drive__read_file_content", {"fileId": "UNK"}), True, "get_file_metadata")
check("drive unknown 2nd", pre("mcp__Google_Drive__read_file_content", {"fileId": "UNK"}), False)
check("drive pdf again", pre("mcp__Google_Drive__read_file_content", {"fileId": "PDF1"}), True)
# Broken input fails open
r = subprocess.run([sys.executable, GUARD], input="not json", capture_output=True, text=True, env=env)
if r.returncode or r.stdout.strip():
    fails.append("bad input did not fail open")
# user_hooks.py writes the guard into user settings; the command skips the two repos that carry their own copy
subprocess.run([sys.executable, USER_HOOKS], env=env, check=True, capture_output=True)
s = json.load(open(os.path.join(home, ".claude/settings.json")))["hooks"]
pre_g = [g for g in s.get("PreToolUse", []) if "read_guard.py" in json.dumps(g)]
post_g = [g for g in s.get("PostToolUse", []) if "read_guard.py" in json.dumps(g)]
if not (pre_g and "Bash" in pre_g[0]["matcher"] and "Read" in pre_g[0]["matcher"] and post_g):
    fails.append("user settings missing the guard")
else:
    sh = ["bash", "-c", pre_g[0]["hooks"][0]["command"]]
    p = {"hook_event_name": "PreToolUse", "tool_name": "Read", "tool_input": {"file_path": "/home/user/z.pdf"}}
    check("user hook at /home/user", run(p, sh, {"CLAUDE_PROJECT_DIR": "/home/user"}), True)
    check("user hook in claude-skills", run(p, sh, {"CLAUDE_PROJECT_DIR": "/home/user/claude-skills"}), True)
    check("user hook skips jean-rameau", run(p, sh, {"CLAUDE_PROJECT_DIR": "/home/user/jean-rameau"}), False)
    check("user hook skips tax-bot", run(p, sh, {"CLAUDE_PROJECT_DIR": "/home/user/tax-bot"}), False)
    check("user hook skips Mymobileworld", run(p, sh, {"CLAUDE_PROJECT_DIR": "/home/user/Mymobileworld"}), False)
subprocess.run([sys.executable, USER_HOOKS], env=env, check=True, capture_output=True)  # idempotent
s2 = json.load(open(os.path.join(home, ".claude/settings.json")))["hooks"]
if len(s2["PreToolUse"]) != len(s["PreToolUse"]) or len(s2["PostToolUse"]) != len(s["PostToolUse"]):
    fails.append("user_hooks.py not idempotent")

print("\n".join(fails) if fails else "PDF_GUARD_TESTS_OK")
sys.exit(1 if fails else 0)
