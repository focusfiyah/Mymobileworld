"""Checks the VIVA CARE cut: python3 verify.py CUT.mp4 [words.txt from the medium transcriber]. Prints VIVA_CUT_OK."""
import os, re, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools/shotcam")); import autocut as A
cut, words = sys.argv[1], open(sys.argv[2]).read().split("cut.mp4 ")[-1]
errs, d = A.check(cut, 28.1, False)
p = A.longest_pause(A.sound(cut)); errs += [f"pause {p}"] if p > 0.3 else []
said = " ".join(A.norm(" ".join(re.findall(r"\d:(.*?)\(\d", words))))
for w, n in (("secondary handle", 1), ("built in alarm", 1), ("led flashlight", 1), ("they can see", 1), ("but it also", 1), ("the orange", 1), ("that orange", 0)):
    if said.count(w) != n: errs.append(f"'{w}' said {said.count(w)} times, want {n}")
from stray import strays
errs += strays(cut, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'plan.json'))
log = subprocess.run(["ffmpeg", "-i", cut, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]); errs += [f"{lufs} LUFS"] if not -16 < lufs < -12 else []
print("FAIL " + "; ".join(errs) if errs else f"VIVA_CUT_OK {d:.2f}s pause {p:.2f}s {lufs} LUFS"); sys.exit(bool(errs))
