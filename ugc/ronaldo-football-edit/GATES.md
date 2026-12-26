# Gates: C Ronaldo Size 5 Football edit (Grace, 2026-12-26)

OWNS: ugc/ronaldo-football-edit/**

Scope: one silent 7-20 s edit (V1) cut from Grace's real HD footage only ($0, nothing generated), every feature shown (RONALDO hexagon, signature, R7 logo, gold graphic, valve, textured shell), reviewed by Ralph, CURRENT in Drive, done messages sent.

- [x] G1: Originals downloaded full size, equal to Drive sizes (52,333,099 / 38,574,363 B); folder listed (only these 2 clips)
  CHECK: stat -c %s orig/IMG_0177.MOV orig/IMG_0178.MOV | tr '\n' ' '
  EXPECT: 52333099 38574363
  CWD: .

- [x] G2: V1 is 1080x1920, silent, 7-20 s, within 0.15 s of plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
  CWD: .

- [x] G3: V1 has every planned cut, no stray/flash frame, mean brightness >= 110
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
  CWD: .

- [x] G4: Frame sheets viewed: all features shown; no text; no motion-blurred cut frames; 2x edge check of hands; REMOVED.md checked
  EVIDENCE: 2026-12-26 qc/d1_3fps.jpg viewed, blurry tail trimmed; 2x crops qc/zoom_sheet.jpg clean; no text; REMOVED.md empty
- [x] G5: Review page published (video stacked, full width, dark); Ralph asked via AskUserQuestion on that exact cut; phone push sent
  EVIDENCE: review https://claude.ai/artifact/5wuydR3LEkABF5PeKWA9nx; Ralph tapped "Approve, upload (Recommended)"; push sent
- [x] G6: After Ralph's OK: "CURRENT - C Ronaldo Football V1.mp4" in product folder 1wbgqrtWwGyZ8ypUV3LgPpcadnxbmahgL only, Drive size = local size
  EVIDENCE: Drive 1uILoKTOO3m9dNcYhXu_9G3b6hmxqIutJ 28,334,017 B = local out/ronaldo_d1.mp4
- [x] G7: Telegram sent (Grace group -5234107715 + Ralph 7628331161) "done" + check mark + Drive link only after G6
  EVIDENCE: Ralph msg 1564, Grace group msg 1565 (check mark, done)
- [x] G8: Brain job note + session log written, Active work line added/removed, BRAIN_OK, merged to main
  EVIDENCE: BRAIN_OK, merged to main
