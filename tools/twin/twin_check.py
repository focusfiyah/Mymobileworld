"""One check for every AI-twin rule a machine can decide (Ralph 2026-12-06: "if these things are not locked in, how are we going
to be able to talk to people and show them what we're doing"; tapped "Yes, audit + lock all"). The rules live in Mymobileworld
CLAUDE.md ("Ralph's own look in AI", "AI twin videos of Ralph"); the rule-by-rule map is tools/twin/README.md.
  python3 twin_check.py prompts KIT.json|PROMPTS.json            every twin prompt: face lock, build, no jewelry, accent, pace, line last
  python3 twin_check.py clips CLIP [CLIP ...]                      raw clips: face matches Ralph, bright enough
  python3 twin_check.py cut VIDEO --hook x,y,w,h [--white] [--critique C.json] [--script LINES.txt --own]
Ends with TWIN_OK, or TWIN_FAIL and the rows that failed. Run before anything goes on a review page."""
import argparse, json, pathlib, re, subprocess, sys, statistics
H = pathlib.Path(__file__).resolve().parent; MW = H.parent.parent
sys.path.insert(0, str(MW / "grace")); sys.path.insert(0, str(H))
CBX = next((p for p in ("/root/.presenter-tools/cbx/bin/python", sys.executable) if pathlib.Path(p).exists()), sys.executable); rows = []
def row(rule, ok, info=""): rows.append((rule, ok, info)); print(f"{'PASS' if ok else 'FAIL'}  {rule}: {info}")
CAPS_OK = {"AI", "US", "OK", "TV", "A", "B", "I"}

def load_prompts(f):
    d = json.load(open(f)); d = d.get("shots", d) if isinstance(d, dict) else d
    return [(x.get("shot") or x.get("id") or str(i), x["prompt"]) for i, x in enumerate(d) if isinstance(x, dict) and x.get("prompt")]

def prompts(f):
    from prompt_check import twin_errors
    P = load_prompts(f); twin = [(s, p) for s, p in P if re.search(r"rimless glasses", p, re.I) and "bald" in p.lower()]
    row("twin prompts found", bool(twin), f"{len(twin)} of {len(P)}")
    for s, p in twin:
        e = twin_errors(p)
        said = re.search(r"\bhe says:\s*(.+)$", p.strip(), re.I | re.S)
        spoken = said.group(1) if said else " ".join(re.findall(r'"([^"]+)"', p))
        caps = [w for w in re.findall(r"\b[A-Z]{2,}\b", spoken) if w not in CAPS_OK]
        if caps: e.append(f"capital words in the spoken line {caps} (Veo spells them: write them lowercase)")
        if not said and not re.search(r"quick|upbeat|brisk", p, re.I): e.append("no quick, upbeat pace line")
        if "athletic" not in p.lower(): e.append("no 'athletic' build word")
        row(f"prompt {s}", not e, "; ".join(e) or "face lock, build, no jewelry, accent, pace, line last")

def luma(v):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-vf", "fps=1,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-",
                        "-f", "null", "-"], capture_output=True, text=True).stdout
    y = [float(x) for x in re.findall(r"YAVG=([\d.]+)", r)]
    return statistics.mean(y) if y else 0

def faces(v):
    import face_match as F
    det, rec = F.nets(); return F.scores(v, 0.5, det, rec, F.refs(det, rec))

def clips(cs):
    for c in cs:
        sc = faces(c)
        if not sc: row(f"face {pathlib.Path(c).name}", True, "no face in frame (hand-free or product shot)"); continue
        med = statistics.median(s for _, s in sc)
        row(f"face {pathlib.Path(c).name}", med >= 0.40, f"median {med:.2f} (Ralph's clips 0.49-0.76, 14 other bald bearded men <= 0.24, A1 0.23; 2026-12-06)")
        y = luma(c); row(f"bright {pathlib.Path(c).name}", y >= 95, f"mean luma {y:.0f} (min 95)")

def cut(a):
    v = a.video
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", v], capture_output=True, text=True).stdout)
    vs = [s for s in d["streams"] if s["codec_type"] == "video"]; au = [s for s in d["streams"] if s["codec_type"] == "audio"]
    row("1080x1920 with sound", bool(vs and au and (vs[0]["width"], vs[0]["height"]) == (1080, 1920)), f"{vs[0]['width']}x{vs[0]['height']}" if vs else "no video")
    hk = subprocess.run(["python3", str(MW / "tools/hookcheck/hook_check.py"), v, "--hook", a.hook] + (["--white"] if a.white else []), capture_output=True, text=True).stdout
    row("hook whole from frame 0, held 2 s, safe zone", "HOOK_OK" in hk, hk.strip().splitlines()[-1] if hk.strip() else "no output")
    e = subprocess.run(["ffmpeg", "-i", v, "-af", "silencedetect=n=-35dB:d=0.3", "-f", "null", "-"], capture_output=True, text=True).stderr
    dur = float(d["format"]["duration"]); gaps = [(float(s), float(t)) for s, t in zip(re.findall(r"silence_start: ([\d.]+)", e), re.findall(r"silence_end: ([\d.]+)", e))]
    inner = [t - s for s, t in gaps if s > 0.3 and t < dur - 0.3]
    row("pace: no pause over 0.3 s inside the talk", not inner, f"{len(inner)} pauses, longest {max(inner):.2f} s" if inner else "none")
    if pathlib.Path(CBX).exists():
        ac = subprocess.run([CBX, "-I", str(MW / "ralph/twin-shorts/accent_check.py"), str(pathlib.Path(v).resolve())], capture_output=True, text=True, cwd=str(MW / "ralph/twin-shorts"))
        out = ac.stdout + ac.stderr; row("US accent", "ACCENT_OK" in out and "ACCENT_FLAG" not in out, (re.findall(r"ACCENT_\w+.*", out) or [out.strip()[-120:]])[-1])
    else: row("US accent", False, "accent_check env missing (see accent_check.py docstring)")
    sc = faces(v)
    if sc:
        low = [t for t, s in sc if s < 0.35]; med = statistics.median(s for _, s in sc)
        row("face matches Ralph through the cut", med >= 0.40 and len(low) <= 0.1 * len(sc), f"median {med:.2f}, {len(low)}/{len(sc)} face frames under 0.35" + (f" at {', '.join(f'{t:.1f}s' for t in low[:6])}" if low else ""))
    else: row("face matches Ralph through the cut", False, "no face found")
    y = luma(v); row("bright, not dark", y >= 95, f"mean luma {y:.0f} (min 95)")
    if a.critique:
        c = pathlib.Path(a.critique); row("earshot sound check ran on this cut", c.exists() and c.stat().st_mtime >= pathlib.Path(v).stat().st_mtime, str(c))
    else: row("earshot sound check ran on this cut", False, "pass --critique work/critique_X.json (es critique)")
    if a.script:
        last = [l for l in open(a.script).read().splitlines() if l.strip()][-1].lower()
        if a.own: row("ending: follow first, then comment", "follow" in last and "comment" in last and last.index("follow") < last.index("comment"), last)
        row("no spoken 'link in bio'", "link in bio" not in open(a.script).read().lower(), "")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("what", choices=["prompts", "clips", "cut"]); ap.add_argument("files", nargs="*")
    ap.add_argument("--hook", default="60,360,880,980"); ap.add_argument("--white", action="store_true"); ap.add_argument("--critique")
    ap.add_argument("--script"); ap.add_argument("--own", action="store_true", help="Ralph's own account video (follow + comment ending)")
    a = ap.parse_args()
    if a.what == "prompts": [prompts(f) for f in a.files]
    elif a.what == "clips": clips(a.files)
    else: a.video = a.files[0]; cut(a)
    bad = [r for r in rows if not r[1]]
    print("TWIN_OK" if not bad else f"TWIN_FAIL {len(bad)} of {len(rows)}: " + "; ".join(r[0] for r in bad))
    sys.exit(1 if bad else 0)
