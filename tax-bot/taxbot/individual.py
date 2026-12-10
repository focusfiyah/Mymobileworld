"""Form 1040 engine for tax year 2026.

Input: an organizer dict (see examples/*.json and README). Output: a Return with
every form line (form, line, label, amount, where it came from), flags for the
preparer, and the key totals. Follows the IRS worksheets line by line:
Pub 915 Worksheet 1 (Social Security), the Qualified Dividends and Capital Gain
Tax Worksheet, Schedule 1-A, Schedule SE, Form 8959, Form 8960, Schedule 8812.

What it does not compute itself (it flags these and the PolicyEngine cross-check
covers them): AMT, 28%/25% rate gains, education/dependent care credits (enter
them as other_nonrefundable_credits), premium tax credit.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from datetime import date

from .rules_2026 import R, v

FORM_LINE_NOTE = "Line numbers from the draft 2026 Form 1040 (created 8/19/26); check against the final form."


@dataclass
class Line:
    form: str
    line: str
    label: str
    amount: float
    source: str = ""


@dataclass
class Return:
    client_id: str
    status: str
    lines: list = field(default_factory=list)
    flags: list = field(default_factory=list)
    info: dict = field(default_factory=dict)

    def add(self, form, line, label, amount, source=""):
        amount = round(float(amount or 0))
        self.lines.append(Line(form, line, label, amount, source))
        return amount

    def get(self, form, line):
        for l in self.lines:
            if l.form == form and l.line == line:
                return l.amount
        return 0

    def flag(self, level, text):
        self.flags.append((level, text))


def _n(x):
    return float(x or 0)


def _sum(items, key):
    return sum(_n(i.get(key)) for i in items)


def _src(items, key):
    return ", ".join(sorted({str(i.get("source", "")) for i in items if _n(i.get(key)) and i.get("source")}))


def tax_from_brackets(ti, status):
    ti = max(0.0, ti)
    br = v("brackets", status)
    tax = 0.0
    for i, (start, rate) in enumerate(br):
        end = br[i + 1][0] if i + 1 < len(br) else math.inf
        if ti > start:
            tax += (min(ti, end) - start) * rate
    return tax


def regular_tax(ti, status):
    """Tax Table for taxable income under $100,000 (midpoint of the row), else the
    Tax Computation Worksheet (exact). This is what IRS forms and software do."""
    ti = max(0.0, round(ti))
    if ti <= 0:
        return 0
    if ti < 100000:
        if ti < 5:
            lo, hi = 0, 5
        elif ti < 15:
            lo, hi = 5, 15
        elif ti < 25:
            lo, hi = 15, 25
        elif ti < 3000:
            lo = 25 + ((ti - 25) // 25) * 25
            hi = lo + 25
        else:
            lo = (ti // 50) * 50
            hi = lo + 50
        return round(tax_from_brackets((lo + hi) / 2, status))
    return round(tax_from_brackets(ti, status))


def qdcg_tax(ti, qual_div, net_cg, status):
    """Qualified Dividends and Capital Gain Tax Worksheet (Form 1040 instructions)."""
    l1 = max(0, ti)
    l2 = max(0, qual_div)
    l3 = max(0, net_cg)
    l4 = l2 + l3
    l5 = max(0, l1 - l4)
    l6 = v("cg_zero_max", status)
    l7 = min(l1, l6)
    l8 = min(l5, l7)
    l9 = l7 - l8
    l10 = min(l1, l4)
    l11 = l9
    l12 = l10 - l11
    l13 = v("cg_15_max", status)
    l14 = min(l1, l13)
    l15 = l5 + l9
    l16 = max(0, l14 - l15)
    l17 = min(l12, l16)
    l18 = l17 * 0.15
    l19 = l9 + l17
    l20 = l10 - l19
    l21 = l20 * 0.20
    l22 = regular_tax(l5, status)
    l23 = l18 + l21 + l22
    l24 = regular_tax(l1, status)
    return round(min(l23, l24)), {"zero_rate_room": max(0, l6 - l5 - l4) if l1 < l6 else 0}


def is_65(person):
    if not person or not person.get("born"):
        return False
    return date.fromisoformat(person["born"]) < date.fromisoformat(R["age65_born_before"][0])


def age_at_year_end(person, year=2026):
    if not person or not person.get("born"):
        return None
    b = date.fromisoformat(person["born"])
    return year - b.year - ((12, 31) < (b.month, b.day))


def compute(org: dict) -> Return:
    st = org["filing_status"]
    if st not in ("single", "mfj", "mfs", "hoh", "qss"):
        raise ValueError(f"bad filing_status {st}")
    rt = Return(org.get("client_id", "client"), st)
    tp, sp = org.get("taxpayer", {}), org.get("spouse") if st in ("mfj",) else None
    people = [p for p in (tp, sp) if p]
    w2, ssa, r1099 = org.get("w2", []), org.get("ssa1099", []), org.get("r1099", [])
    i1099, d1099 = org.get("int1099", []), org.get("div1099", [])
    cap = org.get("capital", {})
    schc, rent, k1 = org.get("schedule_c", []), org.get("rental", []), org.get("k1", [])
    oth, adj, itm = org.get("other_income", {}), org.get("adjustments", {}), org.get("itemized", {})
    s1a, pay = org.get("schedule_1a", {}), org.get("payments", {})
    other_nr_credits = _n(org.get("other_nonrefundable_credits"))
    other_ref_credits = _n(org.get("other_refundable_credits"))

    # ---------- Income ----------
    wages = rt.add("1040", "1a", "Wages (W-2 box 1)", _sum(w2, "wages"), _src(w2, "wages"))
    rt.add("1040", "1z", "Total wages", wages)
    tax_exempt = _sum(i1099, "tax_exempt") + _sum(d1099, "exempt_interest")
    rt.add("1040", "2a", "Tax-exempt interest", tax_exempt, _src(i1099, "tax_exempt"))
    taxable_int = rt.add("1040", "2b", "Taxable interest", _sum(i1099, "taxable"), _src(i1099, "taxable"))
    qual_div = rt.add("1040", "3a", "Qualified dividends", _sum(d1099, "qualified"), _src(d1099, "qualified"))
    ord_div = rt.add("1040", "3b", "Ordinary dividends", _sum(d1099, "ordinary"), _src(d1099, "ordinary"))
    if qual_div > ord_div:
        rt.flag("error", "Qualified dividends are more than ordinary dividends: check the 1099-DIV boxes 1a/1b.")

    ira = [r for r in r1099 if r.get("ira")]
    pen = [r for r in r1099 if not r.get("ira")]
    rt.add("1040", "4a", "IRA distributions (gross)", _sum(ira, "gross"), _src(ira, "gross"))
    ira_tax = rt.add("1040", "4b", "IRA distributions, taxable", _sum(ira, "taxable"), _src(ira, "taxable"))
    qcd = _sum(ira, "qcd")
    if qcd:
        rt.flag("info", f"QCD of ${qcd:,.0f} excluded: line 4b already net of it; write QCD next to line 4b.")
    rt.add("1040", "5a", "Pensions and annuities (gross)", _sum(pen, "gross"), _src(pen, "gross"))
    pen_tax = rt.add("1040", "5b", "Pensions and annuities, taxable", _sum(pen, "taxable"), _src(pen, "taxable"))
    for r in r1099:
        if r.get("taxable_not_determined"):
            rt.flag("warn", f"1099-R {r.get('source','')}: box 2b 'taxable amount not determined'. Use the Simplified Method (Pub 575) if they paid in after-tax money.")

    # Capital gains (Schedule D)
    cg_dist = _sum(d1099, "cap_gain_dist")
    st_net = _n(cap.get("st_gain")) - _n(cap.get("st_carryover"))
    lt_net = _n(cap.get("lt_gain")) + cg_dist - _n(cap.get("lt_carryover"))
    for k in k1:
        st_net += _n(k.get("st_gain"))
        lt_net += _n(k.get("lt_gain")) + _n(k.get("sec1231"))
    total_cg = st_net + lt_net
    loss_limit = v("cap_loss_limit", st)
    cg_line = max(total_cg, -loss_limit)
    rt.add("Sch D", "7", "Net short-term gain (loss)", st_net, cap.get("source", ""))
    rt.add("Sch D", "15", "Net long-term gain (loss) incl. cap gain distributions", lt_net, cap.get("source", ""))
    rt.add("Sch D", "16", "Combined", total_cg)
    cg = rt.add("1040", "7a", "Capital gain or (loss)", cg_line, "Schedule D")
    if total_cg < -loss_limit:
        carry = -total_cg - loss_limit
        rt.flag("info", f"Capital loss carryover to 2027: about ${carry:,.0f} (Capital Loss Carryover Worksheet splits it short/long).")
        rt.info["cap_loss_carryover"] = round(carry)
    net_cg_pref = max(0, min(lt_net, total_cg)) if total_cg > 0 else 0
    if cap.get("collectibles_or_unrecaptured_1250"):
        rt.flag("warn", "28% collectibles or unrecaptured 1250 gain present: use the Schedule D Tax Worksheet (not done here).")

    # Schedule C + SE
    c_net_total = 0
    se_earn_by_person = {"taxpayer": 0.0, "spouse": 0.0}
    qbi_total = 0.0
    qbi_w2 = 0.0
    qbi_sstb = False
    for c in schc:
        exp = sum(_n(x) for k, x in c.get("expenses", {}).items() if k not in ("meals",))
        exp += 0.5 * _n(c.get("expenses", {}).get("meals"))
        net = _n(c.get("gross")) - _n(c.get("returns")) - _n(c.get("cogs")) + _n(c.get("other_income")) - exp - _n(c.get("home_office"))
        c["_net"] = net
        c_net_total += net
        se_earn_by_person[c.get("owner", "taxpayer")] += net
        qbi_total += net
        qbi_w2 += _n(c.get("w2_wages"))
        qbi_sstb = qbi_sstb or bool(c.get("sstb"))
        rt.add("Sch C", "31", f"Net profit: {c.get('name','business')}", net, c.get("source", ""))
        if c.get("expenses", {}).get("meals"):
            rt.flag("info", f"{c.get('name','business')}: meals entered at 50% (${0.5*_n(c['expenses']['meals']):,.0f}).")

    # Schedule E: rentals and K-1s
    rental_net = sum(_n(r.get("rents")) - _n(r.get("expenses")) - _n(r.get("depreciation")) for r in rent)
    k1_ord = sum(_n(k.get("ordinary")) for k in k1)
    k1_rent = sum(_n(k.get("rental")) for k in k1)
    for k in k1:
        qbi_total += _n(k.get("qbi", k.get("ordinary")))
        qbi_w2 += _n(k.get("w2_wages"))
        qbi_sstb = qbi_sstb or bool(k.get("sstb"))
        if _n(k.get("se_earnings")):
            se_earn_by_person[k.get("owner", "taxpayer")] += _n(k.get("se_earnings"))
        taxable_int += _n(k.get("interest"))
        ord_div += _n(k.get("dividends"))
        qual_div += _n(k.get("qualified_div"))
    if any(_n(k.get("interest")) or _n(k.get("dividends")) for k in k1):
        # K-1 interest and dividends flow to lines 2b/3a/3b
        for l in rt.lines:
            if l.form == "1040" and l.line == "2b":
                l.amount = round(taxable_int); l.source += " + K-1"
            if l.form == "1040" and l.line == "3a":
                l.amount = round(qual_div); l.source += " + K-1"
            if l.form == "1040" and l.line == "3b":
                l.amount = round(ord_div); l.source += " + K-1"

    # SE tax (per person)
    se_tax_total = 0.0
    half_se = 0.0
    w2_ss_by_person = {"taxpayer": 0.0, "spouse": 0.0}
    for w in w2:
        w2_ss_by_person[w.get("owner", "taxpayer")] += _n(w.get("ss_wages", w.get("wages")))
    se_detail = {}
    for who, earn in se_earn_by_person.items():
        if earn <= 0:
            continue
        base = earn * v("se_factor")
        if base < 400:
            continue
        ss_room = max(0, v("ss_wage_base") - w2_ss_by_person[who])
        se = min(base, ss_room) * v("se_ss_rate") + base * v("se_med_rate")
        se_detail[who] = (base, se)
        se_tax_total += se
        half_se += se / 2
    if se_tax_total:
        rt.add("Sch SE", "12", "Self-employment tax", se_tax_total)
        rt.add("Sch SE", "13", "Deduction for one-half of SE tax", half_se)

    # Schedule 1, Part I
    sch1_income = 0
    sch1_income += rt.add("Sch 1", "3", "Business income (Schedule C)", c_net_total)
    rental_allowed = rental_net
    unemp = rt.add("Sch 1", "7", "Unemployment compensation", _n(oth.get("unemployment")), oth.get("source", ""))
    other = rt.add("Sch 1", "8z", "Other income", _n(oth.get("other")), oth.get("source", ""))
    sch1_income += unemp + other

    # Adjustments (Schedule 1, Part II)
    adj_lines = {
        "13": ("HSA deduction", _n(adj.get("hsa"))),
        "15": ("Deductible part of SE tax", half_se),
        "16": ("SEP, SIMPLE, solo 401(k)", _n(adj.get("se_retirement"))),
        "17": ("Self-employed health insurance", _n(adj.get("se_health_insurance"))),
        "20": ("IRA deduction", _n(adj.get("ira"))),
        "21": ("Student loan interest", min(2500, _n(adj.get("student_loan_interest")))),
        "24z": ("Other adjustments", _n(adj.get("other"))),
    }
    adjustments = 0
    for ln, (lab, amt) in adj_lines.items():
        if amt:
            adjustments += rt.add("Sch 1", ln, lab, amt)
    if _n(adj.get("student_loan_interest")):
        rt.flag("warn", "Student loan interest deduction phases out with income (Form 1040 instructions worksheet): confirm the amount.")
    if _n(adj.get("ira")):
        rt.flag("warn", "IRA deduction is limited if covered by a workplace plan: confirm with the IRA Deduction Worksheet.")

    # Rental passive loss allowance (simplified $25,000 rule; MAGI before SS)
    pre_magi = wages + taxable_int + ord_div + ira_tax + pen_tax + cg + c_net_total + k1_ord + k1_rent + unemp + other - half_se
    if rental_net < 0:
        lo, hi = R["rental_allowance_phase"][0]
        allow = max(0, v("rental_allowance") - 0.5 * max(0, pre_magi - lo))
        rental_allowed = -min(-rental_net, allow)
        if rental_allowed != rental_net:
            rt.flag("warn", f"Rental loss limited to ${-rental_allowed:,.0f} (passive rules, Form 8582). Suspended loss carries forward.")
    sch_e = rental_allowed + k1_ord + k1_rent
    sch1_income += rt.add("Sch 1", "5", "Rental real estate, partnerships, S corps (Schedule E)", sch_e)
    rt.add("Sch 1", "10", "Total additional income", sch1_income)
    rt.add("Sch 1", "26", "Total adjustments", adjustments)
    rt.add("1040", "8", "Additional income from Schedule 1", sch1_income)

    # Social Security (Pub 915 Worksheet 1)
    ss_total = _sum(ssa, "net_benefits")
    rt.add("1040", "6a", "Social Security benefits", ss_total, _src(ssa, "net_benefits"))
    other_inc = wages + taxable_int + ord_div + ira_tax + pen_tax + cg + sch1_income
    adj_for_ss = adjustments - adj_lines["21"][1]
    ss_taxable = 0.0
    if ss_total > 0:
        l2 = ss_total * 0.5
        l7 = l2 + other_inc + tax_exempt - adj_for_ss
        together = st == "mfs" and not org.get("mfs_lived_apart_all_year")
        key = "mfs_together" if together else ("mfj" if st == "mfj" else "other")
        l8 = R["ss_base"][0][key]
        l9 = l7 - l8
        if l9 > 0:
            l10 = R["ss_adjusted_base"][0][key] - l8
            l11 = max(0, l9 - l10)
            l12 = min(l9, l10)
            l14 = min(l2, l12 / 2)
            l16 = l14 + l11 * 0.85
            ss_taxable = min(l16, ss_total * 0.85)
        rt.info["ss_provisional_income"] = round(l7)
    ss_taxable = rt.add("1040", "6b", "Social Security, taxable (Pub 915 worksheet)", ss_taxable)

    total_income = rt.add("1040", "9", "Total income", wages + taxable_int + ord_div + ira_tax + pen_tax + ss_taxable + cg + sch1_income)
    rt.add("1040", "10", "Adjustments to income", adjustments)
    agi = rt.add("1040", "11a", "Adjusted gross income", total_income - adjustments)
    rt.add("1040", "11b", "AGI (carried to page 2)", agi)
    magi = agi  # no foreign exclusions handled

    # ---------- Deductions ----------
    n65 = sum(1 for p in people if is_65(p))
    nblind = sum(1 for p in people if p.get("blind"))
    married = st in ("mfj", "mfs", "qss")
    add_each = v("add_std_married") if married else v("add_std_unmarried")
    std = v("std_ded", st)
    if tp.get("dependent_of_another"):
        earned = wages + max(0, c_net_total - half_se)
        std = min(std, max(v("std_ded_dependent_min"), earned + v("std_ded_dependent_earned_add")))
    std += (n65 + nblind) * add_each

    # Itemized (Schedule A)
    med = max(0, _n(itm.get("medical")) - v("medical_floor") * agi)
    salt_raw = _n(itm.get("state_local_income_tax")) + _n(itm.get("real_estate_tax")) + _n(itm.get("personal_property_tax"))
    cap_amt = v("salt_cap", st)
    cap_amt = max(v("salt_floor", st), cap_amt - v("salt_phaseout_rate") * max(0, magi - v("salt_phaseout_start", st)))
    salt = min(salt_raw, cap_amt)
    mort = _n(itm.get("mortgage_interest")) + _n(itm.get("investment_interest"))
    charity_given = _n(itm.get("charity_cash")) + _n(itm.get("charity_noncash"))
    charity = max(0, min(charity_given, 0.6 * agi) - v("charity_agi_floor") * agi)
    other_itm = _n(itm.get("other"))
    itemized = med + salt + mort + charity + other_itm
    # 2/37 limit for the 37% bracket (IRC 68 as amended)
    top37 = v("brackets", st)[-1][0]
    ti_before = agi - itemized
    if ti_before + itemized > top37 and itemized > 0:
        excess = ti_before + itemized - top37
        itemized -= v("itemized_37_reduction") * min(itemized, excess)
    use_itemized = bool(org.get("force_itemize")) or itemized > std
    if st == "mfs" and org.get("spouse_itemizes"):
        use_itemized = True
    if use_itemized:
        rt.add("Sch A", "4", "Medical over 7.5% of AGI", med)
        rt.add("Sch A", "5e", "State and local taxes (capped)", salt)
        rt.add("Sch A", "10", "Interest you paid", mort)
        rt.add("Sch A", "14", "Gifts to charity (after 0.5% AGI floor)", charity)
        rt.add("Sch A", "17", "Total itemized", itemized)
        if salt_raw > salt:
            rt.flag("info", f"SALT capped: ${salt_raw:,.0f} paid, ${salt:,.0f} allowed.")
    ded = rt.add("1040", "12e", "Standard deduction" if not use_itemized else "Itemized deductions (Schedule A)", itemized if use_itemized else std)
    rt.info["standard_deduction"] = round(std)
    rt.info["itemized_total"] = round(itemized)
    rt.info["used_itemized"] = use_itemized
    char_nonitem = 0
    if not use_itemized:
        char_nonitem = min(_n(itm.get("charity_cash")), v("charity_non_itemizer", "mfj" if st == "mfj" else "other"))
    char_nonitem = rt.add("1040", "12f", "Charitable deduction for non-itemizers (cash)", char_nonitem)

    # Schedule 1-A
    jt = st == "mfj"
    s1a_total = 0
    if st == "mfs" and (s1a.get("qualified_tips") or s1a.get("qualified_overtime")):
        rt.flag("warn", "Married filing separately: no tips/overtime deduction (joint return required).")
    elif st != "mfs":
        tips = min(_n(s1a.get("qualified_tips")), v("tips_max"))
        red = math.floor(max(0, magi - v("tips_ot_phaseout", "mfj" if jt else "other")) / 1000) * 100
        tips_d = max(0, tips - red)
        ot = min(_n(s1a.get("qualified_overtime")), v("overtime_max", "mfj" if jt else "other"))
        ot_d = max(0, ot - red)
        if tips_d:
            s1a_total += rt.add("Sch 1-A", "15", "Qualified tips deduction", tips_d)
        if ot_d:
            s1a_total += rt.add("Sch 1-A", "27", "Qualified overtime deduction", ot_d)
    car = min(_n(s1a.get("car_loan_interest")), v("car_interest_max"))
    if car:
        red = math.ceil(max(0, magi - v("car_interest_phaseout", "mfj" if jt else "other")) / 1000) * 200
        car_d = max(0, car - red)
        s1a_total += rt.add("Sch 1-A", "36", "Car loan interest deduction (new US-assembled vehicle)", car_d)
        rt.flag("info", "Car loan interest: vehicle must be new, US final assembly, bought after 2024; VIN goes on Schedule 1-A line 28.")
    per = max(0, v("senior_deduction") - v("senior_phaseout_rate") * max(0, magi - v("senior_phaseout", "mfj" if jt else "other")))
    seniors = 0
    if st != "mfs":
        if is_65(tp) and tp.get("ssn_valid", True):
            seniors += per
        if jt and sp and is_65(sp) and sp.get("ssn_valid", True):
            seniors += per
    elif any(is_65(p) for p in people):
        rt.flag("warn", "Married filing separately: the $6,000 senior deduction needs a joint return.")
    if seniors:
        s1a_total += rt.add("Sch 1-A", "43", "Enhanced deduction for seniors", seniors)
    rt.add("Sch 1-A", "44", "Total additional deductions", s1a_total)
    s1a_total = rt.add("1040", "13a", "Additional deductions from Schedule 1-A", s1a_total)

    # QBI (Form 8995 / 8995-A simplified)
    ti_before_qbi = max(0, agi - ded - char_nonitem - s1a_total)
    se_all = sum(max(0, x) for x in se_earn_by_person.values())
    qbi_net = qbi_total
    if c_net_total > 0:
        # Schedule C QBI is reduced by the deductible part of SE tax, SE health insurance and SE retirement (Form 8995 instructions)
        qbi_net -= half_se * (c_net_total / se_all if se_all else 0) + _n(adj.get("se_health_insurance")) + _n(adj.get("se_retirement"))
    qbi_ded = 0.0
    if qbi_net > 0:
        thr = v("qbi_threshold", "mfj" if jt else ("mfs" if st == "mfs" else "other"))
        end = v("qbi_phase_end", "mfj" if jt else ("mfs" if st == "mfs" else "other"))
        tent = 0.2 * qbi_net
        if ti_before_qbi > thr:
            frac = min(1, (ti_before_qbi - thr) / (end - thr))
            wage_lim = 0.5 * qbi_w2
            if qbi_sstb:
                tent = tent * (1 - frac)
                wage_lim = wage_lim * (1 - frac)
            if wage_lim < tent:
                tent = tent - frac * (tent - wage_lim)
            rt.flag("warn", "QBI above the threshold: W-2 wage/property limits applied (simplified Form 8995-A). Check UBIA and SSTB status.")
        cap_q = 0.2 * max(0, ti_before_qbi - (net_cg_pref + qual_div))
        qbi_ded = min(tent, cap_q)
        if qbi_total >= v("qbi_min_active_income"):
            qbi_ded = max(qbi_ded, min(v("qbi_min_deduction"), cap_q))
    elif qbi_total < 0:
        rt.flag("info", f"Negative QBI ${qbi_total:,.0f} carries forward as a QBI loss.")
    qbi_ded = rt.add("1040", "13b", "Qualified business income deduction", qbi_ded)
    total_ded = rt.add("1040", "14", "Total deductions", ded + char_nonitem + s1a_total + qbi_ded)
    ti = rt.add("1040", "15", "Taxable income", max(0, agi - total_ded))

    # ---------- Tax ----------
    if qual_div > 0 or net_cg_pref > 0:
        tax, qinfo = qdcg_tax(ti, qual_div, net_cg_pref, st)
        rt.info["zero_rate_room"] = round(qinfo["zero_rate_room"])
        method = "QDCG worksheet"
    else:
        tax, method = regular_tax(ti, st), "Tax Table" if ti < 100000 else "Tax Computation Worksheet"
    tax = rt.add("1040", "16", f"Tax ({method})", tax)
    if agi > v("amt_exemption", st) * 2 or (use_itemized and salt > 10000 and agi > 200000):
        rt.flag("warn", "Possible AMT: check Form 6251 (PolicyEngine cross-check reports AMT).")
    rt.add("1040", "17", "Schedule 2, line 3 (AMT etc.)", 0)
    l18 = rt.add("1040", "18", "Lines 16 + 17", tax)

    # Credits: CTC / ODC (Schedule 8812)
    kids = [d for d in org.get("dependents", []) if d.get("born") and age_at_year_end(d) is not None and age_at_year_end(d) < 17 and d.get("ssn_valid", True)]
    others = [d for d in org.get("dependents", []) if d not in kids]
    ctc_max = len(kids) * v("ctc_per_child") + len(others) * v("odc_per_dependent")
    start = v("ctc_phaseout_start", "mfj" if jt else "other")
    ctc_red = math.ceil(max(0, magi - start) / 1000) * 50
    ctc_total = max(0, ctc_max - ctc_red)
    foreign_tax = _sum(d1099, "foreign_tax")
    ftc = foreign_tax if 0 < foreign_tax <= v("foreign_tax_direct_limit", "mfj" if jt else "other") else 0
    if foreign_tax and not ftc:
        rt.flag("warn", f"Foreign tax ${foreign_tax:,.0f} is over the direct-credit limit: Form 1116 needed.")
    nonref_other = ftc + other_nr_credits
    ctc_used = min(ctc_total, max(0, l18 - nonref_other))
    rt.add("1040", "19", "Child tax credit / credit for other dependents", ctc_used)
    sch3 = rt.add("1040", "20", "Schedule 3, line 8 (foreign tax, other credits)", min(nonref_other, l18))
    l22 = rt.add("1040", "22", "Tax after credits", max(0, l18 - ctc_used - sch3))

    # Schedule 2 other taxes
    earned_w = sum(_n(w.get("medicare_wages", w.get("wages"))) for w in w2)
    se_base_total = sum(b for b, _ in se_detail.values())
    addl_med = max(0, earned_w + se_base_total - v("addl_medicare_threshold", st if st in ("mfj", "mfs") else "other")) * v("addl_medicare_rate")
    nii = taxable_int + ord_div + max(cg, 0) + max(0, rental_allowed) + sum(_n(k.get("passive_income")) for k in k1)
    nii = max(0, nii - _n(org.get("investment_expenses")))
    niit = max(0, min(nii, magi - v("niit_threshold", st if st in ("mfj", "mfs", "qss") else "other"))) * v("niit_rate")
    early = sum(_n(r.get("taxable")) for r in r1099 if str(r.get("code", "")).startswith("1")) * v("early_dist_rate")
    if early:
        rt.flag("warn", "Early distribution (1099-R code 1): 10% extra tax applied. Check Form 5329 exceptions.")
    sch2 = 0
    if se_tax_total:
        sch2 += rt.add("Sch 2", "4", "Self-employment tax", se_tax_total)
    if early:
        sch2 += rt.add("Sch 2", "8", "Additional tax on early distributions", early)
    if addl_med:
        sch2 += rt.add("Sch 2", "11", "Additional Medicare Tax (Form 8959)", addl_med)
    if niit:
        sch2 += rt.add("Sch 2", "12", "Net investment income tax (Form 8960)", niit)
    sch2 = rt.add("1040", "23", "Other taxes (Schedule 2, line 21)", sch2)
    total_tax = rt.add("1040", "24a", "Total tax", l22 + sch2)
    rt.add("1040", "24c", "Total tax (with Form 1062)", total_tax)

    # Payments
    wh_w2 = rt.add("1040", "25a", "Withholding: W-2", _sum(w2, "fed_wh"), _src(w2, "fed_wh"))
    wh_1099 = rt.add("1040", "25b", "Withholding: 1099 / SSA-1099", _sum(r1099, "fed_wh") + _sum(ssa, "fed_wh") + _sum(d1099, "fed_wh") + _sum(i1099, "fed_wh"))
    wh = rt.add("1040", "25d", "Total withholding", wh_w2 + wh_1099)
    est = rt.add("1040", "26", "2026 estimated payments + applied from 2025", sum(_n(x) for x in pay.get("estimates", [])) + _n(pay.get("prior_year_applied")))

    # EITC
    eitc = 0.0
    earned = wages + c_net_total - half_se
    inv_inc = taxable_int + tax_exempt + ord_div + max(0, cg)
    nq = min(3, len([d for d in org.get("dependents", []) if d.get("eitc_qualifying", age_at_year_end(d) is not None and age_at_year_end(d) < 19)]))
    if earned > 0 and inv_inc <= v("eitc_investment_income_limit") and st != "mfs":
        ea, mx, s_o, e_o, s_j, e_j = R["eitc"][0][nq]
        s0, e0 = (s_j, e_j) if jt else (s_o, e_o)
        ok_age = nq > 0 or any(25 <= (age_at_year_end(p) or 0) <= 64 for p in people)
        if ok_age:
            phase_in = min(earned, ea) * (mx / ea)
            inc = max(agi, earned)
            phase_out = max(0, inc - s0) * (mx / (e0 - s0))
            eitc = max(0, min(phase_in, mx) - phase_out)
            if eitc:
                rt.flag("info", "EITC computed by formula; the IRS EIC Table rounds in $50 bands, so software may differ by a few dollars.")
    eitc = rt.add("1040", "27a", "Earned income credit", eitc)
    # ACTC
    actc = 0.0
    unused = ctc_total - ctc_used
    if unused > 0 and kids:
        actc = min(unused, len(kids) * v("actc_max_per_child"), 0.15 * max(0, earned - v("actc_earned_floor")))
    actc = rt.add("1040", "28", "Additional child tax credit", actc)
    ref_other = rt.add("1040", "31", "Schedule 3, line 15 (other refundable credits)", other_ref_credits)
    ref = rt.add("1040", "32a", "Total refundable credits", eitc + actc + ref_other)
    payments = rt.add("1040", "33", "Total payments", wh + est + ref)
    if payments > total_tax:
        rt.add("1040", "34", "Overpaid (refund)", payments - total_tax)
    else:
        rt.add("1040", "37", "Amount you owe", total_tax - payments)

    # Estimated tax penalty screen (Form 2210 safe harbors)
    owe = total_tax - payments
    py = org.get("prior_year", {})
    if owe >= 1000:
        safe_py = _n(py.get("total_tax")) * (1.1 if _n(py.get("agi")) > (150000 if st != "mfs" else 75000) else 1.0)
        if (wh + est) < min(0.9 * total_tax, safe_py if py.get("total_tax") is not None else 0.9 * total_tax):
            rt.flag("warn", "Owes $1,000+ and payments are under the safe harbor: Form 2210 penalty likely (IRS can bill it).")

    # Summary
    marg = 0
    for start_b, rate in v("brackets", st):
        if ti > start_b:
            marg = rate
    rt.info.update({
        "agi": agi, "taxable_income": ti, "total_tax": total_tax, "payments": payments,
        "refund_or_owe": payments - total_tax, "marginal_rate": marg,
        "effective_rate": round(total_tax / total_income, 4) if total_income > 0 else 0,
        "ss_total": round(ss_total), "ss_taxable": ss_taxable, "senior_deduction": round(seniors),
        "n65": n65, "magi": magi, "se_tax": round(se_tax_total), "niit": round(niit),
        "qbi_deduction": qbi_ded, "ctc_total": round(ctc_total), "eitc": eitc,
        "charity_given": charity_given, "qcd": qcd, "rmd_age_people": [age_at_year_end(p) for p in people],
        "ira_taxable": ira_tax, "pension_taxable": pen_tax, "wages": wages, "schedule_c_net": round(c_net_total),
        "line_note": FORM_LINE_NOTE,
    })
    return rt
