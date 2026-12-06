"""Ralph's voice (clone 'Ralph Azariah' 5YVjMzHn641xyj0jM38O), Ralph tapped "Yes, run the plan" 2026-12-06 (~1,000 ElevenLabs characters).
Twin clips: speech-to-speech (eleven_multilingual_sts_v2) on clips/<shot>.mkv audio -> voice/<shot>.mp3 (keeps Veo/TAAFT timing, lips stay synced).
Real phone shots (no face): text-to-speech of the script line -> voice/<shot>.mp3.  python3 voice.py [shots]"""
import subprocess, sys, requests, pathlib, json
V = "5YVjMzHn641xyj0jM38O"; out = pathlib.Path("voice"); out.mkdir(exist_ok=True)
LINES = {k["shot"]: k["line"].replace("2 a.m.", "two a.m.") for k in json.load(open("kit/kit.json"))}
REAL = {"A2", "A5", "B2", "B5"}
for s in (sys.argv[1:] or ["A1", "A3", "A4", "A6", "B1", "B3", "B4", "B6", "A2", "A5", "B2", "B5"]):
    if s in REAL:
        r = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=mp3_44100_128",
                          json={"text": LINES[s], "model_id": "eleven_multilingual_v2",
                                "voice_settings": {"stability": 0.5, "similarity_boost": 0.85, "style": 0.2, "speed": 1.05}}, timeout=300)
    else:
        wav = out / f"{s}_in.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"clips/{s}.mkv", "-vn", "-ac", "1", "-ar", "44100", str(wav)], check=True)
        r = requests.post(f"https://api.elevenlabs.io/v1/speech-to-speech/{V}?output_format=mp3_44100_128",
                          files={"audio": (wav.name, wav.read_bytes(), "audio/wav")},
                          data={"model_id": "eleven_multilingual_sts_v2", "remove_background_noise": "false"}, timeout=300)
        wav.unlink()
    if not r.ok: print(s, "FAIL", r.status_code, r.text[:200]); continue
    (out / f"{s}.mp3").write_bytes(r.content); print(s, "OK", len(r.content))
