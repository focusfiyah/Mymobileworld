"""How many Netlify publishes are used this period on the connected account (free to run).

  python3 tools/websites/credits.py            NETLIFY_CREDITS used/total, publishes left, when it resets, per site
  python3 tools/websites/credits.py --before   run before a publish; stops (exit 1) when fewer than 4 publishes are left

Counts production publishes at 15 credits each. Visitors and functions use a little more, so treat it as the least used.
"""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
COST, KEEP = 15, 4


def g(u):
    d = json.loads(subprocess.run(["curl", "-sS", "-m", "30", "https://api.netlify.com/api/v1/" + u], capture_output=True, text=True, check=True).stdout)
    if not isinstance(d, list): sys.exit(f"NETLIFY_ERROR {d}")
    return d


a = g("accounts")[0]
start = a["current_usage_period_start"][:10]
with ThreadPoolExecutor(8) as ex:
    n = dict(ex.map(lambda s: (s["name"], sum(d["created_at"] >= start and d["context"] == "production" and d["state"] == "ready" and bool(d.get("published_at"))
                                              for d in g(f"sites/{s['id']}/deploys?per_page=100"))), g("sites?per_page=100")))
used, total = sum(n.values()) * COST, a["plan_credits"]
left = (total - used) // COST
print(f"NETLIFY_CREDITS {used}/{total} used on {a['slug']}, {left} publishes left, resets {a['next_usage_period_start'][:10]}")
for s, c in sorted(n.items(), key=lambda x: -x[1]):
    if c: print(f"  {s}: {c}")
if "--before" in sys.argv and left < KEEP: sys.exit("STOP: ask Ralph before publishing")
