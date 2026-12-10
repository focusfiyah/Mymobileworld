"""New York State (and NYC) return, Form IT-201, from PolicyEngine-US.

PolicyEngine computes NY: pension exclusion ($20,000 for 59 1/2+ private pensions and IRAs,
government pensions fully excluded), Social Security subtraction, standard or itemized
deduction, dependent exemptions, NYS tax, household credit, Empire State child credit,
NYS EITC and NYC resident tax. We map the results to IT-201 lines.
Line numbers are from the 2025 IT-201; check them against the 2026 form.
"""
from __future__ import annotations

from .individual import Return, _n

NY_FORM = "IT-201"


def build(org: dict, fed: Return, pe: dict) -> Return:
    rt = Return(org.get("client_id", "client"), org["filing_status"])
    g = lambda k: float(pe.get(k, 0)) if not isinstance(pe.get(k), str) else 0.0
    if any(isinstance(pe.get(k), str) for k in ("ny_agi", "ny_income_tax")):
        rt.flag("error", "PolicyEngine could not compute NY for this client: prepare the NY return by hand.")
        return rt
    rt.add(NY_FORM, "19", "Federal adjusted gross income", fed.info["agi"], "Form 1040 line 11a")
    if fed.info.get("ss_taxable"):
        rt.add(NY_FORM, "27", "Taxable Social Security (subtracted: NY does not tax it)", fed.info["ss_taxable"])
    if g("ny_pension_exclusion"):
        rt.add(NY_FORM, "26", "Pension and annuity income exclusion (incl. government pensions)", g("ny_pension_exclusion"))
    rt.add(NY_FORM, "33", "New York adjusted gross income", g("ny_agi"))
    item, std = g("ny_itemized_deductions"), g("ny_standard_deduction")
    rt.add(NY_FORM, "34", "NY itemized deduction" if item > std else "NY standard deduction", max(item, std))
    if g("ny_exemptions"):
        rt.add(NY_FORM, "36", "Dependent exemptions", g("ny_exemptions"))
    rt.add(NY_FORM, "37", "Taxable income", g("ny_taxable_income"))
    rt.add(NY_FORM, "39", "NYS tax", g("ny_income_tax_before_credits"))
    if g("ny_household_credit"):
        rt.add(NY_FORM, "40", "NYS household credit", g("ny_household_credit"))
    nys_after = g("ny_income_tax_before_credits") - g("ny_non_refundable_credits")
    rt.add(NY_FORM, "46", "Total NYS taxes (after nonrefundable credits)", max(0, nys_after))
    nyc = g("nyc_income_tax")
    if org.get("nyc_resident"):
        rt.add(NY_FORM, "54", "NYC resident tax (net of NYC credits; see IT-201 lines 47-54)", nyc)
    refundable = g("ny_refundable_credits")
    if refundable:
        rt.add(NY_FORM, "63-70", "Refundable credits (Empire State child credit, NYS EIC, etc.)", refundable)
    total_tax = max(0, nys_after) + (max(0, nyc) if org.get("nyc_resident") else 0)
    rt.add(NY_FORM, "62", "Total NYS + NYC taxes", total_tax)
    wh = sum(_n(x.get("state_wh")) for k in ("w2", "r1099", "ssa1099") for x in org.get(k, []))
    est = sum(_n(x) for x in org.get("ny_estimates", []))
    rt.add(NY_FORM, "72", "NYS (and NYC) tax withheld", wh, "W-2 box 17 / 1099-R box 14")
    if est:
        rt.add(NY_FORM, "75", "NY estimated payments", est)
    pay = wh + est + refundable + (-nyc if (org.get("nyc_resident") and nyc < 0) else 0)
    rt.add(NY_FORM, "76", "Total payments and refundable credits", pay)
    bal = pay - total_tax
    rt.add(NY_FORM, "78" if bal >= 0 else "80", "NY refund" if bal >= 0 else "NY amount you owe", abs(bal))
    rt.info.update({"ny_agi": round(g("ny_agi")), "ny_tax": round(total_tax), "ny_refund_or_owe": round(bal),
                    "ny_pension_exclusion": round(g("ny_pension_exclusion")), "nyc_tax": round(nyc)})
    rt.flag("info", "NY line numbers follow the 2025 IT-201; check them on the 2026 form. NYC tax withheld is counted with NYS withholding: split it if the W-2 shows NYC in box 19.")
    return rt
