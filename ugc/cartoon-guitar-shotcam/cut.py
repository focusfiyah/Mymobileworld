"""Hand edit of Grace's Shot Cam freestyle take: python3 cut.py TAKE OUTDIR"""
import os, sys, types, json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../tools/shotcam"))
import autocut as A

SEGS = [  # source seconds, what it shows
    (14.60, 16.60, "hand lifts the guitar, lights changing"),
    (22.25, 23.86, "finger on the animal buttons"),
    (24.05, 24.75, "finger on the animal buttons"),
    (84.25, 84.95, "she looks at the camera: 'Yes'"),
    (86.20, 87.82, "'you like your new toy?'"),
    (104.90, 106.25, "'you're gonna stand up and dance?'"),
    (106.72, 107.45, "dancing"),
    (107.63, 108.76, "dancing: 'go baby'"),
    (108.96, 110.25, "dancing"),
    (121.74, 122.08, "'so'"),
    (122.18, 123.32, "'cool, you have'"),
    (123.92, 124.15, "'your'"),
    (124.34, 127.32, "'letters, you have your numbers'"),
    (128.75, 129.37, "'and'"),
    (129.57, 132.90, "'you have animals, so cool'"),
]
take, out = sys.argv[1:]
os.makedirs(out, exist_ok=True)
snd = A.sound(take)
parts, audio = [], []
for b, e, _ in SEGS:
    n = round((e - b) * 30)
    parts.append(({"file": take, "start": b}, n / 30, 1.0))
    audio.append(A.voice_piece(snd, b, n))
cut, total = A.build(types.SimpleNamespace(out=out, preset="medium"), parts, audio, {"lufs": -14})
x = A.sound(cut)
errs, _ = A.check(cut, total, silent=False)
print(f"{total:.2f}s longest pause {A.longest_pause(x):.2f} s")
print("strays", A.strays(audio)); print("checks", errs)
A.sheet(cut, 12, total, os.path.join(out, "sheet.jpg"))
heard = A.transcribe([cut], os.path.join(out, "check.json"))[cut]
print(" ".join(w["w"] for w in heard))
print("CUT_OK" if not errs else "FAIL")
