"""Word times for many files with one model load (free, local). Run with the transcribe skill's Python: words.py OUT.json FILE..."""
import json, sys
from faster_whisper import WhisperModel
import subprocess, numpy as np
m = WhisperModel("small.en", compute_type="int8", cpu_threads=4); out = {}
for f in sys.argv[2:]:
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    seg, _ = m.transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    out[f] = [{"w": w.word.strip(), "a": w.start, "b": w.end} for s in seg for w in s.words]
json.dump(out, open(sys.argv[1], "w"))
