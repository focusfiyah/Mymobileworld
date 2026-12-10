"""Prepare one client: organizer JSON in, entry sheet + review data out.

    python3 -m taxbot prepare clients/<id>/organizer.json --out out/<id>
    python3 -m taxbot review out/*/review.json --out out/review.html

The PolicyEngine cross-check and NY return run when policyengine-us is installed
(tools/setup_pe.sh); without it the federal return still runs and the review page
says the cross-check was not run.
"""
from __future__ import annotations

import csv
import io
import json
import re
from pathlib import Path

from . import business, checklist, individual, savings

TOL_TAX = 25   # dollars; the IRS Tax Table rounds in $50 rows, PolicyEngine computes exactly
TOL_BASE = 5


def _pe(org):
    try:
        from . import pe_check
        return pe_check.run(org), None
    except ImportError:
        return None, "policyengine-us not installed: run tools/setup_pe.sh"
    except Exception as e:  # keep the federal return even if the second opinion fails
        return None, f"PolicyEngine error: {type(e).__name__}: {e}"


def _row(item, ours, pe, tol):
    if pe is None or isinstance(pe, str):
        return {"item": item, "ours": ours, "pe": None, "diff": None, "ok": None}
    d = round(ours - pe)
    return {"item": item, "ours": round(ours), "pe": round(pe), "diff": d, "ok": abs(d) <= tol}


def prepare_individual(org):
    ret = individual.compute(org)
    i = ret.info
    pe, pe_err = _pe(org)
    cc = []
    ny_ret = None
    if pe:
        niit = i["niit"]
        cc = [
            _row("Adjusted gross income", i["agi"], pe.get("adjusted_gross_income"), TOL_BASE),
            _row("Taxable Social Security", i["ss_taxable"], pe.get("taxable_social_security"), TOL_BASE),
            _row("Senior deduction (Schedule 1-A)", i["senior_deduction"], pe.get("additional_senior_deduction"), TOL_BASE),
            _row("QBI deduction", i["qbi_deduction"], pe.get("qualified_business_income_deduction"), TOL_BASE),
            _row("Taxable income", i["taxable_income"], pe.get("taxable_income"), TOL_BASE),
            _row("Income tax before credits", ret.get("1040", "16"), pe.get("income_tax_before_credits"), TOL_TAX),
            _row("Income tax after child credits, plus NIIT", ret.get("1040", "18") - ret.get("1040", "19") + niit, pe.get("income_tax_before_refundable_credits"), TOL_TAX),
            _row("Self-employment tax", i["se_tax"], pe.get("self_employment_tax"), TOL_TAX),
            _row("Earned income credit", i["eitc"], pe.get("eitc"), TOL_TAX),
            _row("Additional child tax credit", ret.get("1040", "28"), pe.get("refundable_ctc"), TOL_TAX),
        ]
        amt = pe.get("alternative_minimum_tax")
        if isinstance(amt, float) and amt > 0:
            ret.flag("error", f"PolicyEngine finds ${amt:,.0f} of AMT: complete Form 6251.")
        if org.get("state", "NY") == "NY":
            from . import ny
            ny_ret = ny.build(org, ret, pe)
    if org.get("state") and org.get("state") != "NY":
        ret.flag("warn", f"State {org['state']}: only New York is built so far. Prepare the state return in the software.")
    ideas = savings.individual(org, ret)
    chk = checklist.individual(org, ret)
    income_rows = [(l.label, l.amount) for l in ret.lines if l.form == "1040" and l.line in ("1z", "2b", "3b", "4b", "5b", "6b", "7a", "8") and l.amount]
    head = {
        "Refund" if i["refund_or_owe"] >= 0 else "Owes": abs(i["refund_or_owe"]),
        "AGI": i["agi"], "Taxable income": i["taxable_income"], "Total tax": i["total_tax"],
        "Effective rate": f"{i['effective_rate']*100:.1f}%", "Top bracket": f"{int(i['marginal_rate']*100)}%",
    }
    bar = [("Adjustments", ret.get("1040", "10")), ("Deductions", ret.get("1040", "14")),
           ("Taxable income", i["taxable_income"])]
    excluded = i.get("ss_total", 0) - i.get("ss_taxable", 0)
    if excluded > 0:
        bar.insert(0, ("Social Security not taxed", excluded))
    return ret, ny_ret, {
        "kind": "individual", "status": org["filing_status"], "head": head,
        "income": income_rows, "bar": bar, "ideas": ideas, "checklist": chk, "crosscheck": cc, "pe_error": pe_err,
        "ny": ny_ret.info if ny_ret else None,
    }


def prepare_business(org):
    ret = business.compute(org)
    i = ret.info
    cc = []
    if i["entity_type"] != "1120":
        labels = {k: lab for k, _a, _b, lab in business.K_ITEMS}
        for key, total in i["schedule_k"].items():
            if not total:
                continue
            s = sum(o.get(key, 0) for o in i["owners"])
            cc.append({"item": f"K-1s add up to Schedule K: {labels.get(key, key).lower()}", "ours": s, "pe": total, "diff": s - total, "ok": s == total})
    form = i["form"]
    if org.get("balance_sheet"):
        a, le = ret.get("Sch L", "15"), ret.get("Sch L", "27")
        cc.append({"item": "Balance sheet: assets = liabilities + equity", "ours": a, "pe": le, "diff": a - le, "ok": abs(a - le) <= 1})
    if org.get("book_net_income") is not None:
        tied = not any("M-1 does not tie" in f[1] for f in ret.flags)
        cc.append({"item": "Book income reconciles to tax income (Schedule M-1)", "ours": org["book_net_income"], "pe": org["book_net_income"], "diff": 0 if tied else None, "ok": tied})
    ideas = savings.business(org, ret)
    chk = checklist.business(org, ret)
    if i["entity_type"] == "1120":
        bal = ret.get(form, "36") - ret.get(form, "35")
        head = {"Refund" if bal >= 0 else "Owes": abs(bal), "Taxable income": i["taxable_income"], "Total tax (21%)": i["total_tax"]}
        bar = [("Deductions", ret.get(form, "27")), ("Special deductions + NOL", ret.get(form, "29a") + ret.get(form, "29b")), ("Taxable income", i["taxable_income"])]
    else:
        head = {"Ordinary income": i["ordinary_income"], "Owners": len(i["owners"]), "Receipts": i["receipts"]}
        bar = [("Deductions", ret.get(form, "21" if i["entity_type"] == "1120S" else "22")), ("Ordinary income", i["ordinary_income"])]
    return ret, None, {"kind": "business", "status": form, "head": head, "income": [], "bar": bar, "ideas": ideas,
                       "checklist": chk, "crosscheck": cc, "pe_error": None, "ny": None}


def prepare(org: dict) -> dict:
    if "entity_type" in org:
        ret, ny_ret, d = prepare_business(org)
    else:
        ret, ny_ret, d = prepare_individual(org)
    lines = [l.__dict__ for l in ret.lines]
    ny_lines = [l.__dict__ for l in ny_ret.lines] if ny_ret else []
    flags = ret.flags + (ny_ret.flags if ny_ret else [])
    order = {"error": 0, "warn": 1, "info": 2}
    flags = sorted({(a, b) for a, b in flags}, key=lambda f: (order[f[0]], f[1]))
    d.update({"id": org.get("client_id", "client"), "year": org.get("tax_year", 2026), "lines": lines, "ny_lines": ny_lines,
              "flags": flags, "note": ret.info.get("line_note", "")})
    return d


def entry_sheet_csv(d: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["form", "line", "description", "amount", "source"])
    for l in d["lines"] + d["ny_lines"]:
        if l["amount"]:
            w.writerow([l["form"], l["line"], l["label"], l["amount"], l["source"]])
    return buf.getvalue()


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40]


def render(datas: list, title: str) -> str:
    tpl = (Path(__file__).parent / "template.html").read_text()
    blob = json.dumps(datas).replace("</", "<\\/")
    return tpl.replace("__TITLE__", title).replace("__DATA__", blob)


def run_prepare(path, out):
    org = json.loads(Path(path).read_text())
    d = prepare(org)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "review.json").write_text(json.dumps(d, indent=1))
    (out / "entry_sheet.csv").write_text(entry_sheet_csv(d))
    (out / "review.html").write_text(render([d], f"Tax review: {d['id']}"))
    return d
