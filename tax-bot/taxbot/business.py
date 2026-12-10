"""Business returns: Form 1120-S (S corporation), Form 1065 (partnership), Form 1120 (C corporation).

Input: a business organizer (examples/biz_*.json). Output: a Return (same shape as the
individual one) with page-1 lines, Schedule K totals, one K-1 per owner, Schedule M-1
book-to-tax items, Schedule L balance check and flags. Line numbers follow the current
IRS forms (1120-S and 1120: 2025 forms; 1065: 2026 form, read 2026-12-10); check against
the final 2026 forms in January.
"""
from __future__ import annotations

from .individual import Return, _n
from .rules_2026 import v

PAGE1 = {
    "1120S": [("1a", "gross_receipts", "Gross receipts or sales"), ("1b", "returns", "Returns and allowances"),
              ("2", "cogs", "Cost of goods sold (Form 1125-A)"), ("4", "gain_4797", "Net gain from Form 4797"),
              ("5", "other_income", "Other income"),
              ("7", "officer_comp", "Compensation of officers (Form 1125-E)"), ("8", "salaries", "Salaries and wages"),
              ("9", "repairs", "Repairs and maintenance"), ("10", "bad_debts", "Bad debts"), ("11", "rents", "Rents"),
              ("12", "taxes_licenses", "Taxes and licenses"), ("13", "interest", "Interest"),
              ("14", "depreciation", "Depreciation (Form 4562)"), ("15", "depletion", "Depletion"),
              ("16", "advertising", "Advertising"), ("17", "pension", "Pension, profit-sharing plans"),
              ("18", "employee_benefits", "Employee benefit programs"), ("20", "_other", "Other deductions (statement)")],
    "1065": [("1a", "gross_receipts", "Gross receipts or sales"), ("1b", "returns", "Returns and allowances"),
             ("2", "cogs", "Cost of goods sold (Form 1125-A)"), ("6", "gain_4797", "Net gain from Form 4797"),
             ("7", "other_income", "Other income"),
             ("9", "salaries", "Salaries and wages (not to partners)"), ("10", "_gp", "Guaranteed payments to partners"),
             ("11", "repairs", "Repairs and maintenance"), ("12", "bad_debts", "Bad debts"), ("13", "rents", "Rent"),
             ("14", "taxes_licenses", "Taxes and licenses"), ("15", "interest", "Interest"),
             ("16c", "depreciation", "Depreciation"), ("17", "depletion", "Depletion"),
             ("18", "pension", "Retirement plans"), ("19", "employee_benefits", "Employee benefit programs"),
             ("21", "_other", "Other deductions (statement)")],
    "1120": [("1a", "gross_receipts", "Gross receipts or sales"), ("1b", "returns", "Returns and allowances"),
             ("2", "cogs", "Cost of goods sold (Form 1125-A)"), ("4", "_dividends", "Dividends (Schedule C)"),
             ("5", "_interest_income", "Interest"), ("6", "gross_rents", "Gross rents"), ("7", "royalties", "Gross royalties"),
             ("8", "_cap_gain", "Capital gain net income"), ("9", "gain_4797", "Net gain from Form 4797"),
             ("10", "other_income", "Other income"),
             ("12", "officer_comp", "Compensation of officers"), ("13", "salaries", "Salaries and wages"),
             ("14", "repairs", "Repairs and maintenance"), ("15", "bad_debts", "Bad debts"), ("16", "rents", "Rents"),
             ("17", "taxes_licenses", "Taxes and licenses"), ("18", "interest", "Interest"),
             ("19", "_charity", "Charitable contributions (limited)"), ("20", "depreciation", "Depreciation"),
             ("21", "depletion", "Depletion"), ("22", "advertising", "Advertising"), ("23", "pension", "Pension plans"),
             ("24", "employee_benefits", "Employee benefit programs"), ("26", "_other", "Other deductions (statement)")],
}
INCOME_KEYS = {"gross_receipts", "gain_4797", "other_income", "gross_rents", "royalties", "_dividends", "_interest_income", "_cap_gain"}
TOTALS = {"1120S": ("6", "21", "22"), "1065": ("8", "22", "23"), "1120": ("11", "27", "28")}

# Schedule K / K-1 items: key -> (1120-S box, 1065 box, label)
K_ITEMS = [
    ("ordinary", "1", "1", "Ordinary business income (loss)"),
    ("rental_re", "2", "2", "Net rental real estate income (loss)"),
    ("interest_income", "4", "5", "Interest income"),
    ("dividends", "5a", "6a", "Ordinary dividends"),
    ("qualified_dividends", "5b", "6b", "Qualified dividends"),
    ("royalties", "6", "7", "Royalties"),
    ("st_gain", "7", "8", "Net short-term capital gain (loss)"),
    ("lt_gain", "8a", "9a", "Net long-term capital gain (loss)"),
    ("sec1231", "9", "10", "Net section 1231 gain (loss)"),
    ("sec179", "11", "12", "Section 179 deduction"),
    ("charity", "12a", "13a", "Charitable contributions"),
]


def compute(org: dict) -> Return:
    et = org["entity_type"].upper().replace("-", "")
    if et not in PAGE1:
        raise ValueError("entity_type must be 1120S, 1065 or 1120")
    rt = Return(org.get("client_id", "business"), et)
    form = {"1120S": "1120-S", "1065": "1065", "1120": "1120"}[et]
    inc, ded = dict(org.get("income", {})), dict(org.get("deductions", {}))
    sep = org.get("separately_stated", {})
    owners = org.get("owners", [])
    if et != "1120":
        tot = sum(_n(o.get("pct")) for o in owners)
        if abs(tot - 100) > 0.01:
            rt.flag("error", f"Ownership adds to {tot}%, not 100%.")

    # Non-deductible and limited items (M-1 add-backs)
    m1 = []
    meals = _n(ded.pop("meals", 0))
    meals_ok = meals * v("meals_deductible")
    if meals:
        m1.append(("Meals, 50% not deductible", meals - meals_ok))
    for k, lab in (("fines_penalties", "Fines and penalties (not deductible)"), ("entertainment", "Entertainment (not deductible)"),
                   ("political", "Political contributions (not deductible)"), ("life_insurance_officer", "Officer life insurance premiums")):
        if _n(ded.get(k)):
            m1.append((lab, _n(ded.pop(k))))
        else:
            ded.pop(k, None)
    other_ded = _n(ded.pop("other", 0)) + meals_ok
    gp_total = sum(_n(o.get("guaranteed_payments")) for o in owners) if et == "1065" else 0
    vals = {**inc, **ded, "_other": other_ded, "_gp": gp_total,
            "_dividends": _n(sep.get("dividends")) if et == "1120" else 0,
            "_interest_income": _n(sep.get("interest_income")) if et == "1120" else 0,
            "_cap_gain": max(0, _n(sep.get("st_gain")) + _n(sep.get("lt_gain"))) if et == "1120" else 0}
    if et == "1120S" and _n(ded.get("officer_comp")) == 0 and any(_n(o.get("distributions")) for o in owners):
        rt.flag("warn", "S-corp paid distributions but no officer pay: the IRS expects reasonable salary for owner-employees.")

    total_income = 0.0
    total_ded = 0.0
    charity_line = None
    for line, key, lab in PAGE1[et]:
        if key == "_charity":
            charity_line = (line, lab)
            continue
        amt = _n(vals.get(key))
        if key == "returns" or key == "cogs":
            amt = -amt
        if line in ("1a", "1b", "2") or key in INCOME_KEYS or key == "returns":
            total_income += amt
            if amt:
                rt.add(form, line, lab, abs(amt) if key in ("returns", "cogs") else amt)
        else:
            total_ded += amt
            if amt:
                rt.add(form, line, lab, amt)
    rt.add(form, "1c", "Balance (receipts less returns)", _n(inc.get("gross_receipts")) - _n(inc.get("returns")))
    rt.add(form, "3", "Gross profit", _n(inc.get("gross_receipts")) - _n(inc.get("returns")) - _n(inc.get("cogs")))

    t_inc, t_ded, t_net = TOTALS[et]
    rt.add(form, t_inc, "Total income", total_income)

    if et == "1120":
        # Charity limited to 10% of taxable income before charity, DRD and NOL; 1% floor from 2026
        ti_before_charity = total_income - total_ded
        gift = _n(sep.get("charity"))
        # 1% floor first, then the 10% cap (IRC 170(b)(2) as amended for 2026; confirm with the final 2026 Form 1120 instructions)
        allowed = max(0, min(gift - v("corp_charity_floor") * max(0, ti_before_charity), v("corp_charity_limit") * max(0, ti_before_charity)))
        if gift:
            rt.add(form, charity_line[0], charity_line[1], allowed)
            if allowed < gift:
                rt.flag("info", f"Corporate charity limited: ${gift:,.0f} given, ${allowed:,.0f} allowed now; the rest carries forward 5 years.")
                m1.append(("Charity over the limit", gift - allowed))
        total_ded += allowed
    rt.add(form, t_ded, "Total deductions", total_ded)
    net = rt.add(form, t_net, "Ordinary business income (loss)" if et != "1120" else "Taxable income before NOL and special deductions", total_income - total_ded)

    if et == "1120":
        divs = _n(sep.get("dividends"))
        own = sep.get("dividend_ownership", "lt20")
        pct = v("dividends_received_pct")[own]
        drd = divs * pct
        if own != "80plus":
            drd = min(drd, max(0, net) * pct)  # taxable-income limit (IRC 246(b)), ignoring the NOL exception
        nol = min(_n(org.get("nol_carryforward")), 0.8 * max(0, net - drd))
        if drd:
            rt.add(form, "29b", "Special deductions (dividends received deduction)", drd)
        if nol:
            rt.add(form, "29a", "Net operating loss deduction (80% limit)", nol)
        ti = rt.add(form, "30", "Taxable income", max(0, net - drd - nol))
        tax = rt.add(form, "31", "Total tax (21%)", ti * v("corp_rate"))
        paid = rt.add(form, "33", "Total payments and credits", sum(_n(x) for x in org.get("payments", {}).get("estimates", [])))
        if paid >= tax:
            rt.add(form, "36", "Overpayment", paid - tax)
        else:
            rt.add(form, "35", "Amount owed", tax - paid)
            if tax - paid >= 500:
                rt.flag("warn", "Corporation owes $500+: check Form 2220 estimated tax penalty.")
        rt.info.update({"taxable_income": ti, "total_tax": tax, "owners": []})
    else:
        # Schedule K and K-1s
        k = {"ordinary": net, "rental_re": _n(sep.get("rental_re")), "interest_income": _n(sep.get("interest_income")),
             "dividends": _n(sep.get("dividends")), "qualified_dividends": _n(sep.get("qualified_dividends")),
             "royalties": _n(sep.get("royalties")), "st_gain": _n(sep.get("st_gain")), "lt_gain": _n(sep.get("lt_gain")),
             "sec1231": _n(sep.get("sec1231")), "sec179": min(_n(sep.get("sec179")), v("sec179_limit")),
             "charity": _n(sep.get("charity"))}
        for key, b_s, b_p, lab in K_ITEMS:
            if k[key]:
                rt.add("Sch K", b_s if et == "1120S" else b_p, lab, k[key])
        if et == "1065" and gp_total:
            rt.add("Sch K", "4c", "Guaranteed payments", gp_total)
        k1s = []
        for o in owners:
            share = _n(o.get("pct")) / 100
            row = {"owner": o.get("id", "owner"), "pct": _n(o.get("pct"))}
            for key, b_s, b_p, lab in K_ITEMS:
                amt = round(k[key] * share)
                row[key] = amt
                if amt:
                    rt.add(f"K-1 {row['owner']}", b_s if et == "1120S" else b_p, lab, amt)
            if et == "1065":
                gp = _n(o.get("guaranteed_payments"))
                row["guaranteed_payments"] = gp
                if gp:
                    rt.add(f"K-1 {row['owner']}", "4c", "Guaranteed payments", gp)
                se = (row["ordinary"] + gp) if o.get("general_partner", True) else gp
                row["se_earnings"] = se
                rt.add(f"K-1 {row['owner']}", "14A", "Net earnings from self-employment", se)
            row["qbi"] = row["ordinary"] - (row.get("sec179") or 0)
            row["w2_wages"] = round((_n(ded.get("salaries")) + _n(ded.get("officer_comp"))) * share)
            rt.add(f"K-1 {row['owner']}", "17V" if et == "1120S" else "20Z", "QBI (Section 199A information)", row["qbi"])
            dist = _n(o.get("distributions"))
            if dist:
                rt.add(f"K-1 {row['owner']}", "16D" if et == "1120S" else "19A", "Distributions", dist)
            k1s.append(row)
        # Allocation must add back to the entity total (rounding goes to the largest owner)
        for key, *_ in K_ITEMS:
            diff = round(k[key]) - sum(r[key] for r in k1s)
            if diff and k1s:
                big = max(k1s, key=lambda r: r["pct"])
                big[key] += diff
        rt.info.update({"ordinary_income": net, "schedule_k": {kk: round(vv) for kk, vv in k.items()}, "owners": k1s,
                        "total_tax": 0})
        if et == "1120S":
            for o in owners:
                if _n(o.get("distributions")) and _n(o.get("stock_basis")) and _n(o.get("distributions")) > _n(o.get("stock_basis")):
                    rt.flag("warn", f"{o.get('id')}: distributions exceed stock basis: the excess is a capital gain (Form 7203).")
            rt.flag("info", "Each shareholder needs Form 7203 (basis) if they took distributions, sold stock or had a loss.")

    # Schedule M-1 (book income to tax income)
    if m1:
        for lab, amt in m1:
            rt.add("Sch M-1", "3" if et != "1065" else "4", lab, amt)
    book = org.get("book_net_income")
    if book is not None:
        expected = _n(book) + sum(a for _, a in m1)
        tax_side = net if et != "1120" else rt.get(form, "28")
        if et != "1120":
            tax_side += sum(_n(sep.get(x)) for x in ("interest_income", "dividends", "royalties", "st_gain", "lt_gain", "sec1231", "rental_re")) - _n(sep.get("charity")) - _n(sep.get("sec179"))
            if et == "1065":
                tax_side += gp_total
        if abs(expected - tax_side) > 1:
            rt.flag("warn", f"Schedule M-1 does not tie: book income + add-backs = ${expected:,.0f}, tax income = ${tax_side:,.0f}. Find the difference before filing.")

    # Schedule L balance check
    bs = org.get("balance_sheet")
    if bs:
        assets = sum(_n(x) for x in bs.get("assets", {}).values())
        le = sum(_n(x) for x in bs.get("liabilities", {}).values()) + sum(_n(x) for x in bs.get("equity", {}).values())
        rt.add("Sch L", "15", "Total assets (end of year)", assets)
        rt.add("Sch L", "27", "Total liabilities and equity", le)
        if abs(assets - le) > 1:
            rt.flag("error", f"Balance sheet is off by ${assets - le:,.0f} (assets vs liabilities + equity).")
    receipts = _n(inc.get("gross_receipts"))
    if et != "1120" and receipts < 250000 and not bs:
        rt.flag("info", "Schedules L and M-2 not required if receipts and assets are under $250,000 (answer Schedule B question).")
    rt.info["entity_type"] = et
    rt.info["form"] = form
    rt.info["receipts"] = receipts
    rt.info["line_note"] = "1120-S and 1120 lines from the 2025 forms; 1065 from the 2026 form. Check against final 2026 forms."
    return rt
