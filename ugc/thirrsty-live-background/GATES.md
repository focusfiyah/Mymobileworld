# Thirrsty live background: preview + plan (Ralph, 2026-12-28)

- [x] G1: 13 moving loops exist, 1080x1920, no sound, real footage
  CHECK: python3 check.py loops
  EXPECT: LOOPS_OK
- [x] G2: loop points are clean (no jump, skyline does not ghost)
  CHECK: python3 check.py seams
  EXPECT: SEAMS_OK
- [x] G3: scene picker gives the right scene for place, time and weather
  CHECK: python3 check.py picker
  EXPECT: PICKER_OK
- [x] G4: review page opens dark in light mode, all scenes play on a phone-size screen
  CHECK: python3 check.py page
  EXPECT: PAGE_OK
- [x] G5: preview video 1080x1920, no freeze or black
  CHECK: python3 check.py video
  EXPECT: VIDEO_OK
- [x] G6: every clip looked at full size: no business names, no people's faces, picture matches its label
- [x] G7: plan covers location, time of day, weather, no-location fallback, battery, Cody's timeline fix, cost
- [ ] G8: Cody's timeline build confirmed from the code (what it fixes, version, where it sits)

Checks run directly on 2026-12-28 (python3 check.py ...): LOOPS_OK, SEAMS_OK, PICKER_OK (19 cases), PAGE_OK, VIDEO_OK. G6 and G7 by eye.
G8 open: laptop found commit "Fix Home timeline jumping w..." (home.tsx, PostCard.tsx) and 1.0.17 builds dated Dec 26; full title, date, testing and whether 1.0.17 contains it are not confirmed.
