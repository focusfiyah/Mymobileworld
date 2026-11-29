#!/usr/bin/env python3
"""Cross-check computed dates against Nager.Date (free public holiday API). Prints DATES_OK."""
import json, urllib.request
rows = json.load(open("dates.json"))
want = {"Memorial Day": "Memorial Day", "Labor Day": "Labour Day", "Thanksgiving": "Thanksgiving Day",
        "Christmas": "Christmas Day", "Easter": "Good Friday"}
nager = {}
for y in (2026, 2027, 2028):
    for h in json.load(urllib.request.urlopen(f"https://date.nager.at/api/v3/PublicHolidays/{y}/US", timeout=20)):
        nager.setdefault(h["name"], []).append(h["date"])
import datetime as dt
bad = checked = 0
for name, d, _ in rows:
    for key, nname in want.items():
        if name.startswith(key):
            dd = dt.date.fromisoformat(d)
            if key == "Easter": dd -= dt.timedelta(2)  # Good Friday = Easter - 2
            ok = any(abs((dt.date.fromisoformat(x)-dd).days) <= (1 if key=="Christmas" else 0) for x in nager.get(nname, []))  # Christmas on a weekend is "observed" on Fri/Mon
            checked += 1; bad += not ok
            print(("ok  " if ok else "BAD ") + name, d)
print("DATES_OK" if checked >= 6 and not bad else f"DATES_FAIL checked={checked} bad={bad}")
