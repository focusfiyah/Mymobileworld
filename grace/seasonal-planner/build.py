#!/usr/bin/env python3
"""Build Grace's TikTok Shop seasonal countdown (2026-11-29, Grace msg 896-899).
Dates come from fixed rules (computed here) and are cross-checked against Nager.Date
(tools/public_apis/lookup.py holidays) by check_dates.py. Output: countdown.xlsx
(uploaded to Drive as a Google Sheet; the lead days in row 3 drive every step date)."""
import datetime as dt, json
from dateutil.relativedelta import relativedelta as rd, SU, MO, TH
from dateutil.easter import easter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

def nth(y, m, wd):  # wd like SU(+2)
    return dt.date(y, m, 1) + rd(weekday=wd)

def moments(y):
    tg = nth(y, 11, TH(+4))
    e = easter(y)
    return [
        ("New Year, new me (fitness, planners, organizing)", dt.date(y,1,1), "Fixed date"),
        ("Valentine's Day (gifts, jewelry, self-care)", dt.date(y,2,14), "Fixed date"),
        ("Tax refund season (bigger buys)", dt.date(y,2,15), "Refunds land mid Feb to March (approx.)"),
        ("St. Patrick's Day", dt.date(y,3,17), "Fixed date"),
        ("Spring cleaning (home, cleaning, storage)", dt.date(y,3,20), "First day of spring (approx.)"),
        ("Easter (baskets, kids, spring outfits)", e, "Computed (Easter rule)"),
        ("Teacher Appreciation Week", nth(y,5,MO(+1)), "First full week of May (Mon)"),
        ("Mother's Day", nth(y,5,SU(+2)), "2nd Sunday of May"),
        ("Memorial Day (summer kickoff, outdoor)", dt.date(y,5,31)+rd(weekday=MO(-1)), "Last Monday of May"),
        ("Graduation season", dt.date(y,5,15), "Mid May to June (approx.)"),
        ("Father's Day", nth(y,6,SU(+3)), "3rd Sunday of June"),
        ("Summer, travel, beach", dt.date(y,6,21), "First day of summer (approx.)"),
        ("4th of July", dt.date(y,7,4), "Fixed date"),
        ("July sale (TikTok Deals for You Days, Prime Day)", dt.date(y,7,7), "In 2025 TikTok's sale ran Jul 7-19 (news reports). Check the new dates in Seller Center"),
        ("Back to school", dt.date(y,8,1), "Late July to August (approx.)"),
        ("Labor Day", nth(y,9,MO(+1)), "1st Monday of September"),
        ("Fall, cozy season", dt.date(y,9,22), "First day of fall (approx.)"),
        ("Halloween", dt.date(y,10,31), "Fixed date"),
        ("TikTok Shop Black Friday sale starts", dt.date(y,11,11), "About Nov 11-12: in 2025 TikTok's US sale ran Nov 12 to Dec 1 (TikTok newsroom). Check the new dates in Seller Center"),
        ("Thanksgiving (hosting, kitchen)", tg, "4th Thursday of November"),
        ("Black Friday", tg+dt.timedelta(1), "Day after Thanksgiving"),
        ("Cyber Monday", tg+dt.timedelta(4), "Monday after Thanksgiving"),
        ("Christmas (gifts, stocking stuffers)", dt.date(y,12,25), "Fixed date"),
    ]

rows = sorted([m for m in moments(2026) if m[1] >= dt.date(2026,11,29)] + moments(2027) + \
       [m for m in moments(2028) if m[1] <= dt.date(2028,3,1)], key=lambda m: m[1])

wb = Workbook(); ws = wb.active; ws.title = "Countdown"
ws["A1"] = "TikTok Shop countdown: what to do and when"; ws["A1"].font = Font(bold=True, size=14)
ws["A2"] = "Change the days in row 3 and every date updates. Red = do it now. Type your product ideas in column I."
ws["A3"] = "Days before the holiday:"; ws["A3"].font = Font(bold=True)
lead = {"C": 90, "D": 75, "E": 60, "F": 14}
for c, v in lead.items():
    ws[f"{c}3"] = v; ws[f"{c}3"].fill = PatternFill("solid", fgColor="FFF2CC"); ws[f"{c}3"].font = Font(bold=True)
hdr = ["Shopping moment", "Holiday date", "1. Pick products + ask for samples",
       "2. Film", "3. Start posting", "4. Post every day", "Days left to step 1",
       "What to do now", "My product ideas", "Samples asked? (Y/N)", "Videos filmed", "Notes"]
for i, h in enumerate(hdr, 1):
    c = ws.cell(row=5, column=i, value=h); c.font = Font(bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="111111"); c.alignment = Alignment(wrap_text=True, vertical="center")
r0 = 6
for i, (name, d, how) in enumerate(rows):
    r = r0 + i
    ws[f"A{r}"] = name; ws[f"B{r}"] = d
    for c in "CDEF":
        ws[f"{c}{r}"] = f"=$B{r}-{c}$3"
    ws[f"G{r}"] = f"=C{r}-TODAY()"
    ws[f"H{r}"] = (f'=IF(TODAY()>B{r},"Done for this year",IF(TODAY()>=F{r},"Post every day",'
                   f'IF(TODAY()>=E{r},"Posting now",IF(TODAY()>=D{r},"Film now",'
                   f'IF(TODAY()>=C{r},"Pick products + ask for samples",'
                   f'IF(C{r}-TODAY()<=14,"Coming up in 2 weeks","Not yet"))))))')
    ws[f"L{r}"] = how
    for c in "BCDEF":
        ws[f"{c}{r}"].number_format = "ddd mmm d, yyyy"
last = r0 + len(rows) - 1
red = PatternFill("solid", fgColor="F4CCCC"); amber = PatternFill("solid", fgColor="FCE5CD"); grey = PatternFill("solid", fgColor="EEEEEE")
rng = f"A{r0}:L{last}"
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$H{r0}="Done for this year"'], fill=grey))
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'$H{r0}="Coming up in 2 weeks"'], fill=amber))
ws.conditional_formatting.add(rng, FormulaRule(formula=[f'AND($H{r0}<>"Not yet",$H{r0}<>"Done for this year",$H{r0}<>"Coming up in 2 weeks")'], fill=red))
dv = DataValidation(type="list", formula1='"Y,N"', allow_blank=True); ws.add_data_validation(dv); dv.add(f"J{r0}:J{last}")
for col, w in zip("ABCDEFGHIJKL", [44,18,22,18,18,18,12,28,34,12,12,44]):
    ws.column_dimensions[col].width = w
ws.freeze_panes = "B6"

h = wb.create_sheet("How to use")
for i, line in enumerate([
    "How this works",
    "1. Every row is a shopping moment. Column B is the real date.",
    "2. Columns C to F count back from that date using the days in row 3 of Countdown (90, 75, 60, 14).",
    "   Want to start earlier? Change 90 to 120 and every date moves.",
    "3. Column H tells you what to do today. Red rows need you now.",
    "4. Use columns I to L for your products, samples and videos.",
    "5. Dates marked (approx.) or (check) are seasons, not one fixed day. TikTok posts its own campaign dates in Seller Center and the creator newsletter.",
    "Dates were checked against a public holiday database on 2026-11-29.",
], 1):
    h.cell(row=i, column=1, value=line).font = Font(bold=(i == 1))
h.column_dimensions["A"].width = 120
wb.save("countdown.xlsx")
json.dump([[n, d.isoformat(), how] for n, d, how in rows], open("dates.json", "w"), indent=1)
print(f"BUILD_OK rows={len(rows)} first={rows[0][1]} last={rows[-1][1]}")
