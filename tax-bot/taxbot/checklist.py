"""What to ask the client for: missing forms and the questions every return needs answered.

Built from the organizer: last year's forms that haven't arrived, forms implied by what
we see (a 1099-R with an IRA means RMD questions), and the yes/no questions on the
2026 Form 1040 itself (digital assets) and common misses.
"""
from __future__ import annotations

from .individual import _n, age_at_year_end

DOC_KEYS = {"w2": "W-2", "ssa1099": "SSA-1099", "r1099": "1099-R", "int1099": "1099-INT", "div1099": "1099-DIV",
            "capital": "1099-B", "schedule_c": "1099-NEC / business records", "rental": "Rental income and expense records",
            "k1": "Schedule K-1"}


def individual(org: dict, ret) -> dict:
    have = {label for key, label in DOC_KEYS.items() if org.get(key)}
    missing, questions = [], []
    for f in org.get("prior_year", {}).get("forms", []):
        if f not in have:
            missing.append(f"{f}: was on last year's return, not received yet")
    st = org["filing_status"]
    people = [p for p in (org.get("taxpayer"), org.get("spouse") if st == "mfj" else None) if p]
    ages = [age_at_year_end(p) or 0 for p in people]
    if not org.get("prior_year"):
        missing.append("Last year's federal and NY returns (for carryovers and comparison)")
    if org.get("r1099") and any(r.get("ira") for r in org["r1099"]) and max(ages) >= 73:
        questions.append("Was the full 2026 required minimum distribution (RMD) taken from every IRA? A missed RMD has a 25% penalty (10% if fixed in time).")
    if max(ages, default=0) >= 71 and any(r.get("ira") for r in org.get("r1099", [])):
        questions.append("Did any IRA money go straight to a charity (QCD)? The 1099-R doesn't show it.")
    if org.get("ssa1099"):
        questions.append("Medicare premiums are on the SSA-1099 (box 3 note): needed if itemizing medical costs.")
    if any(r.get("taxable_not_determined") for r in org.get("r1099", [])):
        missing.append("Pension: total after-tax contributions and annuity start date (Simplified Method)")
    if org.get("capital") or org.get("div1099"):
        questions.append("Any stock sales not on a 1099-B, or capital loss carryover from 2025 (Schedule D last year)?")
    if org.get("schedule_c"):
        missing.append("Business: full-year income and expense totals, 1099-NEC/1099-K forms, mileage log, home office size")
        questions.append("Did the business pay anyone $600+ (contractors)? 1099-NEC forms were due Jan 31.")
    if org.get("rental"):
        missing.append("Rental: property cost, date placed in service, prior depreciation (Form 4562)")
    if org.get("dependents"):
        missing.append("Each dependent: SSN card name match, months lived with you, childcare costs (Form 2441) and 1098-T if in college")
    questions += [
        "Did you receive, sell, exchange or otherwise dispose of a digital asset (crypto) in 2026? (Required yes/no on Form 1040.)",
        "Health coverage through the Marketplace (Form 1095-A)? It must be reconciled on Form 8962.",
        "Any 1099-G (state refund or unemployment), 1099-MISC, 1099-K or gambling winnings (W-2G)?",
        "Moved, married, divorced, had a baby, sold a home or had a death in the family in 2026?",
        "2026 estimated payments: dates and amounts (federal and NY).",
        "Bank account for direct deposit of a refund (routing and account number).",
    ]
    if org.get("state") == "NY":
        questions.append("NY: county and school district, and whether you lived in NYC or Yonkers all year (residency changes NY tax).")
    if ret.info.get("used_itemized") is False and _n(org.get("itemized", {}).get("charity_cash")):
        questions.append("Cash gifts to charity: keep receipts. Non-itemizers can deduct up to $1,000 ($2,000 joint) from 2026.")
    return {"missing": missing, "questions": questions}


def business(org: dict, ret) -> dict:
    missing = ["Year-end trial balance or profit and loss, and balance sheet (beginning and end of year)",
               "Bank and credit card statements for December (to check year-end balances)",
               "Fixed asset list: purchases and sales in 2026 with dates and cost (Form 4562 / 4797)",
               "Payroll reports: Forms 941 x4, 940 and W-3 (wages must match the return)",
               "Loans: year-end balances and interest paid"]
    questions = ["Any change in owners or ownership % during 2026?",
                 "Any owner loans to or from the business?",
                 "Did the business issue all required 1099-NEC forms?",
                 "Any sales tax, NY franchise tax (CT-3 / CT-3-S / IT-204) or NYC filings due?"]
    if ret.info.get("entity_type") == "1120S":
        questions.append("Each shareholder's stock and loan basis at the start of 2026 (Form 7203).")
        questions.append("Was the owner paid a salary through payroll? Health insurance for 2%+ shareholders goes on their W-2.")
    if ret.info.get("entity_type") == "1065":
        questions.append("Each partner's capital account at the start of 2026 and any contributions during the year.")
    return {"missing": missing, "questions": questions}
