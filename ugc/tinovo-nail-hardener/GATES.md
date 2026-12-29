# GATES: Tinovo Uno Keratin Nail Hardener (Grace's own footage, silent cut)

- G1 All nine originals downloaded at full size (match Drive sizes)
  CHECK: python3 -I -c "import os;s={245:75504007,246:30985449,247:71383507,248:33054243,249:91197567,250:61808969,251:29236525,252:155487738,253:179277563};bad=[n for n,v in s.items() if os.path.getsize(f'src/IMG_0{n}.MOV')!=v];print('G1_OK' if not bad else bad)"
  EXPECT: G1_OK
- G2 Review cut is 1080x1920, 7-20 s, no audio track (silent for her music)
  CHECK: python3 -I qc_cut.py out/tinovo_v1_review.mp4 spec
  EXPECT: SPEC_OK
- G3 No freeze frames, no black frames inside the cut
  CHECK: python3 -I qc_cut.py out/tinovo_v1_review.mp4 freeze
  EXPECT: FREEZE_OK
- G4 Colour is SDR-correct (HLG tone-mapped, not washed out): mean luma 80-210 on every shot
  CHECK: python3 -I qc_cut.py out/tinovo_v1_review.mp4 luma
  EXPECT: LUMA_OK
- G5 Every product feature shown (label, open bottle + brush, application on nail, thin/peeling before, after hands, bottle held): checked on frame sheet
  MANUAL: look at work/sheets/cut_v1.jpg, one tick per beat in shots.md
- G6 Edges of hands and the first second checked at 2x, no halo/smear (real footage, but still looked at)
  MANUAL: work/sheets/cut_v1_zoom.jpg
- G7 No on-screen text, no overlays, no pictures added; REMOVED.md checked
  MANUAL: frame sheet shows only Grace's footage
- G8 Nothing goes to Drive "CURRENT" until Ralph OKs this exact cut
  MANUAL: Ralph's tapped OK recorded in README Status
