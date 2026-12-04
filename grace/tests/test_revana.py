"""Tests for grace/revana.py: Revana runs behind the same gates as Kie. No network, no paid calls.

  python3 grace/tests/test_revana.py      -> "ALL CHECKS PASSED (n)" or the first failure
"""
import importlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_gate_lock as T

HERE = T.HERE
os.environ["SPEND_OFFLINE"] = "1"


def main():
    tmp = Path(tempfile.mkdtemp(prefix="revana_"))
    try:
        remote, work, job = T.make_repo(tmp)
        shutil.copy(HERE / "grace/revana.py", work / "grace/revana.py")
        sys.path.insert(0, str(work / "grace"))
        gate = importlib.import_module("gate"); paid = importlib.import_module("paid"); rv = importlib.import_module("revana")
        spend = importlib.import_module("spend"); pc = importlib.import_module("prompt_check")
        paid.FETCH_EVERY = 0; os.environ.pop("GATE_REDO", None)
        calls = []; state = {"enough": True, "quote": 0.04, "status": "succeeded", "cost": 0.04}

        def fake_api(method, path, body=None):
            calls.append((method, path, body))
            if path == "/generations/quote":
                return 200, {"quoted_usd": state["quote"], "reserved_usd": 0.1, "available_usd": 0.88 if state["enough"] else 0.01, "enough_credit": state["enough"]}
            if method == "POST":
                return 200, {"id": "gen_test1", "status": "queued"}
            return 200, {"id": "gen_test1", "status": state["status"], "cost_usd": state["cost"], "attempts": 1, "error": None if state["status"] == "succeeded" else {"code": "x"}}
        rv._api = fake_api
        rv.download = lambda gid, out: (Path(out).parent.mkdir(parents=True, exist_ok=True), Path(out).write_bytes(b"img"))
        out = str(job / "stills/S1.jpg")
        body = {"model": "nano-banana-pro", "input": {"prompt": "S1 hand lifts the bottle No text.", "image_urls": ["https://x/a.png"], "aspect_ratio": "9:16", "resolution": "1K"}}
        posted = lambda: [c for c in calls if c[0] == "POST" and c[1] == "/generations"]

        e, m = T.exits(rv.run_task, job, body, out, "S1"); T.ok("refused with no approved book, nothing posted", e and not posted(), m)
        subprocess.run([sys.executable, str(work / "grace/gate.py"), str(job), "--book-init"], check=True, capture_output=True)
        T.fill_book(job, "0.70"); (job / "BOOK.md").write_text((job / "BOOK.md").read_text() + "\nSent to Ralph: https://claude.ai/artifact/test (2026-12-01)\n")
        T.exits(gate.approve_book, job, "Approved, go")
        e, m = T.exits(rv.run_task, job, body, out, "S1"); T.ok("unmarked prompt refused before any generation", e and "PROMPT CHECK" in m and not posted(), m)
        T.ok("gate sees revana/ model name (Kie field table never applies)", rv.gate_body(body)["model"] == "revana/nano-banana-pro")
        pc.mark(job, [("S1", body["input"]["prompt"], 1)])

        state["enough"] = False
        e, m = T.exits(rv.run_task, job, body, out, "S1"); T.ok("low balance refused at the quote, no ledger claim", e and "top up" in m and not posted()
            and not (job / "paid_tasks.json").exists(), m)
        state["enough"] = True
        e, m = T.exits(rv.run_task, job, body, out, "S1"); T.ok("approved + marked + quoted: runs", not e and len(posted()) == 1, m)
        p = posted()[0][2]
        T.ok("max_cost_usd = quote + 1 cent, quote body carries no max", abs(p["max_cost_usd"] - 0.05) < 1e-9 and "max_cost_usd" not in calls[0][2], str(p))
        led = json.loads((job / "paid_tasks.json").read_text())
        T.ok("ledger: submitted with the Revana id, charged at the cap", led[-1]["taskId"] == "gen_test1" and led[-1]["status"] == "submitted" and led[-1]["usd"] == 0.05, str(led))
        lg = json.loads((job / "kie_log.json").read_text())[-1]
        T.ok("kie_log.json entry carries taskId + exact cost_usd", lg["taskId"] == "gen_test1" and lg["usd"] == 0.04 and not lg["fail"], str(lg))
        T.ok("spend.py counts it at the API cost", abs(spend.entry_usd(lg) - 0.04) < 1e-9, str(spend.entry_usd(lg)))
        T.ok("file downloaded", Path(out).read_bytes() == b"img")
        n = len(posted()); e, m = T.exits(rv.run_task, job, body, out, "S1"); T.ok("same request again refused by the paid ledger", e and "PAID LEDGER" in m and len(posted()) == n, m)

        body2 = {"model": "wan-3.0", "input": {"prompt": "S2 clip No text.", "image_urls": ["https://x/b.png"], "duration": 4}}
        pc.mark(job, [("S2", body2["input"]["prompt"], 1)]); state.update(quote=0.9)
        e, m = T.exits(rv.run_task, job, body2, str(job / "c.mp4"), "S2"); T.ok("quote above the book total hits the budget lock", e and "BUDGET LOCK" in m and len(posted()) == n, m)
        state.update(quote=0.04, status="failed", cost=0.0)
        body3 = {"model": "nano-banana-pro", "input": {"prompt": "S3 still No text.", "image_urls": ["https://x/c.png"], "aspect_ratio": "9:16"}}
        pc.mark(job, [("S3", body3["input"]["prompt"], 1)])
        e, m = T.exits(rv.run_task, job, body3, str(job / "d.jpg"), "S3")
        lg = json.loads((job / "kie_log.json").read_text())[-1]
        T.ok("failed generation exits, logged fail, counts $0", e and "cost $0" in m and lg["fail"] and spend.entry_usd(lg) == 0.0, m + str(lg))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    failed = [n for n, ok_ in T.results if not ok_]
    print("ALL CHECKS PASSED (%d)" % len(T.results) if not failed else "FAILED: %s" % failed)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
