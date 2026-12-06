"""Face lock check for Ralph's AI twin (Ralph 2026-12-06: "Are you putting like a lock prompt or something to lock the face?";
tapped "Yes, audit + lock all"). Free, local: OpenCV YuNet finds the face, SFace (opencv_zoo, Apache-2.0) turns it into a
128-number face print, and each sampled frame is compared with Ralph's real photos (cosine similarity, higher = same man).
  python3 face_match.py CLIP [CLIP ...] [--every 0.5] [--min 0.40]
Prints per clip: frames with a face, median and lowest score, FACE_OK / FACE_FLAG / NO_FACE. A flagged clip is looked at
before Ralph sees it and remade (TAAFT/Flow redo, asked with its cost). Models + refs in /root/.cache/face (setup: --setup)."""
import argparse, pathlib, subprocess, sys, statistics, hashlib
C = pathlib.Path("/root/.cache/face")
MODELS = {"face_detection_yunet_2023mar.onnx": "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4",
          "face_recognition_sface_2021dec.onnx": "0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79"}
ZOO = "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/"
REFS = {"glasses01.jpg": "1b7EAQ0w7gVrRZNee832bgech1NVqXjZn", "face01.jpg": "1jA5YQczqWGIRvodtdXtqMEeTd4RLHUZw"}  # Drive "Ralph AI Assets"

def setup():
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "opencv-python-headless"], check=True)
    C.mkdir(exist_ok=True)
    for f, sha in MODELS.items():
        p = C / f
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != sha:
            sub = "face_detection_yunet/" if "yunet" in f else "face_recognition_sface/"
            subprocess.run(["curl", "-sSL", "-o", str(p), ZOO + sub + f], check=True)
        assert hashlib.sha256(p.read_bytes()).hexdigest() == sha, f"{f} checksum differs"
    miss = [f for f in REFS if not (C / "ref" / f).exists()]
    if miss: print("download these from Drive into", C / "ref", {f: REFS[f] for f in miss})
    print("FACE_SETUP_OK" if not miss else "FACE_SETUP_REFS_MISSING")

def nets():
    import cv2
    det = cv2.FaceDetectorYN.create(str(C / "face_detection_yunet_2023mar.onnx"), "", (320, 320), 0.8)
    rec = cv2.FaceRecognizerSF.create(str(C / "face_recognition_sface_2021dec.onnx"), "")
    return det, rec

def feat(img, det, rec):
    import cv2
    h, w = img.shape[:2]
    if max(h, w) > 720: s = 720 / max(h, w); img = cv2.resize(img, (int(w * s), int(h * s))); h, w = img.shape[:2]
    det.setInputSize((w, h)); _, faces = det.detect(img)
    if faces is None: return None
    f = max(faces, key=lambda r: r[2] * r[3])          # biggest face = the presenter
    if f[3] < 0.08 * h: return None                    # too small to judge (wide shot)
    return rec.feature(rec.alignCrop(img, f))

def refs(det, rec):
    import cv2
    out = []
    for f in REFS:
        p = C / "ref" / f
        if p.exists():
            x = feat(cv2.imread(str(p)), det, rec)
            if x is not None: out.append(x)
    if not out: sys.exit("no reference face: run --setup")
    return out

def scores(clip, every, det, rec, R):
    """[(seconds, best match to Ralph)] for faces big enough to judge; frames read in order (seeking in mkv lands on wrong frames)."""
    import cv2
    cap = cv2.VideoCapture(str(clip)); fps = cap.get(cv2.CAP_PROP_FPS) or 24; step = max(1, int(round(fps * every))); sc = []; i = 0
    while True:
        ok, fr = cap.read()
        if not ok: break
        if i % step == 0:
            x = feat(fr, det, rec)
            if x is not None: sc.append((i / fps, max(rec.match(x, r, cv2.FaceRecognizerSF_FR_COSINE) for r in R)))
        i += 1
    return sc

def check(clip, every, lo, det, rec, R):
    sc = scores(clip, every, det, rec, R)
    if not sc: return f"{clip}: NO_FACE (no face big enough to judge)", None
    v = [s for _, s in sc]; med = statistics.median(v); worst = min(sc, key=lambda t: t[1])
    tag = "FACE_OK" if med >= lo else "FACE_FLAG"
    return f"{clip}: {tag} frames={len(v)} median={med:.2f} lowest={worst[1]:.2f}@{worst[0]:.1f}s", med

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("clips", nargs="*"); ap.add_argument("--every", type=float, default=0.5)
    ap.add_argument("--min", type=float, default=0.40); ap.add_argument("--setup", action="store_true"); a = ap.parse_args()
    if a.setup: setup(); sys.exit()
    det, rec = nets(); R = refs(det, rec); flags = 0
    for c in a.clips:
        line, med = check(c, a.every, a.min, det, rec, R); print(line); flags += "FACE_FLAG" in line
    print("FACE_ALL_OK" if not flags else f"FACE_FLAGS={flags}")
