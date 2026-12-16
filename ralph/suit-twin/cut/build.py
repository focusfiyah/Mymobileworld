"""Suit twin cut: talk shots S1,S2,S6 (speech-to-speech voice, pauses trimmed) + VO shots S3,S4,S5 (TTS). Whole cut 1.1x."""
import json, subprocess, wave, numpy as np, pathlib
from faster_whisper import WhisperModel
D = pathlib.Path(__file__).resolve().parent.parent; C = D / 'cut'; m = WhisperModel('small', compute_type='int8')
VF = "scale=1080:1920:flags=lanczos,fps=25,format=yuv420p"
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
def words(audio):
    run('-i', str(audio), '-ac', '1', '-ar', '16000', str(C / 'w.wav'))
    w = wave.open(str(C / 'w.wav')); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    a = np.concatenate([np.zeros(8000, np.float32), a])              # pad stops the opening hallucination
    segs, _ = m.transcribe(a, language='en', word_timestamps=True)
    out = [{'w': x.word, 's': max(0, x.start - 0.5), 'e': x.end - 0.5} for g in segs for x in g.words]
    for x in out:
        if x['e'] - x['s'] > 0.9: x['s'] = x['e'] - 0.3   # whisper stretches a word over a pause
    return out
parts = []
for k, vid in (('S1', 'clips/S1.mp4'), ('S2', 'clips/S2.mp4'), ('S6', 'clips/S6_fixed.mp4')):
    w = words(D / f'sts/{k}.mp3'); end = w[-1]['e'] + 0.2; start = max(0, w[0]['s'] - 0.05)
    import re
    r = subprocess.run(['ffmpeg', '-i', str(D / f'sts/{k}.mp3'), '-af', 'silencedetect=noise=-32dB:d=0.3', '-f', 'null', '-'], capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]; se = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    sil = [(a, b) for a, b in zip(ss, se) if start < a and b < end]          # pauses inside the spoken part
    print(k, 'pauses', [(round(a, 2), round(b, 2)) for a, b in sil])
    spans, t = [], start
    for a, b in sil: spans.append({'s': t, 'e': a}); t = b
    spans.append({'s': t, 'e': end - 0.2}); w = spans
    print(k, round(start, 2), round(end, 2))
    raw = C / f'{k}_talk.mkv'
    run('-ss', f'{start:.3f}', '-t', f'{end-start:.3f}', '-i', str(D / vid), '-ss', f'{start:.3f}', '-t', f'{end-start:.3f}', '-i', str(D / f'sts/{k}.mp3'),
        '-map', '0:v', '-map', '1:a', '-vf', VF, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-c:a', 'pcm_s16le', '-ar', '44100', '-ac', '2', str(raw))
    ww = [{'s': x['s'] - start, 'e': x['e'] - start} for x in w]; json.dump(ww, open(C / f'{k}_w.json', 'w'))
    subprocess.run(['python3', str(D.parent / 'twin-shorts/pace.py'), str(raw), str(C / f'{k}_w.json'), str(C / f'{k}.mkv'), '--speed', '1.0'], check=True)
    parts.append(k)
for k, vo, ss in (('S3', 'v2/S3.mp3', 2.0), ('S4', 'v3/S4.mp3', 3.0), ('S5', 'tts/S5.mp3', 0.5)):
    tv = C / f'{k}_vo.wav'   # cut the TTS lead and tail silence so no pause over 0.3 s is left between shots
    run('-i', str(D / vo), '-af', 'silenceremove=start_periods=1:start_threshold=-40dB,areverse,silenceremove=start_periods=1:start_threshold=-40dB,areverse', str(tv))
    vo = tv
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(vo)], capture_output=True, text=True).stdout)
    L = d + 0.15
    run('-ss', str(ss), '-t', f'{L:.3f}', '-i', str(D / f'clips/{k}.mp4'), '-i', str(vo), '-map', '0:v', '-map', '1:a',
        '-vf', VF, '-af', f'adelay=40|40,apad,atrim=0:{L:.3f},aformat=sample_rates=44100:channel_layouts=stereo',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-c:a', 'pcm_s16le', str(C / f'{k}.mkv'))
order = ['S1', 'S2', 'S3', 'S4', 'S5', 'S6']
(C / 'list.txt').write_text(''.join(f"file '{C / k}.mkv'\n" for k in order))
run('-f', 'concat', '-safe', '0', '-i', str(C / 'list.txt'), '-vf', 'setpts=PTS/1.1,fps=25', '-af', 'atempo=1.1,loudnorm=I=-14:TP=-1.5:LRA=11',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', str(C / 'cut_v1_raw.mp4'))
print('CUT_OK', subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(C / 'cut_v1_raw.mp4')], capture_output=True, text=True).stdout.strip())
