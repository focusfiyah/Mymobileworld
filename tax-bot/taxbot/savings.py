"""Ways the client could pay less, each priced by re-running the return with the change.

Every idea returns: title, what to do, the dollar effect on federal tax (from a real
what-if run of our engine, not a rule of thumb) and who it fits. Ideas are for the
preparer to raise with the client; none is applied to the return automatically.
"""
from __future__ import annotations

import copy

from .individual import _n, age_at_year_end, compute
from .rules_2026 import v


def _tax(org):
    r = compute(org)
    return r.info["total_tax"] - r.get("1040", "32a"), r  # tax after refundable credits


def individual(org: dict, base) -> list:
    ideas = []
    t0, _ = _tax(org)
    i = base.info
    st = org["filing_status"]
    people = [p for p in (org.get("taxpayer"), org.get("spouse") if st == "mfj" else None) if p]
    ages = [age_at_year_end(p) or 0 for p in people]

    def whatif(change, title, how, who):
        o = copy.deepcopy(org)
        change(o)
        t1, _ = _tax(o)
        save = round(t0 - t1)
        if save > 0:
            ideas.append({"title": title, "how": how, "saves": save, "who": who})
        return save

    # 1. Qualified charitable distribution (age 70 1/2+, IRA withdrawals, gives to charity)
    ira = [r for r in org.get("r1099", []) if r.get("ira")]
    give = _n(org.get("itemized", {}).get("charity_cash"))
    if ira and give and max(ages) >= 71 and not i["used_itemized"]:
        amt = min(give, sum(_n(r.get("taxable")) for r in ira))

        def qcd(o):
            o["itemized"]["charity_cash"] = give - amt
            left = amt
            for r in o["r1099"]:
                if r.get("ira") and left:
                    take = min(left, _n(r.get("taxable")))
                    r["taxable"] = _n(r.get("taxable")) - take
                    r["qcd"] = _n(r.get("qcd")) + take
                    left -= take
        whatif(qcd, f"Give to charity straight from the IRA (QCD), ${amt:,.0f}",
               "Have the IRA custodian send the gift directly to the charity. It counts toward the required withdrawal, isn't taxed, and lowers income for the Social Security and senior-deduction tests.",
               "70 1/2 or older with an IRA")

    # 2. 0% capital gains room
    room = i.get("zero_rate_room", 0)
    if room > 500 and (org.get("div1099") or org.get("capital")):
        ideas.append({"title": f"Up to about ${room:,.0f} of long-term gains could be taxed at 0%",
                      "how": "If they hold stocks or funds with gains over 1 year old, selling some (and buying back if they want) resets the cost basis tax-free at the federal level. Check the effect on Social Security tax, the senior deduction and NY tax first.",
                      "saves": 0, "who": "investors in the 0% bracket", "note": "no tax now; lowers future tax"})

    # 3. Roth conversion room to the top of the current bracket (10% or 12%)
    if i["marginal_rate"] in (0.10, 0.12) and ira:
        nxt = next((s for s, r in v("brackets", st) if r > i["marginal_rate"]), None)
        conv = max(0, (nxt or 0) - i["taxable_income"])
        if conv > 1000:
            o = copy.deepcopy(org)
            o["r1099"].append({"payer": "Roth conversion (what-if)", "gross": conv, "taxable": conv, "ira": True})
            t1, _ = _tax(o)
            ideas.append({"title": f"Roth conversion of about ${conv:,.0f} fills the {int(i['marginal_rate']*100)}% bracket",
                          "how": f"Federal tax cost now: about ${round(t1 - t0):,}. Money then grows tax-free with no required withdrawals. Worth it if they expect a higher rate later (or for heirs). Watch Medicare premium (IRMAA) thresholds.",
                          "saves": 0, "who": "low-bracket retirees with traditional IRAs", "note": f"costs ${round(t1 - t0):,} now"})

    # 4. Bunch charity into one year
    std, item = i["standard_deduction"], i["itemized_total"]
    if not i["used_itemized"] and item > 0.6 * std and give:
        def bunch(o):
            o["itemized"]["charity_cash"] = give * 2
        s = whatif(bunch, "Bunch two years of giving into one year",
                   "Give two years' worth in one year (or through a donor-advised fund) to itemize that year, then take the standard deduction the next.",
                   "people close to itemizing")
        if ideas and ideas[-1]["title"].startswith("Bunch"):
            ideas[-1]["how"] += f" The double-gift year saves about ${s:,} more than the standard deduction would."

    # 5. Retirement / HSA contributions for workers
    if i["wages"] > 0 and i["marginal_rate"] >= 0.12:
        def ira_add(o):
            o.setdefault("adjustments", {})["ira"] = _n(o.get("adjustments", {}).get("ira")) + 1000
        s = whatif(ira_add, "Each $1,000 into a traditional IRA, 401(k) or HSA",
                   "Pre-tax contributions lower federal and NY income. IRA contributions for 2026 can be made until the April 2027 due date.", "workers")
        if s and ideas:
            ideas[-1]["title"] += f" saves about ${s:,} federal"

    # 6. Self-employed: SEP room and S-corp election
    c_net = i.get("schedule_c_net", 0)
    if c_net > 0:
        sep_now = _n(org.get("adjustments", {}).get("se_retirement"))
        sep_max = 0.20 * (c_net - i["se_tax"] / 2)
        add = max(0, sep_max - sep_now)
        if add > 1000:
            def sep(o):
                o.setdefault("adjustments", {})["se_retirement"] = sep_now + add
            whatif(sep, f"SEP-IRA: about ${add:,.0f} more can go in for 2026",
                   "A SEP can be opened and funded until the return's due date (with extensions). It lowers income tax (not SE tax).",
                   "self-employed")
        if c_net >= 60000:
            salary = round(c_net * 0.5, -3)
            se_saved = round((c_net - salary) * v("se_factor") * (v("se_ss_rate") + v("se_med_rate")))
            ideas.append({"title": "Look at an S-corp election for next year",
                          "how": f"With ${c_net:,.0f} profit, paying a reasonable salary (say ${salary:,.0f}) and taking the rest as distributions could save roughly ${se_saved:,} a year in self-employment tax, before payroll and extra return costs (about $1,500-$3,000 a year). Needs Form 2553 and a payroll service.",
                          "saves": 0, "who": "self-employed with steady profit", "note": f"about ${se_saved:,} a year from 2027"})

    # 7. Withholding / estimates for next year
    bal = i["refund_or_owe"]
    if bal > 2000:
        ideas.append({"title": f"Refund of ${bal:,.0f}: lower withholding",
                      "how": "That's an interest-free loan to the IRS. A new W-4 (job) or W-4P / W-4V (pension, Social Security) puts the money in their pocket each month.",
                      "saves": 0, "who": "big refunds", "note": "cash flow"})
    if bal < -1000:
        q = round(i["total_tax"] * (1.1 if i["agi"] > 150000 else 1.0) / 4)
        ideas.append({"title": "Set up 2027 estimated payments to avoid a penalty",
                      "how": f"Safe harbor: pay 100% of this year's tax (110% if AGI over $150,000) during 2027. Without withholding that's about ${q:,} each on Apr 15, Jun 15, Sep 15 2027 and Jan 15 2028. Or raise withholding.",
                      "saves": 0, "who": "people who owe", "note": "avoids the Form 2210 penalty"})

    # 8. NY 529 college savings deduction
    if org.get("state") == "NY" and org.get("dependents"):
        cap = 10000 if st == "mfj" else 5000
        ideas.append({"title": f"NY 529 plan: deduct up to ${cap:,} on the NY return",
                      "how": "Contributions to NY's 529 College Savings Program are deductible on the NY return (no federal deduction). Saves NY tax at their NY rate (roughly 5-6%).",
                      "saves": 0, "who": "NY families with children", "note": f"about ${round(cap*0.055):,} NY tax at full use (confirm)"})
    ideas.sort(key=lambda x: -x["saves"])
    return ideas


def business(org: dict, base) -> list:
    ideas = []
    et = base.info["entity_type"]
    ded = org.get("deductions", {})
    if et == "1120S":
        ideas.append({"title": "Check the owner's salary is reasonable",
                      "how": "Too low invites IRS reclassification of distributions as wages; too high pays extra payroll tax. Document how the salary was set (industry pay data).",
                      "saves": 0, "who": "S-corp owners"})
    if not _n(ded.get("pension")):
        ideas.append({"title": "Start a retirement plan (SEP, SIMPLE or solo 401(k))",
                      "how": "Business contributions are deductible; a new small plan may also earn a startup credit (Form 8881). A SEP can still be set up for 2026 before the return is filed.",
                      "saves": 0, "who": "businesses without a plan"})
    ideas.append({"title": "Accountable plan for home office, phone and mileage",
                  "how": "The business reimburses owners for business use of their home, phone and car under a written plan: deductible to the business, tax-free to the owner.",
                  "saves": 0, "who": "owner-run businesses"})
    if et == "1120":
        ideas.append({"title": "Compare C-corp vs S-corp for next year",
                      "how": "Corporate profit is taxed at 21%, then again as dividends. If the owners take most profit out, an S election (Form 2553) can cut the total. Re-run both ways before deciding.",
                      "saves": 0, "who": "C-corps paying dividends"})
    return ideas
