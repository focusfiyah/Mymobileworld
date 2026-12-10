"""Hand-worked checks. Each expected number was worked out by hand from the IRS worksheet named."""
import copy
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from taxbot import business, individual  # noqa: E402
from taxbot.individual import qdcg_tax, regular_tax  # noqa: E402

EX = pathlib.Path(__file__).resolve().parent.parent / "examples"


def load(name):
    return json.loads((EX / name).read_text())


def test_tax_table_midpoint():
    # Single, $46,338: Tax Table row 46,300-46,350, midpoint 46,325: 1,240 + 12% x 33,925 = 5,311
    assert regular_tax(46338, "single") == 5311
    # Over $100,000 uses the exact computation: MFJ 150,000 -> 11,600 + 22% x 49,200 = 22,424
    assert regular_tax(150000, "mfj") == 22424


def test_retiree_single_by_hand():
    r = individual.compute(load("retiree_single.json"))
    i = r.info
    # Pub 915 worksheet: provisional 70,000; 85% cap 23,800 binds
    assert i["ss_taxable"] == 23800
    assert i["agi"] == 79800
    assert i["standard_deduction"] == 16100 + 2050
    # Senior deduction: 6,000 - 6% x (79,800 - 75,000) = 5,712
    assert i["senior_deduction"] == 5712
    assert r.get("1040", "12f") == 1000  # non-itemizer cash gifts, capped at $1,000
    assert i["taxable_income"] == 54938
    # QDCG worksheet: 3,112 at 0%, 5,488 at 15% (823), ordinary 46,338 by table (5,311)
    assert r.get("1040", "16") == 6134
    assert i["refund_or_owe"] == 66


def test_self_employed_by_hand():
    r = individual.compute(load("self_employed.json"))
    i = r.info
    assert i["schedule_c_net"] == 84000          # meals at 50%
    assert i["se_tax"] == 11869                  # 84,000 x 92.35% x 15.3%
    assert i["agi"] == 62066                     # less half SE, SE health, SEP
    assert i["qbi_deduction"] == 7583            # limited to 20% of taxable income before QBI
    assert i["taxable_income"] == 30333


def test_social_security_not_taxable_below_base():
    org = {"filing_status": "single", "taxpayer": {"born": "1950-01-01"},
           "ssa1099": [{"net_benefits": 20000}], "int1099": [{"taxable": 10000}]}
    r = individual.compute(org)
    assert r.info["ss_taxable"] == 0             # 10,000 + 10,000 = 20,000 < 25,000


def test_senior_phaseout_joint():
    org = {"filing_status": "mfj", "taxpayer": {"born": "1950-01-01"}, "spouse": {"born": "1955-01-01"},
           "r1099": [{"gross": 170000, "taxable": 170000}]}
    r = individual.compute(org)
    assert r.info["senior_deduction"] == 2 * (6000 - 0.06 * 20000)


def test_mfs_gets_no_senior_deduction():
    org = {"filing_status": "mfs", "taxpayer": {"born": "1950-01-01"}, "r1099": [{"gross": 40000, "taxable": 40000}]}
    r = individual.compute(org)
    assert r.info["senior_deduction"] == 0
    assert any("joint return" in f[1] for f in r.flags)


def test_salt_cap_phase_down():
    org = {"filing_status": "single", "taxpayer": {"born": "1970-01-01"},
           "w2": [{"wages": 600000}], "itemized": {"state_local_income_tax": 50000, "mortgage_interest": 30000}}
    r = individual.compute(org)
    # cap 40,400 - 30% x (600,000 - 505,000) = 11,900
    assert r.get("Sch A", "5e") == 11900


def test_capital_loss_limit_and_carryover():
    org = {"filing_status": "single", "taxpayer": {"born": "1980-01-01"}, "w2": [{"wages": 50000}],
           "capital": {"st_gain": -4000, "lt_gain": -6000}}
    r = individual.compute(org)
    assert r.get("1040", "7a") == -3000
    assert r.info["cap_loss_carryover"] == 7000


def test_eitc_two_children():
    r = individual.compute(load("low_income_parent.json"))
    # 2 children, AGI 24,000 (HOH): max 7,316 less 21.06% x (24,000 - 23,890) = 7,293
    assert r.info["eitc"] == 7293
    assert r.get("1040", "28") == 3225           # ACTC: 15% x (24,000 - 2,500)


def test_qdcg_all_zero_rate():
    tax, _ = qdcg_tax(40000, 10000, 0, "single")
    assert tax == regular_tax(30000, "single")   # 10,000 of dividends taxed at 0%


def test_tips_deduction():
    r = individual.compute(load("tips_rental.json"))
    assert r.get("Sch 1-A", "15") == 18000
    assert r.info["taxable_income"] == 51500 - 16100 - 18000


def test_scorp_k1_and_m1():
    r = business.compute(load("biz_scorp.json"))
    assert r.info["ordinary_income"] == 117000
    assert sum(o["ordinary"] for o in r.info["owners"]) == 117000
    assert not any("M-1 does not tie" in f[1] for f in r.flags)
    assert not any("Balance sheet is off" in f[1] for f in r.flags)


def test_partnership_split_and_se():
    r = business.compute(load("biz_partnership.json"))
    a, b = r.info["owners"]
    assert a["ordinary"] + b["ordinary"] == r.info["ordinary_income"] == 144500
    assert a["se_earnings"] == 86700 + 30000     # share of ordinary + guaranteed payments
    assert b["se_earnings"] == 57800


def test_ccorp_tax():
    r = business.compute(load("biz_ccorp.json"))
    # 512,000 income - 391,000 deductions = 121,000; charity: 15,000 - 1,210 floor, capped at 12,100
    assert r.get("1120", "19") == 12100
    # 108,900 - DRD 5,000 - NOL 20,000 = 83,900 x 21%
    assert r.info["taxable_income"] == 83900
    assert r.info["total_tax"] == round(83900 * 0.21)


def test_ownership_must_total_100():
    org = copy.deepcopy(load("biz_partnership.json"))
    org["owners"][1]["pct"] = 30
    r = business.compute(org)
    assert any(f[0] == "error" for f in r.flags)
