"""Navy suit Grace cut: faceless crops (tools/crops.sh) timed to Grace's paced VO (vo.py -> shots.json t windows).
Grace grade (brighter, a touch cooler than the twin), Mixkit 872 ducked under the voice, plus a no-music version
(Creator Pathway VO music test), ai_finish.sh last. No text of any kind (hard rule 6). Run from the job folder."""
import json, subprocess, pathlib
D = pathlib.Path(__file__).resolve().parent.parent; C = D / 'cut'
G = "eq=brightness=0.03:contrast=1.04,colortemperature=temperature=7000"
FROM = {"5": 2.6, "7": 2.84}   # later halves start earlier so the longer lines fit (S1 shot 3 uses 0-1.8 s, S5 shot 2 uses 0-2.9 s)
import os
V = os.environ.get('CUT_VERSION', 'V1')   # V2 2026-12-17: S4 dropped (Grace: suit a different colour in the street shot)
SPLIT = {"5": ("and", "S3", 1.4), "7": ("It's", "S4", 1.55)} if V == 'V1' else {"5": ("and", "S3", 1.4), "7": ("It's", "S1", 5.1)}   # compare 2026-12-17: 3.4 cuts/10s vs the winner's 36; second angle at a word break
W = json.load(open(pathlib.Path(__file__).resolve().parent.parent / ('vo/words_trimmed.json' if V == 'V1' else 'vo/words_trimmed_v2.json')))
TAIL = 0.3                      # picture holds after the last word
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-nostdin', *a], check=True)
def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)], capture_output=True, text=True).stdout)
S = json.load(open(D / ('shots.json' if V == 'V1' else 'shots_v2.json')))['shots']; vo = D / ('vo/voiceover_paced.mp3' if V == 'V1' else 'vo/voiceover_v2.mp3'); VD = dur(vo)
parts = []
for i, s in enumerate(S):
    a, b = s['t']; L = (b - a) + (TAIL if i == len(S) - 1 else 0)
    f = FROM.get(s['id'], s['from']); src = D / f"crops/{s['clip']}.mp4"
    segs = [(src, f, L)]
    if s['id'] in SPLIT:
        word, c2, f2 = SPLIT[s['id']]
        ws = [w['start'] for w in W if a <= w['start'] < b and w['text'].strip(',.') == word]
        cut_at = ws[0] - a - 0.04; segs = [(src, f, cut_at), (D / f"crops/{c2}.mp4", f2, L - cut_at)]
    for j, (sv, sf, sl) in enumerate(segs):
        assert sf + sl <= dur(sv) + 0.01, f"shot {s['id']}: needs {sf}+{sl:.2f} s, {sv.name} has {dur(sv):.2f}"
        o = C / f"p{i}_{j}.mp4"; parts.append(o)
        ff('-ss', f'{sf:.3f}', '-i', str(sv), '-t', f'{sl:.3f}', '-vf', f'{G},fps=25,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-an', str(o))
        print(s['id'], sv.stem, f'{sf:.2f}-{sf+sl:.2f}', f'{sl:.2f}s', s['vo'] if j == 0 else '  (second angle)')
(C / 'list.txt').write_text(''.join(f"file '{p}'\n" for p in parts))
ff('-f', 'concat', '-safe', '0', '-i', str(C / 'list.txt'), '-c', 'copy', str(C / 'video.mp4'))
T = dur(C / 'video.mp4')
mix = (f"[1:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur={T:.3f},asplit=2[v1][sc];"
       f"[2:a]aresample=44100,aformat=channel_layouts=stereo,atrim=0:{T:.3f},volume=0.22,afade=t=out:st={T-0.8:.3f}:d=0.8[m];"
       f"[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];"
       f"[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
ff('-i', str(C / 'video.mp4'), '-i', str(vo), '-i', str(D / 'music/groove_872.mp3'), '-filter_complex', mix, '-map', '0:v', '-map', '[a]',
   '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(C / 'raw_music.mp4'))
ff('-i', str(C / 'video.mp4'), '-i', str(vo), '-filter_complex', f"[1:a]aresample=44100,apad=whole_dur={T:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]",
   '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', str(C / 'raw_nomusic.mp4'))
fin = D.parents[1] / '.claude/skills/ugc-product-ad/scripts/ai_finish.sh'
for k in ('music', 'nomusic'):
    subprocess.run(['bash', str(fin), str(C / f'raw_{k}.mp4'), str(C / f'{V}_{k}.mp4')], check=True, capture_output=True)
subprocess.run(['cp', str(C / f'{V}_music.mp4'), str(C / 'CURRENT.mp4')], check=True)
print('CUT_OK', V, round(T, 2), 'vo', round(VD, 2))
