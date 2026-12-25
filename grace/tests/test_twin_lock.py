"""Tests for the AI-twin locks (Ralph 2026-12-06: "if these things are not locked in, how are we going to ... show them what
we're doing"; tapped "Yes, audit + lock all"): prompt_check.twin_errors and tools/twin/face_match.py.
  python3 grace/tests/test_twin_lock.py   -> "ALL CHECKS PASSED (n)" or the failures"""
import sys, json
from pathlib import Path
MW = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(MW / "grace")); sys.path.insert(0, str(MW / "ralph/content-batch")); sys.path.insert(0, str(MW / "tools/twin"))
import prompt_check as pc
from batch import FACE_LOCK, ACCENT
R = []
def ok(n, c, d=""): R.append(c); print(("PASS " if c else "FAIL ") + n + ("" if c else f"  [{d[:300]}]"))
BASE = "Ralph, bald, rimless glasses, athletic build with a flat stomach and a fit chest. No jewelry, no rings, no watch. "
FLOW = BASE + FACE_LOCK + " " + ACCENT + " Quick, upbeat pace. He says: \"these sleep buds stay in\""
ok("full Flow prompt passes", not pc.twin_errors(FLOW.replace(' He says: ', ' He says, ')), pc.twin_errors(FLOW))
TAAFT = BASE + FACE_LOCK + " Soft bright front light. He says: these sleep buds stay in all night"
ok("full TAAFT prompt passes", not pc.twin_errors(TAAFT), pc.twin_errors(TAAFT))
ok("missing face lock refused", any("face lock" in e for e in pc.twin_errors(TAAFT.replace(FACE_LOCK, ""))))
ok("missing flat stomach refused", any("athletic" in e for e in pc.twin_errors(TAAFT.replace("flat stomach", "body"))))
ok("missing no-jewelry refused", any("jewelry" in e for e in pc.twin_errors(TAAFT.replace("No jewelry, no rings, no watch. ", ""))))
ok("text after the spoken line refused", any("AFTER" in e for e in pc.twin_errors(TAAFT + ". Face lock: he is the exact man in the reference images")))
ok("Flow prompt without accent refused", any("accent" in e for e in pc.twin_errors((BASE + FACE_LOCK + ' Says "hi"'))))
ok("non-twin prompt ignored", not pc.twin_errors("A hand holds a black earbud case on a white bed. No text."))
ok("face lock keeps the reference beard colour", "colour as the reference sheet" in FACE_LOCK and "no grey" not in FACE_LOCK.lower())
# face check: the Sleep Earbuds clips (2026-12-06) when they are on this machine
clip = MW / "houseoframeau/sleep-earbuds/laptop_out"
try:
    import face_match as F; det, rec = F.nets(); Rf = F.refs(det, rec); have = True
except BaseException as e: have = False; print("SKIP face tests:", str(e)[:120])
if have and (clip / "A1.mp4").exists():
    med = lambda f: __import__("statistics").median(s for _, s in F.scores(clip / f, 0.5, det, rec, Rf))
    ok("face: A1 (looser TAAFT face) flagged", med("A1.mp4") < 0.40, med("A1.mp4"))
    ok("face: B6 (good TAAFT face) passes", med("B6.mp4") >= 0.40)
    ok("face: A3 (Flow) passes", med("A3.mp4") >= 0.40)
print(f"ALL CHECKS PASSED ({len(R)})" if all(R) else f"FAILED {R.count(False)} of {len(R)}")
