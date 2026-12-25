"""Kie volcengine/video-to-video-lip-sync on twin shots whose voice is a TTS read (mouth redrawn to match the audio).
  python3 lipsync.py TWIN_DIR SHOT [SHOT ...]   reads TWIN_DIR/cut/<shot>.mkv (video + final audio), writes TWIN_DIR/cut/<shot>_ls.mkv
$0.04/s (lite). Paid: Ralph's OK with the cost first; each run is logged to grace/spend.json "other". Key injected by the proxy.
The lip-sync output's audio is re-encoded, so the original audio is muxed back on (skill note)."""
import json, pathlib, subprocess, sys, time, datetime, requests
D = pathlib.Path(sys.argv[1]); H = {"Authorization": "Bearer proxy-injects"}; API = "https://api.kie.ai/api/v1/jobs"
SPEND = pathlib.Path(__file__).resolve().parents[2] / "grace" / "spend.json"
def dur(f): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
def upload(p):
    with open(p, "rb") as f:
        r = requests.post("https://kieai.redpandaai.co/api/file-stream-upload", headers=H, files={"file": (p.name, f)},
                          data={"uploadPath": "twin-ls", "fileName": p.name}, timeout=300).json()
    return r["data"]["downloadUrl"]
for k in sys.argv[2:]:
    src = D / "cut" / f"{k}.mkv"; tmp = D / "cut" / "ls_tmp"; tmp.mkdir(exist_ok=True)
    v, a = tmp / f"{k}_v.mp4", tmp / f"{k}_a.mp3"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", str(v)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vn", "-c:a", "libmp3lame", "-b:a", "192k", str(a)], check=True)
    secs = dur(a); usd = round(secs * 0.04, 3)
    body = {"model": "volcengine/video-to-video-lip-sync", "input": {"mode": "lite", "video_url": upload(v), "audio_url": upload(a), "align_audio": True}}
    r = requests.post(f"{API}/createTask", headers=H, json=body, timeout=60).json(); tid = (r.get("data") or {}).get("taskId")
    if not tid: print("SUBMIT_FAIL", k, r); continue
    t0 = time.time(); res = None
    while time.time() - t0 < 600:
        d = requests.get(f"{API}/recordInfo", headers=H, params={"taskId": tid}, timeout=30).json().get("data") or {}
        if d.get("state") == "success":
            rj = json.loads(d["resultJson"]) if isinstance(d.get("resultJson"), str) else d["resultJson"]; res = rj["resultUrls"][0]; break
        if d.get("state") == "fail": print("FAIL", k, d.get("failCode"), d.get("failMsg")); break
        time.sleep(8)
    if not res: continue
    s = json.loads(SPEND.read_text()); s.setdefault("other", []).append({"date": datetime.date.today().isoformat(), "what": f"Kie lip sync week5 {k} ({secs:.1f}s, task {tid})", "usd": usd})
    SPEND.write_text(json.dumps(s, indent=1, ensure_ascii=False))
    raw = tmp / f"{k}_ls.mp4"; raw.write_bytes(requests.get(res, timeout=300).content)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-i", str(src), "-map", "0:v", "-map", "1:a", "-vf", "fps=25,scale=1080:1920",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-c:a", "pcm_s16le", "-shortest", str(D / "cut" / f"{k}_ls.mkv")], check=True)
    print("LS_OK", k, f"{secs:.2f}s ${usd}", "out", round(dur(D / "cut" / f"{k}_ls.mkv"), 2), "vs", round(dur(src), 2))
