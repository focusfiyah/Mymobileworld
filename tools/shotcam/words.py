"""Word times for many files with one model load (free, local). Run with the transcribe skill's Python: words.py OUT.json [--vad] FILE...
--vad skips stretches with no voice, so room noise is not turned into made-up words."""
import json, sys
vad = "--vad" in sys.argv; files = [f for f in sys.argv[2:] if f != "--vad"]
from faster_whisper import WhisperModel
import subprocess, numpy as np
m = WhisperModel("small.en", compute_type="int8", cpu_threads=4); out = {}
for f in files:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    seg, _ = m.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, word_timestamps=True, beam_size=5, condition_on_previous_text=False, vad_filter=vad)
    out[f] = [{"w": w.word.strip(), "a": w.start, "b": w.end} for s in seg if not vad or (s.no_speech_prob < 0.6 and s.avg_logprob > -1 and s.compression_ratio < 2.4) for w in s.words]
json.dump(out, open(sys.argv[1], "w"))
