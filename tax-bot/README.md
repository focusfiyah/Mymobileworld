# Tax bot: tax preparation assistant

Status: v1 built 2026-12-10. Federal individual returns (Form 1040 + schedules), New York (IT-201, with NYC tax),
business returns (1120-S, 1065, 1120 with K-1s). Tested on 11 made-up clients; client software not chosen yet, so
the entry sheet goes by IRS form and line. $0 to run. Plan: `PLAN.md`; gates: `GATES.md`.

Ralph prepares the returns; the firm he works with files them. The bot does the preparation: it organizes the
client's numbers, works out every line, checks itself against a second engine, and gives Ralph a review page and
an entry sheet to key into the firm's software.

## How a return goes

1. **Intake.** Ralph sends the client's forms (photo or PDF, SSN covered). Claude reads them (PDFs through
   MarkItDown) and writes `clients/<id>/organizer.json` (format below). `clients/` never goes in git.
2. **Prepare.** `bash tools/pe_python.sh -m taxbot prepare clients/<id>/organizer.json --out out/<id>`
   writes `entry_sheet.csv`, `review.json` and `review.html`.
3. **Review.** Publish `review.html` as a private Artifact page for Ralph: result, flags, second opinion,
   ways to save, missing documents and questions, the entry sheet (with a Copy button), and New York.
4. **Enter and file.** Ralph keys the entry sheet into the firm's software; the firm files.

## What's inside

| File | What it does |
|---|---|
| `taxbot/rules_2026.py` | Every 2026 number with its source (Rev. Proc. 2025-32, draft 2026 Form 1040, Schedule 1-A, Pub 915, the tax code) |
| `taxbot/individual.py` | Form 1040: Tax Table, Pub 915 Social Security worksheet, QDCG worksheet, Schedules 1, 1-A (tips, overtime, car loan, senior), A (SALT cap), C, D, E, SE, 2, 8812, EITC, QBI, NIIT, Additional Medicare, early-distribution tax, payments, refund/owe |
| `taxbot/business.py` | 1120-S, 1065, 1120: page 1, Schedule K, K-1 per owner, M-1 add-backs, Schedule L balance check, corporate charity limit, DRD, NOL |
| `taxbot/pe_check.py` | Second opinion from PolicyEngine-US (AGPL, open source) |
| `taxbot/ny.py` | NY IT-201 lines from PolicyEngine (pension exclusion, SS subtraction, NYC tax, Empire State child credit, NY EIC) |
| `taxbot/savings.py` | Ways to save, each priced by re-running the return (QCD, 0% gains room, Roth conversion room, bunching, IRA/HSA, SEP, S-corp election, withholding, estimates, NY 529) |
| `taxbot/checklist.py` | Missing documents and the questions to ask |
| `taxbot/prepare.py`, `template.html` | Entry sheet, review data, review page |
| `examples/` | 8 made-up individuals + 3 made-up businesses |
| `tests/` | Hand-worked checks (`bash tools/run_tests.sh`) |
| `tools/crosscheck.sh` | Our engine vs PolicyEngine on every made-up client |

## Not built yet (flags tell the preparer when a return needs one)
AMT (PolicyEngine flags it), Form 1116 foreign tax credit over $300/$600, education and dependent-care credits
(enter the credit as `other_nonrefundable_credits`), premium tax credit (1095-A), depreciation schedules, the
Simplified Method for pensions, states other than NY, NY business returns (CT-3, CT-3-S, IT-204), payroll forms.

## Organizer format (individual)
See `examples/retiree_single.json`. Keys: `client_id` (a code, never a name), `filing_status` (single, mfj, mfs,
hoh, qss), `taxpayer`/`spouse` (`born` YYYY-MM-DD, `blind`, `ssn_valid`), `dependents`, `w2`, `ssa1099`, `r1099`
(`ira`, `govt_pension`, `code`, `qcd`), `int1099`, `div1099`, `capital`, `schedule_c`, `rental`, `k1`,
`other_income`, `adjustments`, `itemized`, `schedule_1a`, `payments`, `prior_year`, `state`, `nyc_resident`.
Every document entry carries `source` (which form it came from), so each line on the entry sheet shows its origin.
Business: see `examples/biz_*.json` (`entity_type` 1120S, 1065 or 1120).

## Privacy (federal law: IRC 7216)
- Never store full SSNs, names, addresses or account numbers here. Use a client code. The math needs none of them.
- `clients/` and `out/` are git-ignored; `tools/privacy_check.py` fails if an SSN- or EIN-shaped number is tracked.
- Client folders live in a private Drive folder, never "anyone with the link". Delete working copies when done.
- Review pages for real clients stay private (owner only).

## Each year
In the fall, update `rules_2026.py` (copy to `rules_2027.py`) from the new Rev. Proc.; in January check the
form line numbers against the final forms (the review page notes which form year each line comes from).
