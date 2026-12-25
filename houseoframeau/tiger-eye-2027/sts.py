"""ElevenLabs speech-to-speech: Flow clip audio -> Ralph's 'Ralph Azariah' clone (Ralph tapped 'Yes, run it' 2026-12-05).
python3 sts.py A1 A2 ...  -> sts/<shot>.mp3 (from raw/<shot>.mp4)"""
import subprocess, sys, requests, pathlib
V = "5YVjMzHn641xyj0jM38O"; out = pathlib.Path("sts"); out.mkdir(exist_ok=True)
for s in sys.argv[1:]:
    src = next(p for p in (pathlib.Path("raw") / f"{s}{v}.mp4" for v in ("_v4", "_v3", "_v2", "")) if p.exists()); wav = out / f"{s}_in.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vn", "-ac", "1", "-ar", "44100", str(wav)], check=True)
    r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{V}?output_format=mp3_44100_128",
                      files={"audio": (wav.name, wav.read_bytes(), "audio/wav")},
                      data={"model_id": "eleven_multilingual_sts_v2", "remove_background_noise": "false"}, timeout=300)
    if not r.ok: print(s, "FAIL", r.status_code, r.text[:200]); continue
    (out / f"{s}.mp3").write_bytes(r.content); wav.unlink(); print(s, "OK", len(r.content))
