"""Second opinion from PolicyEngine-US (open source, AGPL-3.0, github.com/PolicyEngine/policyengine-us).

Builds the same household from the organizer, runs PolicyEngine for 2026, and
returns federal and New York figures. Used two ways:
  1. cross-check: our Form 1040 lines must agree with PolicyEngine;
  2. NY return: PolicyEngine computes NY (and NYC) tax; we map it to IT-201 lines.
Needs the policyengine-us package (see README: tools/setup_pe.sh).
"""
from __future__ import annotations

from .individual import _n, _sum

YEAR = 2026


def _age(p):
    return YEAR - int(p["born"][:4]) if p and p.get("born") else 40


def situation(org: dict) -> dict:
    st = org["filing_status"]
    tp = org.get("taxpayer", {})
    sp = org.get("spouse") if st == "mfj" else None
    people = {"head": {"age": {YEAR: _age(tp)}, "is_blind": {YEAR: bool(tp.get("blind"))}}}
    if sp:
        people["spouse"] = {"age": {YEAR: _age(sp)}, "is_blind": {YEAR: bool(sp.get("blind"))}}
    for i, d in enumerate(org.get("dependents", [])):
        people[f"dep{i}"] = {"age": {YEAR: _age(d)}, "is_tax_unit_dependent": {YEAR: True}}

    def put(who, var, amt):
        if not amt:
            return
        who = "spouse" if (who == "spouse" and sp) else "head"
        cur = people[who].get(var, {}).get(YEAR, 0)
        people[who][var] = {YEAR: cur + amt}

    for w in org.get("w2", []):
        put(w.get("owner", "taxpayer"), "employment_income", _n(w.get("wages")))
    for s in org.get("ssa1099", []):
        put(s.get("owner", "taxpayer"), "social_security_retirement", _n(s.get("net_benefits")))
    for r in org.get("r1099", []):
        var = "taxable_ira_distributions" if r.get("ira") else ("taxable_public_pension_income" if r.get("govt_pension") else "taxable_private_pension_income")
        put(r.get("owner", "taxpayer"), var, _n(r.get("taxable")))
    put("taxpayer", "taxable_interest_income", _sum(org.get("int1099", []), "taxable") + sum(_n(k.get("interest")) for k in org.get("k1", [])))
    put("taxpayer", "tax_exempt_interest_income", _sum(org.get("int1099", []), "tax_exempt"))
    d = org.get("div1099", [])
    k1 = org.get("k1", [])
    q = _sum(d, "qualified") + sum(_n(k.get("qualified_div")) for k in k1)
    o = _sum(d, "ordinary") + sum(_n(k.get("dividends")) for k in k1)
    put("taxpayer", "qualified_dividend_income", q)
    put("taxpayer", "non_qualified_dividend_income", o - q)
    cap = org.get("capital", {})
    put("taxpayer", "long_term_capital_gains", _n(cap.get("lt_gain")) + _sum(d, "cap_gain_dist") - _n(cap.get("lt_carryover")))
    put("taxpayer", "short_term_capital_gains", _n(cap.get("st_gain")) - _n(cap.get("st_carryover")))
    for c in org.get("schedule_c", []):
        exp = sum(_n(x) for k, x in c.get("expenses", {}).items() if k != "meals") + 0.5 * _n(c.get("expenses", {}).get("meals"))
        net = _n(c.get("gross")) - _n(c.get("returns")) - _n(c.get("cogs")) + _n(c.get("other_income")) - exp - _n(c.get("home_office"))
        put(c.get("owner", "taxpayer"), "self_employment_income", net)
    for k in k1:
        put(k.get("owner", "taxpayer"), "partnership_s_corp_income", _n(k.get("ordinary")))
        put(k.get("owner", "taxpayer"), "w2_wages_from_qualified_business", _n(k.get("w2_wages")))
    rent = org.get("rental", [])
    put("taxpayer", "rental_income", sum(_n(r.get("rents")) - _n(r.get("expenses")) - _n(r.get("depreciation")) for r in rent))
    oth = org.get("other_income", {})
    put("taxpayer", "unemployment_compensation", _n(oth.get("unemployment")))
    put("taxpayer", "miscellaneous_income", _n(oth.get("other")))
    adj = org.get("adjustments", {})
    put("taxpayer", "self_employed_health_insurance_premiums", _n(adj.get("se_health_insurance")))
    put("taxpayer", "self_employed_pension_contributions", _n(adj.get("se_retirement")))
    put("taxpayer", "student_loan_interest", _n(adj.get("student_loan_interest")))
    itm = org.get("itemized", {})
    put("taxpayer", "real_estate_taxes", _n(itm.get("real_estate_tax")))
    put("taxpayer", "deductible_mortgage_interest", _n(itm.get("mortgage_interest")))
    put("taxpayer", "charitable_cash_donations", _n(itm.get("charity_cash")))
    put("taxpayer", "charitable_non_cash_donations", _n(itm.get("charity_noncash")))
    s1a = org.get("schedule_1a", {})
    put("taxpayer", "tip_income", _n(s1a.get("qualified_tips")))
    put("taxpayer", "fsla_overtime_premium", _n(s1a.get("qualified_overtime")))
    if _n(s1a.get("qualified_tips")):
        people["head"]["tip_income_deduction_occupation_requirement_met"] = {YEAR: True}  # we confirm the tipped occupation at intake

    members = list(people)
    sit = {
        "people": people,
        "tax_units": {"tu": {"members": members}},
        "families": {"f": {"members": members}},
        "spm_units": {"s": {"members": members}},
        "households": {"h": {"members": members, "state_code": {YEAR: org.get("state", "NY")},
                              "in_nyc": {YEAR: bool(org.get("nyc_resident"))}}},
    }
    if sp:
        sit["marital_units"] = {"m": {"members": ["head", "spouse"]}}
    if st == "hoh":
        sit["tax_units"]["tu"]["filing_status"] = {YEAR: "HEAD_OF_HOUSEHOLD"}
    if _n(s1a.get("car_loan_interest")):
        sit["households"]["h"]["auto_loan_interest"] = {YEAR: _n(s1a.get("car_loan_interest"))}
    return sit


FED_VARS = ["adjusted_gross_income", "taxable_income", "income_tax_before_credits", "income_tax_before_refundable_credits",
            "income_tax", "self_employment_tax", "net_investment_income_tax", "additional_medicare_tax",
            "alternative_minimum_tax", "eitc", "refundable_ctc", "non_refundable_ctc", "taxable_social_security",
            "standard_deduction", "qualified_business_income_deduction", "additional_senior_deduction", "tax_unit_itemizes"]
NY_VARS = ["ny_agi", "ny_pension_exclusion", "ny_standard_deduction", "ny_itemized_deductions", "ny_exemptions",
           "ny_taxable_income", "ny_income_tax_before_credits", "ny_household_credit", "ny_eitc",
           "ny_non_refundable_credits", "ny_refundable_credits", "ny_income_tax", "nyc_income_tax"]


def run(org: dict) -> dict:
    from policyengine_us import Simulation  # imported here so the main engine needs no extra packages
    sim = Simulation(situation=situation(org))
    out = {}
    for var in FED_VARS + (NY_VARS if org.get("state", "NY") == "NY" else []):
        try:
            val = sim.calculate(var, YEAR)
            out[var] = float(val.sum()) if var != "tax_unit_itemizes" else bool(val[0])
        except Exception as e:  # a variable missing in a PolicyEngine version should not stop the run
            out[var] = f"error: {type(e).__name__}"
    return out
