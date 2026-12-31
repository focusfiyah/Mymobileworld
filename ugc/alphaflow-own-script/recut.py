"""Rebuild: python3 recut.py TAKES OUT [v2/spoken.json]. Exact word starts (autocut clipped "chlor-" in S04 and opened S01 on her shirt)."""
import json, os, sys, types, difflib
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "../../tools/shotcam"))
import autocut as c
takes, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); spec = sys.argv[3] if len(sys.argv) > 3 else "spoken.json"
a = types.SimpleNamespace(out=out, preset="veryfast"); rec = json.load(open(os.path.join(here, spec)))
st = json.load(open(os.path.join(here, "../../tools/shotcam/styles/grace.json")))["talk"]
# shot: (take, first sound of the line, last sound) measured on the waveform
S = {1:(1,.90,2.70),2:(1,.76,5.68),3:(1,.78,3.08),4:(1,.95,5.20),5:(1,1.00,3.64),6:(1,1.10,9.06),7:(1,1.02,4.84),8:(1,.72,3.56),9:(3,.70,6.44)}
if rec.get("cuts"): S = {int(k): v for k, v in rec["cuts"].items()}
COVER = 0   # Grace 2026-12-31: "there is a glitch in the beginning". Sitting down into frame is her opening move: play it as filmed
name = lambda n, t: os.path.join(takes, f"{rec['id']} S{n:02d} take{t}.mp4")
audio, parts, plan = [], [], []
for s in rec["shots"]:
    t, x0, x1 = S[s["n"]]; f = name(s["n"], t); snd = c.sound(f)
    ps = []   # a gap up to 0.15 s is her own rhythm: play through it; a longer one is cut to a breath
    for q in c.pieces(snd, x0, x1, st):
        if ps and q[0] - ps[-1][1] <= .15: ps[-1][1] = q[1]
        else: ps.append(list(q))
    ps[0][0] = max(ps[0][0], x0 - .06)
    for k, (b, e) in enumerate(ps):
        n = max(3, round((e - b) * 30)); audio.append(c.voice_piece(snd, b, n))
        if COVER and s["n"] == 1 and k == 0:
            parts.append(({"file": name(2, 1), "start": .20, "hdr": None}, COVER / 30, 1.0)); parts.append(({"file": f, "start": round(b + COVER / 30, 3), "hdr": None}, (n - COVER) / 30, 1.0))
        else: parts.append(({"file": f, "start": round(b, 3), "hdr": None}, n / 30, 1.0))
        plan.append({"n": s["n"], "take": t, "from": round(b, 2), "to": round(e, 2)})
cut, total = c.build(a, parts, audio, st)
said = [n for w in c.transcribe([cut], os.path.join(out, "check.json"))[cut] for n in c.norm(w["w"])]; want = [n for s in rec["shots"] for n in c.norm(s["line"])]
m = difflib.SequenceMatcher(None, want, said, autojunk=False); pause = c.longest_pause(c.sound(cut))
print(f"script match {m.ratio():.0%}, longest pause {pause:.2f} s", [(want[i:j], said[k:l]) for o, i, j, k, l in m.get_opcodes() if o != "equal"])
c.finish(a, {"length": round(total, 2), "missing": [], "pieces": plan}, cut, total, len(parts), False, c.strays(audio) + ([f"pause {pause:.2f}"] if pause > .22 else []))
