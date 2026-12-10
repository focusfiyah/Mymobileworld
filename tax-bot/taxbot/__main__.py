"""Command line: python3 -m taxbot prepare ORGANIZER.json --out DIR | review REVIEW.json... --out FILE"""
import argparse
import json
from pathlib import Path

from .prepare import render, run_prepare


def main():
    ap = argparse.ArgumentParser(prog="taxbot")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare", help="organizer JSON -> entry sheet, review data, review page")
    p.add_argument("organizer")
    p.add_argument("--out", required=True)
    r = sub.add_parser("review", help="combine review.json files into one review page")
    r.add_argument("reviews", nargs="+")
    r.add_argument("--out", required=True)
    r.add_argument("--title", default="Tax bot review")
    a = ap.parse_args()
    if a.cmd == "prepare":
        d = run_prepare(a.organizer, a.out)
        h = d["head"]
        print(d["id"], json.dumps(h), f"flags={len(d['flags'])} ideas={len(d['ideas'])}")
    else:
        datas = [json.loads(Path(x).read_text()) for x in a.reviews]
        datas.sort(key=lambda d: (d["kind"] != "individual", d["id"]))
        Path(a.out).write_text(render(datas, a.title))
        print("wrote", a.out, len(datas), "clients")


if __name__ == "__main__":
    main()
