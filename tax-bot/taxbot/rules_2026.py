"""Tax year 2026 numbers. Every number has a source (checked 2026-12-10).

Re-check each fall when the IRS publishes the next year's Rev. Proc., and in
January when the final forms come out. Draft 2026 Form 1040 and Schedule 1-A
were read on 2026-12-10 (irs.gov/pub/irs-dft/f1040--dft.pdf, irs-pdf/f1040s1a.pdf).
"""

RP = "https://www.irs.gov/pub/irs-drop/rp-25-32.pdf"  # Rev. Proc. 2025-32 (TY2026)
F1040_DRAFT = "https://www.irs.gov/pub/irs-dft/f1040--dft.pdf"
S1A = "https://www.irs.gov/pub/irs-pdf/f1040s1a.pdf"
P915 = "https://www.irs.gov/publications/p915"
SSA_BASE = "https://www.ssa.gov/oact/cola/cbb.html"
OBBBA = "https://www.irs.gov/newsroom/one-big-beautiful-bill-act-tax-deductions-for-working-americans-and-seniors"
I1040 = "https://www.irs.gov/instructions/i1040gi"
IRC = "https://www.law.cornell.edu/uscode/text/26"

YEAR = 2026
STATUSES = ("single", "mfj", "mfs", "hoh", "qss")

# (value, source) pairs. tools/check_rules.py fails if any value lacks a source.
R = {
    # Rev. Proc. 2025-32 sec. 4.01: (bracket start, rate)
    "brackets": ({
        "mfj": [(0, .10), (24800, .12), (100800, .22), (211400, .24), (403550, .32), (512450, .35), (768700, .37)],
        "qss": [(0, .10), (24800, .12), (100800, .22), (211400, .24), (403550, .32), (512450, .35), (768700, .37)],
        "hoh": [(0, .10), (17700, .12), (67450, .22), (105700, .24), (201750, .32), (256200, .35), (640600, .37)],
        "single": [(0, .10), (12400, .12), (50400, .22), (105700, .24), (201775, .32), (256225, .35), (640600, .37)],
        "mfs": [(0, .10), (12400, .12), (50400, .22), (105700, .24), (201775, .32), (256225, .35), (384350, .37)],
    }, RP + " sec. 4.01"),
    # sec. 4.03: max 0% and max 15% rate amounts
    "cg_zero_max": ({"mfj": 98900, "qss": 98900, "mfs": 49450, "hoh": 66200, "single": 49450}, RP + " sec. 4.03"),
    "cg_15_max": ({"mfj": 613700, "qss": 613700, "mfs": 306850, "hoh": 579600, "single": 545500}, RP + " sec. 4.03"),
    # sec. 4.14
    "std_ded": ({"mfj": 32200, "qss": 32200, "hoh": 24150, "single": 16100, "mfs": 16100}, RP + " sec. 4.14(1)"),
    "std_ded_dependent_min": (1350, RP + " sec. 4.14(2)"),
    "std_ded_dependent_earned_add": (450, RP + " sec. 4.14(2)"),
    "add_std_married": (1650, RP + " sec. 4.14(3)"),
    "add_std_unmarried": (2050, RP + " sec. 4.14(3)"),
    # Draft 2026 Form 1040 line 12d: born before January 2, 1962 = 65+
    "age65_born_before": ("1962-01-02", F1040_DRAFT + " line 12d"),
    # sec. 4.05 child tax credit
    "ctc_per_child": (2200, RP + " sec. 4.05(1)"),
    "actc_max_per_child": (1700, RP + " sec. 4.05(2)"),
    "odc_per_dependent": (500, IRC + "/24 (h)(4)"),
    "ctc_phaseout_start": ({"mfj": 400000, "other": 200000}, IRC + "/24 (h)(3)"),
    "actc_earned_floor": (2500, IRC + "/24 (d)(1)(B)"),
    # sec. 4.06 EITC: (earned income amount, max credit, phaseout start other, phaseout end other, start mfj, end mfj)
    "eitc": ({
        0: (8680, 664, 10860, 19540, 18140, 26820),
        1: (13020, 4427, 23890, 51593, 31160, 58863),
        2: (18290, 7316, 23890, 58629, 31160, 65899),
        3: (18290, 8231, 23890, 62974, 31160, 70244),
    }, RP + " sec. 4.06(1)"),
    "eitc_investment_income_limit": (12200, RP + " sec. 4.06(2)"),
    # sec. 4.10 AMT (our engine flags AMT risk; PolicyEngine computes it)
    "amt_exemption": ({"mfj": 140200, "qss": 140200, "single": 90100, "hoh": 90100, "mfs": 70100}, RP + " sec. 4.10"),
    # sec. 4.26 QBI
    "qbi_threshold": ({"mfj": 403500, "mfs": 201775, "other": 201750}, RP + " sec. 4.26"),
    "qbi_phase_end": ({"mfj": 553500, "mfs": 276775, "other": 276750}, RP + " sec. 4.26"),
    "qbi_min_deduction": (400, IRC + "/199A (i) (OBBBA sec. 70105); " + RP + " sec. 3.12"),
    "qbi_min_active_income": (1000, IRC + "/199A (i)"),
    # Pub 915 (2026 edition)
    "ss_base": ({"mfj": 32000, "mfs_together": 0, "other": 25000}, P915),
    "ss_adjusted_base": ({"mfj": 44000, "mfs_together": 0, "other": 34000}, P915),
    # Schedule 1-A (2026)
    "tips_max": (25000, S1A + " line 9"),
    "overtime_max": ({"mfj": 25000, "other": 12500}, S1A + " line 21"),
    "tips_ot_phaseout": ({"mfj": 300000, "other": 150000}, S1A + " lines 11, 23"),
    "car_interest_max": (10000, S1A + " line 30"),
    "car_interest_phaseout": ({"mfj": 200000, "other": 100000}, S1A + " line 32"),
    "senior_deduction": (6000, S1A + " line 41"),
    "senior_phaseout": ({"mfj": 150000, "other": 75000}, S1A + " line 38"),
    "senior_phaseout_rate": (0.06, S1A + " line 40"),
    # Itemized deductions (OBBBA changes from 2026)
    "salt_cap": ({"mfs": 20200, "other": 40400}, IRC + "/164 (b)(7) (OBBBA sec. 70120)"),
    "salt_phaseout_start": ({"mfs": 252500, "other": 505000}, IRC + "/164 (b)(7)"),
    "salt_phaseout_rate": (0.30, IRC + "/164 (b)(7)"),
    "salt_floor": ({"mfs": 5000, "other": 10000}, IRC + "/164 (b)(7)"),
    "charity_agi_floor": (0.005, IRC + "/170 (b)(1)(I) (OBBBA sec. 70425)"),
    "charity_non_itemizer": ({"mfj": 2000, "other": 1000}, F1040_DRAFT + " line 12f; " + IRC + "/170 (p)"),
    "itemized_37_reduction": (2 / 37, IRC + "/68 (OBBBA sec. 70111)"),
    "medical_floor": (0.075, IRC + "/213 (a)"),
    "cap_loss_limit": ({"mfs": 1500, "other": 3000}, IRC + "/1211 (b)"),
    # Self-employment and Medicare
    "ss_wage_base": (184500, SSA_BASE),
    "se_factor": (0.9235, IRC + "/1402 (a)(12)"),
    "se_ss_rate": (0.124, IRC + "/1401 (a)"),
    "se_med_rate": (0.029, IRC + "/1401 (b)(1)"),
    "addl_medicare_rate": (0.009, IRC + "/3101 (b)(2)"),
    "addl_medicare_threshold": ({"mfj": 250000, "mfs": 125000, "other": 200000}, IRC + "/3101 (b)(2)"),
    "niit_rate": (0.038, IRC + "/1411"),
    "niit_threshold": ({"mfj": 250000, "qss": 250000, "mfs": 125000, "other": 200000}, IRC + "/1411 (b)"),
    "early_dist_rate": (0.10, IRC + "/72 (t)"),
    "rental_allowance": (25000, IRC + "/469 (i)"),
    "rental_allowance_phase": ((100000, 150000), IRC + "/469 (i)(3)"),
    "foreign_tax_direct_limit": ({"mfj": 600, "other": 300}, IRC + "/904 (j)"),
    # Business
    "corp_rate": (0.21, IRC + "/11 (b)"),
    "meals_deductible": (0.50, IRC + "/274 (n)"),
    "corp_charity_limit": (0.10, IRC + "/170 (b)(2)"),
    "corp_charity_floor": (0.01, IRC + "/170 (b)(2) (OBBBA sec. 70426)"),
    "dividends_received_pct": ({"lt20": 0.50, "20to80": 0.65, "80plus": 1.0}, IRC + "/243"),
    "sec179_limit": (2560000, RP + " sec. 4.24"),
    "sec179_phaseout_start": (4090000, RP + " sec. 4.24"),
}


def v(key, status=None):
    """Value of a rule. For dict rules, look up the filing status, else 'other'."""
    val = R[key][0]
    if status is None or not isinstance(val, dict):
        return val
    if status in val:
        return val[status]
    if status == "qss" and "mfj" in val:
        return val["mfj"]
    return val.get("other")
