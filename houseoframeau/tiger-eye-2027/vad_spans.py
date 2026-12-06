"""Speech spans from Silero VAD (faster-whisper) on the STS voice. Writes work/vad.json {shot: [[start, end], ...]}.
Run with ~/.presenter-tools/cbx/bin/python -I vad_spans.py A1 A2 ... (2026-12-05: silencedetect kept breaths and room noise as speech)."""
import json, sys, os, soundfile as sf
from faster_whisper.vad import get_speech_timestamps, VadOptions
out = json.load(open("work/vad.json")) if os.path.exists("work/vad.json") else {}
for s in sys.argv[1:]:
    a, _ = sf.read(f"qc/t/sts_{s}.wav", dtype="float32")
    ts = get_speech_timestamps(a, VadOptions(threshold=0.5, min_silence_duration_ms=120, speech_pad_ms=40))
    out[s] = [[t["start"] / 16000, t["end"] / 16000] for t in ts]
    print(s, " ".join(f"{x:.2f}-{y:.2f}" for x, y in out[s]))
json.dump(out, open("work/vad.json", "w"), indent=1)
