# Gates: pink squeeze toys, Shot Cam quick cut

- [x] G1: all 10 originals are in Drive with the same size as the local file
  EVIDENCE: GOOGLEDRIVE_GET_FILE_METADATA sizes matched all 10 local sizes, 2026-12-31; store.py printed FILED 10
- [x] G2: the cut is 1080x1920, 7-20 s, no audio, no black or frozen stretch
  EVIDENCE: ffprobe 1080x1920, 405 frames, 13.5 s, video stream only; blackdetect/freezedetect printed nothing
- [x] G3: opens and ends on a moving product in hand, no on-screen text added
  EVIDENCE: 4 fps frame strip read: duck squeeze first and last; hard cuts only
- [x] G4: review page plays the cut in place and is dark in a light-mode browser
  EVIDENCE: body rgb(18,18,20) at color_scheme=light, width 390 no sideways scroll; artifact version 1798680244-9c24
