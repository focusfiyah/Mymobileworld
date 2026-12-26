# Gates: Girls' 8-Piece Cartoon Underwear Set edit (Grace, 2026-12-26)

OWNS: ugc/girls-underwear-set-edit/**

Scope: one silent 7-20 s edit (V1) cut from Grace's real HD footage only ($0, nothing generated), every feature shown (8 pieces, cartoon prints, fabric/waistband), reviewed by Ralph, CURRENT in Drive, done messages sent.

- [x] G1: Originals downloaded full size, equal to Drive sizes (91,838,563 / 15,735,395 / 81,724,837 B)
  CHECK: stat -c %s orig/IMG_0167.MOV orig/IMG_0168.MOV orig/IMG_0169.MOV | tr '\n' ' '
  EXPECT: 91838563 15735395 81724837
  CWD: .

- [x] G2: V1 is 1080x1920, silent, 7-20 s, within 0.15 s of plan, no black frames
  CHECK: python3 check.py d1 7 20
  EXPECT: CUT_OK d1
  CWD: .

- [x] G3: V1 has every planned cut, no stray/flash frame, mean brightness >= 110
  CHECK: python3 cuts.py d1
  EXPECT: CUTS_OK
  CWD: .

- [x] G4: Frame sheets viewed: all 8 pieces, 4 prints, stretch, waistband, lining shown; no child face/body in any frame (flag to Ralph if any); no text; 2x edge check of hands; REMOVED.md checked
  EVIDENCE: 2026-12-26 qc/d1_3fps_1-2.jpg + end.jpg viewed (adult hands and flat garments only, no child); 2x crops z85/z130 clean; end trimmed off a corner object; REMOVED.md empty

- [x] G5: Review page published (video stacked, full width, dark); Ralph asked via AskUserQuestion on that exact cut; phone push sent
  EVIDENCE: 2026-12-26 review https://claude.ai/artifact/L49r3RFXZvQmdrf8BzUgQG; Ralph tapped "Approve, upload (Recommended)"; push sent

- [x] G6: After Ralph's OK: "CURRENT - Girls Underwear Set V1.mp4" in product folder 16ZGYpl_sPcmtsU11kePlvd2V80hiBKsg only, Drive size = local size
  EVIDENCE: Drive 1cMzbQLpyW2cIQZSbxdwwJkFyp8-uZV7F 24,052,918 B = local out/girls_d1.mp4, folder 16ZGYpl_sPcmtsU11kePlvd2V80hiBKsg

- [x] G7: Telegram sent (Grace group -5234107715 + Ralph 7628331161) "done" + check mark + Drive link only after G6
  EVIDENCE: 2026-12-26 Ralph msg 1556, Grace group msg 1557 (with check mark)

- [x] G8: Brain job note + session log written, Active work line added/removed, BRAIN_OK, merged to main
  EVIDENCE: 2026-12-26 BRAIN_OK (662 notes); vault pushed; job merged to origin/main (90a696a)

- [x] G9: Grace msg 1558 folded in: V2 ~20 s (7-20), bag opening, all 8 designs listed and ticked against the cut; Ralph's OK on V2; Drive V2 size = local; V1 to Older versions; Telegram done to Ralph and Grace
  CHECK: python3 check.py d2 7 20
  EXPECT: CUT_OK d2
  CWD: .
  EVIDENCE: 2026-12-26 CUT_OK d2 19.90s, CUTS_OK cuts=12; Drive V2 24,896,465 B = local; designs A-D bralette+panty each seen
