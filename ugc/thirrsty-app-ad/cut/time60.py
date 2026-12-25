# Trim the vo60 lines (edges + inner pauses over 0.3 s -> 0.18 s), time every word, write cut/vo60/*.wav, cut/vo60.json
# run with ~/.presenter-tools/fw/bin/python -I cut/time60.py
import numpy as np, json, os, subprocess, difflib, re
from faster_whisper import WhisperModel
SR = 48000; os.makedirs('cut/vo60', exist_ok=True)
lines = [l.strip() for l in open('vo60/vo/lines.txt') if l.strip()]
GAP = {1: .22, 2: .35, 3: .25, 4: .18, 5: .18, 6: .18, 7: .18, 8: .2, 9: .12, 10: .2, 11: .3, 12: .25}
m = WhisperModel('base.en', device='cpu', compute_type='int8'); t = .05; out = []
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace('thirrsty', 'thirsty').replace('l.a.', 'la')).split()
for i, l in enumerate(lines):
    r = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f'vo60/vo/L{i}.wav', '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout
    a = np.frombuffer(r, np.float32); h = SR // 100; n = len(a) // h
    e = 20 * np.log10(np.sqrt((a[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9); on = np.where(e > e.max() - 38)[0]
    # voiced runs, joined when the gap is 0.3 s or less
    runs = [[on[0], on[0]]]
    for q in on[1:]:
        if q - runs[-1][1] > 30: runs.append([q, q])
        else: runs[-1][1] = q
    seg = []
    for k, (s, x) in enumerate(runs):
        lo = max(0, (s - (3 if k == 0 else 8)) * h); hi = min(len(a), (x + (10 if k == len(runs) - 1 else 9)) * h); c = a[lo:hi].copy()
        f = min(240, len(c) // 4); c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f); seg.append(c)
    c = np.concatenate(seg); c = c * (.1 / (np.sqrt((c ** 2).mean()) + 1e-9)); c = np.clip(c, -.98, .98)
    w = f'cut/vo60/{i}.wav'; subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', w], input=c.astype(np.float32).tobytes())
    ws = [x for s in m.transcribe(w, language='en', word_timestamps=True)[0] for x in s.words]
    t += GAP.get(i, 0); d = len(c) / SR; heard = ' '.join(x.word.strip() for x in ws)
    out.append(dict(i=i, start=round(t, 3), dur=round(d, 3), words=[[x.word.strip(), round(float(t + x.start), 2)] for x in ws]))
    print(i, f'{t:.2f}+{d:.2f}', 'OK' if norm(heard) == norm(l) else 'DIFF ' + heard, [(x[0], x[1]) for x in out[-1]['words']], flush=True)
    t += d
json.dump(out, open('cut/vo60.json', 'w')); print('ends', round(t, 2))
