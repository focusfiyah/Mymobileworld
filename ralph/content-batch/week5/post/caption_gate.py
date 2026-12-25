"""G4: 6 captions; line 1 = the choice (has 'or', ends in emoji); line 2 = who + follow then comment A or B; TikTok says CHECK, Instagram FLAG; hashtags alone on line 3."""
import json, re, pathlib, sys
C = json.load(open(pathlib.Path(__file__).parent / "captions.json")); bad = []
for k, v in C.items():
    for plat, word, other in (("tt", "CHECK", "FLAG"), ("meta", "FLAG", "CHECK")):
        L = v[plat].split("\n")
        if len(L) != 3: bad.append(f"{k}.{plat} lines={len(L)}"); continue
        if " or " not in L[0].lower() or "?" not in L[0]: bad.append(f"{k}.{plat} line 1 not the choice")
        if not re.search(r"^For .+: follow me, then comment A or B", L[1]): bad.append(f"{k}.{plat} line 2 needs who + follow then comment")
        if f"Comment {word} " not in L[1] or other in v[plat]: bad.append(f"{k}.{plat} keyword should be {word}")
        if not all(w.startswith("#") for w in L[2].split()): bad.append(f"{k}.{plat} hashtags not alone on line 3")
        if re.search(r"link in bio|order it now", v[plat], re.I): bad.append(f"{k}.{plat} banned phrase")
if len(C) != 3: bad.append(f"videos={len(C)}")
print("BAD", bad) if bad else print("CAPTIONS_OK"); sys.exit(1 if bad else 0)
