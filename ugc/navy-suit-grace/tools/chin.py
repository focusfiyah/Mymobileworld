"""Per-frame chin line (lowest face/beard point) of a clip, with MediaPipe FaceLandmarker (chin landmark 152 + jaw).
python3 chin.py CLIP [--step N]  -> prints t, chin_y (px, full frame), face found; writes CLIP_chin.json beside the job's work dir.
Used to place each faceless crop below the chin (Ralph 2026-12-16: crop each clip below the chin)."""
import sys, json, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
clip = sys.argv[1]; step = int(sys.argv[sys.argv.index('--step') + 1]) if '--step' in sys.argv else 1
lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path='/root/.cache/mp/face_landmarker.task'), num_faces=1, min_face_detection_confidence=0.3))
cap = cv2.VideoCapture(clip); fps = cap.get(5); W, H = int(cap.get(3)), int(cap.get(4)); out = []; i = 0
while True:
    ok, f = cap.read()
    if not ok: break
    if i % step == 0:
        r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
        rec = None
        if r.face_landmarks:
            p = r.face_landmarks[0]; ys = [q.y * H for q in p]; xs = [q.x * W for q in p]; chin = p[152].y * H
            rec = (chin, min(ys), sum(xs) / len(xs), max(ys) - min(ys))
        else:   # small far face: search tiles of the top 70% at 3x
            T = W // 2
            for ty in range(0, int(H * 0.7) - T // 2, T // 2):
                for tx in range(0, W - T + 1, T // 2):
                    tile = cv2.resize(f[ty:ty + T, tx:tx + T], None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
                    rr = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(tile, cv2.COLOR_BGR2RGB)))
                    if rr.face_landmarks:
                        p = rr.face_landmarks[0]; ys = [ty + q.y * T for q in p]; xs = [tx + q.x * T for q in p]
                        c = ty + p[152].y * T
                        if rec is None or c > rec[0]: rec = (c, min(ys), sum(xs) / len(xs), max(ys) - min(ys))
                if rec: break
        if rec: out.append({'t': round(i / fps, 3), 'chin': round(rec[0]), 'top': round(rec[1]), 'x': round(rec[2]), 'beard_est': round(rec[0] + 0.12 * rec[3])})
        else: out.append({'t': round(i / fps, 3), 'chin': None})
    i += 1
json.dump({'W': W, 'H': H, 'fps': fps, 'frames': out}, open(sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else clip + '_chin.json', 'w'))
found = [o for o in out if o['chin'] is not None]
print(clip, W, H, 'frames', len(out), 'face found', len(found), 'max beard_est', max([o['beard_est'] for o in found] or [0]))
