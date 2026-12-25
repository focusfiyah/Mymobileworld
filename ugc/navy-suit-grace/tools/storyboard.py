"""Storyboard stills + silent preview of the planned shot order (plan stage, $0)."""
import subprocess, pathlib
D = pathlib.Path(__file__).resolve().parent.parent
G = "eq=brightness=0.03:contrast=1.04,colortemperature=temperature=7000"   # Grace grade: brighter, a touch cooler than the twin
SHOTS = [("S2", 0, 3.0), ("S5", 0, 3.0), ("S1", 0, 3.4), ("S3", 0, 2.4), ("S4", 0, 3.0), ("S1", 3.4, 6.8), ("S2", 3.2, 6.5), ("S5", 3.2, 6.5)]
def ff(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-nostdin', *a], check=True)
lst = []
for i, (k, s, e) in enumerate(SHOTS, 1):
    ff('-ss', str((s + e) / 2), '-i', str(D / f'crops/{k}.mp4'), '-frames:v', '1', '-vf', f'{G},scale=360:640', '-q:v', '3', str(D / f'page/sb{i}.jpg'))
    a = D / f'work/an{i}.mp4'
    ff('-ss', str(s), '-t', str(min(2.2, e - s)), '-i', str(D / f'crops/{k}.mp4'), '-vf', f'{G},scale=540:960', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '26', '-an', str(a))
    lst.append(f"file '{a}'")
(D / 'work/an.txt').write_text('\n'.join(lst) + '\n')
ff('-f', 'concat', '-safe', '0', '-i', str(D / 'work/an.txt'), '-c', 'copy', str(D / 'page/storyboard_preview.mp4'))
print('STORYBOARD_OK')
