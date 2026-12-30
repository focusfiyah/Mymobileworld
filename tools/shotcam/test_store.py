"""Stage notes and hand-over logic, without touching the live store or Ralph's watch. Prints STORE_TEST_OK."""
import copy, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import store
DB = {"x-1": {"id": "x-1", "stage": "sent", "sent_at": "T1", "created": "1", "product": "Plush Heart Pillow"}}; heard = []
store.get = lambda i: copy.deepcopy(DB.get(i)); store.ids = lambda: list(DB)
store.nudge = lambda i: None; store.parts = lambda i: {}
store.put = lambda r: DB.__setitem__(r["id"], copy.deepcopy(r))
class P: 
    def __init__(s, out): s.stdout, s.stderr = out, ""
fail = [False]
def fake(cmd, **k): 
    if fail[0]: return P("WRIST_FAIL http 500")
    heard.append(cmd[2]); return P("WRIST_OK")
store.subprocess = type("S", (), {"run": staticmethod(fake)})
def run(*a): sys.argv = ["store.py", *a]; store.main()
import io, contextlib
def out(*a):
    b = io.StringIO()
    with contextlib.redirect_stdout(b): run(*a)
    return b.getvalue()
assert "INBOX 1" in out("inbox")
out("handed", "x-1", "--session", "s"); assert not heard, "handing over must not say Drive"; out("filed", "x-1"); out("filed", "x-1"); assert "INBOX 0" in out("inbox")
out("status", "x-1", "cutting"); out("status", "x-1", "cutting"); out("status", "x-1", "ready"); out("status", "x-1", "ready", "--note", "n")
fail[0] = True; assert "WRIST_FAIL" in out("status", "x-1", "done"); fail[0] = False; out("status", "x-1", "done")
assert heard == ["The originals for Plush Heart Pillow are in Drive.", "I'm editing Plush Heart Pillow now.", "Plush Heart Pillow is edited and ready for your review.", "Plush Heart Pillow is fully done and in Drive."], heard
DB["x-1"].update(stage="sent", sent_at="T2"); assert "INBOX 1" in out("inbox"), "new takes must show again"
n = len(heard); out("handed", "x-1", "--session", "s"); out("filed", "x-1"); assert len(heard) == n + 1
DB["x-1"].update(stage="sent", sent_at="T3", deleted_at="D"); assert "INBOX 0" in out("inbox"), "deleted video picked up"; assert "DELETED_IN_APP" in out("status", "x-1", "cutting"); DB["x-1"].update(stage="sent"); assert "RESTORED" in out("restore", "x-1") and "INBOX 1" in out("inbox")
out("handed", "x-1", "--session", "s"); assert "INBOX 0" in out("inbox"); DB["x-1"].update(stage="cutting", edited_at="E1", before=[{"until": "E1", "brief": ""}]); t = out("inbox"); assert "INBOX 1" in t and '"edited": ["brief", "until"]' not in t and '"edited": ["brief"]' in t, t
out("handed", "x-1", "--session", "s"); assert "INBOX 0" in out("inbox"), "an edit is told once"
assert all(len(h) <= 180 for h in heard); print("STORE_TEST_OK")
