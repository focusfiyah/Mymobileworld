"""Revana runner (Ralph 2026-12-01: "Option 1 and the same for video generation", after the LGXNDS stills + clip test,
ugc/_tests/revana-vs-kie): stills and clips on api.revana.si behind the SAME gates as Kie.

  python3 grace/revana.py JOB body.json OUT [--label L] [--dry]
  python3 grace/revana.py JOB --fetch gen_xxx OUT          recover a result already paid for (no new charge)

body.json is a Revana request: {"model": "nano-banana-pro", "input": {"prompt": ..., "image_urls": [...], ...}}
(reference images are `image_urls` on every Revana model; docs https://revana.si/docs, models /data/models.json).
In code: import revana; revana.run_task(job, body, out, label).

What it does, in order (nothing is paid before step 4):
  1. POST /v1/generations/quote (free) -> quoted_usd, enough_credit.
  2. gate.start_task(): script gate, monthly cap, approved BOOK.md, budget lock (charged at quoted + $0.01), paid-task ledger
     (a repeat of the same request is refused unless GATE_REDO=<id>), prompt check (the prompt must be marked checked).
     The gate sees the model as "revana/<id>" so Kie's field table never mixes the two.
  3. POST /v1/generations with max_cost_usd = quoted + $0.01: a route dearer than that is skipped, so a job can never
     cost more than the quote plus one cent.
  4. Poll; on success download (follow the 302 to the signed link) to OUT; the exact `cost_usd` from the API is logged.
  5. JOB/kie_log.json gets {"taskId": gen_id, "usd": cost_usd, "request": {...}} so grace/spend.py counts it (failed = $0).
The key is injected by the proxy for api.revana.si (request_credential); never put it in a file or a prompt.
Test-time findings (2026-12-01): Seedance 2.0 Mini refs clip PASSED vs Kie; Wan 3.0 grew a second hand (FAILED); stills equal.
"""
import json, sys, time
from pathlib import Path

import requests

API = "https://api.revana.si/v1"
UPLOAD = "https://kieai.redpandaai.co/api/file-stream-upload"   # Kie's free file host (public https URL, 3 days)
HDR = {"Accept-Encoding": "gzip, deflate"}   # the proxy adds the bearer key; no brotli so requests can decode


def _gate():
    sys.path.insert(0, str(Path(__file__).resolve().parent)); import gate; return gate


def upload(path, folder="revana"):
    p = Path(path)
    for attempt in range(4):
        r = requests.post(UPLOAD, files={"file": (p.name, p.read_bytes())}, data={"uploadPath": folder}, timeout=180)
        if r.ok and (r.json().get("data") or {}).get("downloadUrl"):
            return r.json()["data"]["downloadUrl"]
        time.sleep(2 ** attempt)
    sys.exit(f"upload of {p} failed")


def _api(method, path, body=None):
    r = requests.request(method, API + path, json=body, headers=HDR, timeout=60)
    try:
        return r.status_code, r.json()
    except ValueError:
        return r.status_code, {"raw": r.text[:300]}


def quote(body):
    code, q = _api("POST", "/generations/quote", {k: v for k, v in body.items() if k in ("model", "input", "task")})
    if code != 200 or "quoted_usd" not in q:
        sys.exit(f"REVANA QUOTE failed ({code}): {json.dumps(q)[:300]}")
    if not q.get("enough_credit"):
        sys.exit(f"REVANA balance ${q.get('available_usd')} does not cover the quote ${q['quoted_usd']} (reserve ${q.get('reserved_usd')}): top up first")
    return q


def gate_body(body):
    """The body the Kie-shaped gate sees: model prefixed so Kie's field table and price list never apply to it."""
    return {"model": "revana/" + body["model"], "input": body["input"]}


def _log(job, entry):
    f = Path(job) / "kie_log.json"; data = json.loads(f.read_text()) if f.exists() else []
    data.append({"t": time.strftime("%Y-%m-%d %H:%M:%S"), **entry}); f.write_text(json.dumps(data, indent=1))


def download(gen_id, out):
    r = requests.get(f"{API}/generations/{gen_id}/content", headers=HDR, timeout=180, allow_redirects=True)
    if not r.ok or not r.content:
        sys.exit(f"download of {gen_id} failed ({r.status_code})")
    Path(out).parent.mkdir(parents=True, exist_ok=True); Path(out).write_bytes(r.content)


def run_task(job, body, out, label="", poll=8, timeout=1200):
    gate = _gate(); job = Path(job)
    q = quote(body); usd = q["quoted_usd"]; cap = round(usd + 0.01, 3)
    print(f"revana quote ${usd:.3f} (cap ${cap:.3f}), balance ${q['available_usd']}", flush=True)
    key = gate.start_task(job, gate_body(body), label=label, usd=cap)
    code, g = _api("POST", "/generations", {**{k: v for k, v in body.items() if k in ("model", "input", "task")}, "max_cost_usd": cap})
    if code >= 300 or not g.get("id"):
        gate.task_submitted(job, key, None); _log(job, {"request": gate_body(body), "response": g, "fail": True})
        sys.exit(f"REVANA createTask failed ({code}): {json.dumps(g)[:300]}")
    gid = g["id"]; gate.task_submitted(job, key, gid); print("submitted", gid, flush=True)
    t0 = time.time()
    while time.time() - t0 < timeout:
        code, g = _api("GET", f"/generations/{gid}")
        if g.get("status") in ("succeeded", "failed"):
            break
        time.sleep(poll)
    else:
        _log(job, {"submitted": gid}); sys.exit(f"timeout; recover with: grace/revana.py {job} --fetch {gid} OUT")
    ok = g["status"] == "succeeded"; cost = float(g.get("cost_usd") or 0.0) if ok else 0.0
    _log(job, {"taskId": gid, "usd": cost, "fail": not ok, "request": gate_body(body), "label": label,
               "quoted_usd": usd, "attempts": g.get("attempts"), "error": g.get("error")})
    if not ok:
        sys.exit(f"REVANA generation failed (cost $0): {json.dumps(g.get('error'))[:300]}")
    download(gid, out); print(f"ok {out} cost ${cost:.3f} (quote ${usd:.3f})", flush=True)
    return gid, cost


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3 and "--fetch" not in a:
        sys.exit(__doc__)
    if "--fetch" in a:
        download(a[a.index("--fetch") + 1], a[a.index("--fetch") + 2]); print("fetched"); sys.exit()
    job, bodyf, out = a[0], a[1], a[2]
    body = json.loads(Path(bodyf).read_text()); label = a[a.index("--label") + 1] if "--label" in a else Path(out).stem
    if "--dry" in a:
        q = quote(body); print(json.dumps(q)); print("PROMPT:", body["input"].get("prompt", "")[:400]); sys.exit()
    run_task(job, body, out, label)
