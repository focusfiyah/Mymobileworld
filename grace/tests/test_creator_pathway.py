"""Tests for the Creator Pathway round 3 'used on every Grace job' check in grace/gate.py (Ralph 2026-11-30).
  python3 grace/tests/test_creator_pathway.py   -> "CP3_TESTS_OK (n)" or the failures"""
import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import gate
R = []
def ok(n, c, d=""): R.append(c); print(("PASS " if c else "FAIL ") + n + ("" if c else f"  [{str(d)[:300]}]"))
GOOD = """# Creator Pathway used
Lane: baby/kids
Product screen: 4.6 stars, under $40, 12K sold, pain 4 of 5, free shipping
Template: #14 If Your Kid Is Into ___
Authority: lived (mom of a toddler)
Pre-script checklist: done, 7 sections (grace/research/PRE_SCRIPT_CHECKLIST.md)
Violation check: "fixes" reworded to "for me this helped"; none left
"""
def run(md=GOOD, script="If your kid is into dinosaurs. It's in the orange cart.", created="2026-11-30", legacy=False):
    d = Path(tempfile.mkdtemp()); (d / "research").mkdir(); (d / "research" / "creator_pathway.md").write_text(md)
    c = {"created": created, "creator_pathway": {"proof": ["research/creator_pathway.md"]}}
    if legacy: c["cp3_legacy"] = True
    return gate.check_creator_pathway(d, c, script)
ok("good passes", run() == [], run())
ok("old job skipped", gate.cp3_required({"created": "2026-11-29"}) is False)
ok("new job required", gate.cp3_required({"created": "2026-11-30"}) is True)
ok("legacy skipped", run(legacy=True) == [])
ok("missing lane", any("Lane" in e for e in run(md=GOOD.replace("Lane: baby/kids\n", ""))))
ok("wrong lane", any("not one of Grace's lanes" in e for e in run(md=GOOD.replace("baby/kids", "crypto"))))
ok("template not a number", any("Script Bank number" in e for e in run(md=GOOD.replace("#14 If Your Kid Is Into ___", "the kid one"))))
ok("template not in picker", any("not in grace/research" in e for e in run(md=GOOD.replace("#14", "#999"))))
ok("blocked template", any("BLOCKED" in e for e in run(md=GOOD.replace("#14 If Your Kid Is Into ___", "#2 This to This"))))
ok("blocked with Ralph OK", run(md=GOOD.replace("#14 If Your Kid Is Into ___", "#2 This to This") + 'Template OK by Ralph: "use the before after one"\n') == [])
ok("risky word not listed", any("cheapest" in e for e in run(script="This is the cheapest one. It's in the orange cart.")))
ok("risky word listed", run(script="This fixes it.", md=GOOD) == [], run(script="This fixes it."))
ok("price number caught", any("$" in e for e in run(script="I got it for $ 20.")))
print(("CP3_TESTS_OK" if all(R) else "CP3_TESTS_FAIL") + f" ({sum(R)}/{len(R)})")
