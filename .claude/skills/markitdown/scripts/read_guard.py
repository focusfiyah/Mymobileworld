#!/usr/bin/env python3
"""Hook: no session touches a document until MarkItDown has converted it (Ralph 2026-11-15/17, 2026-12-11).

Why: on 2026-11-17 the Diaspo income and expenses session read a PDF with the Read tool, and on 2026-12-11 Ralph
found sessions still reading PDFs as PDFs: the guard only lived in two repos' project settings, so sessions that
open across all repos (/home/user) never ran it, and Bash text tools and Drive's read_file_content went around it.

Events it handles (wired in each repo's .claude/settings.json and, for every session, by
Mymobileworld tools/env/user_hooks.py in ~/.claude/settings.json):
  PreToolUse Read     -> deny a PDF/Office/EPUB file md.sh has not converted (EMPTY = scanned, LOOK = layout check ok)
  PreToolUse Bash     -> deny text tools (pdftotext, pypdf, fitz, cat, strings...) on such a file
  PreToolUse mcp__Google_Drive__read_file_content -> deny a Drive PDF/Office file; an unknown type is denied once
                         ("check its type first"), then let through
  PostToolUse mcp__Google_Drive__* -> remember each Drive file's mimeType so the check above knows it
Fails open (exit 0, no output) on anything unexpected so a broken hook never stops work.
"""
import json, os, re, shlex, sys

EXT = {".pdf", ".docx", ".doc", ".pptx", ".ppt", ".xlsx", ".xls", ".epub", ".msg", ".odt", ".ods", ".odp"}
CACHE = os.path.expanduser("~/.cache/markitdown")
LOG = os.path.join(CACHE, "log.tsv")              # written by md.sh: STATUS<TAB>source<TAB>out.md or reason
DRIVE = os.path.join(CACHE, "drive_types.tsv")    # fileId<TAB>mimeType (PostToolUse)
ASKED = os.path.join(CACHE, "drive_asked.tsv")    # fileIds already denied once for an unknown type
MD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "md.sh")
# Commands that read a document's text or pages, and Python libraries that do. Only blocked when the tool is
# the command actually run on the file (a grep pattern or file name that mentions them is fine). File moves,
# uploads, hashing and md.sh itself stay allowed.
READER_CMDS = {"pdftotext", "pdftoppm", "pdftocairo", "pdfimages", "mutool", "docx2txt", "textract", "pandoc", "tika",
               "strings", "cat", "less", "more", "head", "tail", "xxd", "od", "base64", "unzip", "zcat",
               "libreoffice", "soffice", "tesseract"}
READER_LIBS = re.compile(r"\b(pdfplumber|pypdf2?|PyPDF2|fitz|pymupdf|pdfminer|openpyxl|xlrd|textract)\b|"
                         r"(import|from) (docx|pptx)\b")
SKIP_WORDS = {"sudo", "nice", "time", "command", "exec", "env"}
DOC_MIME = ("application/pdf", "application/msword", "application/vnd.openxmlformats-officedocument",
            "application/vnd.ms-excel", "application/vnd.ms-powerpoint", "application/epub+zip",
            "application/vnd.oasis.opendocument")


def deny(why):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse",
                      "permissionDecision": "deny", "permissionDecisionReason": why}}))


def rows(path, n):
    try:
        return [l.rstrip("\n").split("\t") for l in open(path, encoding="utf-8") if l.count("\t") >= n - 1]
    except OSError:
        return []


def status_of(real):
    seen = {p[1]: (p[0], p[2]) for p in rows(LOG, 3)}
    return seen.get(real, (None, None))


ORIGINALS = re.compile(r"/clients/[^/]+/originals/")   # tax-bot: client scans with the full SSN


def why_for(real):
    if ORIGINALS.search(real):   # never convert these: tax-bot's originals_guard + tools/redact.py own them
        return ("This is a tax client's ORIGINAL scan (full SSN). Never convert or read it: run python3 tools/redact.py "
                "clients/<code>/originals clients/<code>/redacted and work from the redacted copy.")
    status, out = status_of(real)
    if status in ("EMPTY", "LOOK"):
        return None
    if status == "OK":
        return f"This document was already converted. Read the Markdown instead: {out}"
    base = os.path.splitext(real)[0] + ".md"
    return (f"Standard rule (Ralph 2026-11-15, 2026-12-11): no session touches a PDF, Word, PowerPoint, Excel or "
            f"EPUB file until MarkItDown has converted it (markitdown skill). Run: bash {MD} \"{real}\" \"{base}\" "
            f"then Read {base}. A scanned PDF (MD_EMPTY) may then be read as pages. To check how a PDF looks "
            f"(layout), run: bash {MD} --look \"{real}\" \"<reason>\" first.")


def doc_token(t, cwd):
    """A real document path (not a regex or glob that only mentions .pdf)."""
    if os.path.splitext(t)[1].lower() not in EXT or any(c in t for c in "*?[]\\|^$"):
        return None
    return os.path.realpath(os.path.join(cwd, os.path.expanduser(t)))


def bash_docs(cmd, cwd):
    """Document paths a command reads with a text tool or a Python document library."""
    try:
        lex = shlex.shlex(cmd, posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        toks = list(lex)
    except ValueError:
        toks = cmd.split()
    segs, cur = [], []
    for t in toks:
        if t and set(t) <= set("|&;()<>"):
            if cur:
                segs.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        segs.append(cur)
    found = []
    for seg in segs:
        i = 0
        while i < len(seg) and (seg[i] in SKIP_WORDS or re.match(r"^[A-Za-z_]\w*=", seg[i])):
            i += 1
        if seg[i:i + 1] == ["timeout"]:
            i += 2
        if i >= len(seg):
            continue
        prog = os.path.basename(seg[i])
        if prog in READER_CMDS:
            found += [d for d in (doc_token(t, cwd) for t in seg[i + 1:]) if d]
        elif prog.startswith("python") and READER_LIBS.search(cmd):
            # inline code (-c or a heredoc): any document path named in the command
            found += [d for d in (doc_token(t, cwd) for t in re.findall(r"[^\s'\"(),=;|&<>]+", cmd)) if d]
    return list(dict.fromkeys(found))


def walk(x, out):
    if isinstance(x, dict):
        if isinstance(x.get("id"), str) and isinstance(x.get("mimeType"), str):
            out[x["id"]] = x["mimeType"]
        for v in x.values():
            walk(v, out)
    elif isinstance(x, list):
        for v in x:
            walk(v, out)
    elif isinstance(x, str) and x[:1] in "{[":
        try:
            walk(json.loads(x), out)
        except ValueError:
            pass


def drive_read(file_id):
    types = {p[0]: p[1] for p in rows(DRIVE, 2)}
    mime = types.get(file_id)
    how = (f"Download it (mcp__Google_Drive__download_file_content), save it to a file, convert it with "
           f"bash {MD} FILE OUT.md, then read OUT.md. Google Docs, Sheets and Slides may be read directly.")
    if mime is None:
        if file_id in {p[0] for p in rows(ASKED, 1)}:
            return                                            # asked once already: fail open
        os.makedirs(CACHE, exist_ok=True)
        with open(ASKED, "a", encoding="utf-8") as f:
            f.write(file_id + "\n")
        return deny("MarkItDown rule (Ralph 2026-12-11): check this Drive file's type first with "
                    "mcp__Google_Drive__get_file_metadata. If it is a PDF, Word, PowerPoint or Excel file: " + how +
                    " If it is a Google Doc, Sheet or Slides file, call read_file_content again.")
    if mime.startswith(DOC_MIME):
        return deny(f"This Drive file is {mime}. Standard rule (Ralph 2026-11-15, 2026-12-11): documents are "
                    f"converted with MarkItDown before reading. " + how)


def main():
    try:
        data = json.load(sys.stdin)
        tool = data.get("tool_name") or ""
        inp = data.get("tool_input") or {}
        event = data.get("hook_event_name") or "PreToolUse"
        cwd = data.get("cwd") or os.getcwd()
    except Exception:
        return
    if event == "PostToolUse":
        if tool.startswith("mcp__Google_Drive__"):
            found = {}
            walk(data.get("tool_response"), found)
            if found:
                os.makedirs(CACHE, exist_ok=True)
                with open(DRIVE, "a", encoding="utf-8") as f:
                    f.writelines(f"{k}\t{v}\n" for k, v in found.items())
        return
    if tool.endswith("read_file_content"):
        return drive_read(str(inp.get("fileId") or ""))
    if tool == "Read":
        path = inp.get("file_path") or ""
        if os.path.splitext(path)[1].lower() in EXT:
            why = why_for(os.path.realpath(path))
            if why:
                deny(why)
        return
    if tool == "Bash":
        cmd = inp.get("command") or ""
        if "md.sh" in cmd or "markitdown" in cmd.lower():
            return
        for real in bash_docs(cmd, cwd):
            why = why_for(real)
            if why:
                return deny("This command reads a document's text or pages outside MarkItDown. " + why)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
