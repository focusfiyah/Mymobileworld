"""ElevenLabs speech-to-speech for twin clips: Flow/TAAFT voice -> Ralph's "Ralph Azariah" clone (keeps Veo's timing and lips).
  python3 sts.py TWIN_DIR SHOT [SHOT ...]   reads TWIN_DIR/raw/<shot>.mp4, writes TWIN_DIR/sts/<shot>.mp3
Key injected by the environment proxy (api.elevenlabs.io); never pass one. Paid: ~1 credit per char-equivalent second; quote first."""
import json, pathlib, subprocess, sys, urllib.request, uuid
VOICE = "5YVjMzHn641xyj0jM38O"; MODEL = "eleven_multilingual_sts_v2"
D = pathlib.Path(sys.argv[1]); (D / "sts").mkdir(exist_ok=True)
for k in sys.argv[2:]:
    out = D / "sts" / f"{k}.mp3"
    if out.exists(): print("SKIP", k); continue
    wav = D / "sts" / f"{k}_in.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(D / "raw" / f"{k}.mp4"), "-vn", "-ac", "1", "-ar", "44100", str(wav)], check=True)
    b = uuid.uuid4().hex; body = b""
    for n, v in (("model_id", MODEL), ("voice_settings", json.dumps({"stability": 0.5, "similarity_boost": 0.85}))):
        body += f"--{b}\r\nContent-Disposition: form-data; name=\"{n}\"\r\n\r\n{v}\r\n".encode()
    body += f"--{b}\r\nContent-Disposition: form-data; name=\"audio\"; filename=\"a.wav\"\r\nContent-Type: audio/wav\r\n\r\n".encode() + wav.read_bytes() + f"\r\n--{b}--\r\n".encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/speech-to-speech/{VOICE}?output_format=mp3_44100_128", data=body,
                               headers={"Content-Type": f"multipart/form-data; boundary={b}", "xi-api-key": "proxy-injects"})
    out.write_bytes(urllib.request.urlopen(r, timeout=300).read()); wav.unlink(); print("STS_OK", k, out.stat().st_size)
