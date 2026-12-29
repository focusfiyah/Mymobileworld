# Gates: Electric USB Brush Cleaner edit (Grace, 2026-12-29)

- [ ] G1: Final cut from her HD originals is 7-20 s, 1080x1920, silent, matches plan, no black frames
  CHECK: python3 check.py final 7 20
  EXPECT: CUT_OK final
- [ ] G2: All 9 hard cuts land, no stray/flash frame, bright
  CHECK: python3 cuts.py final
  EXPECT: CUTS_OK
- [ ] G3: Sources are her originals at full size (4 files, byte sizes match Drive, 1920x1080 HEVC rotated to 1080x1920)
  CHECK: python3 -c "import os;e={'0254':228178626,'0255':52942204,'0256':142200833,'0257':68369497};print('SRC_OK' if all(os.path.getsize(f'orig/{k}.mov')==v for k,v in e.items()) else 'FAIL')"
  EXPECT: SRC_OK
- [x] G4: (manual) Every shot viewed at start/middle/end (qc/final_edges.jpg); features shown: water fill, spin + blue light, silicone lid rack, brush storage, cleaning pad, power button, dirty-water result, clean fluffy brush, USB cable to wall
  EVIDENCE: 2026-12-29 qc/final_edges.jpg viewed (start/mid/end of all 10 shots); shot 7 and 9 trimmed after a pulled-back angle and a motion-blur end
- [x] G5: (manual) Review page up, Ralph told (push), no done mark to Grace until Ralph OKs
  EVIDENCE: 2026-12-29 https://claude.ai/artifact/6iuoiHAVGoW5q1NrS5F4rY
- [x] G6: (manual) After Ralph's OK: CURRENT in Drive folder 1tff8gqf..., size equals local, then done message
  EVIDENCE: 2026-12-29 Ralph said "Approved"; 1TCDfqtNGIbBVJ4x7_l1-HZavXlUqvT8Y in 1tff8gqf..., 11,919,887 B = local; done message sent to Ralph and Grace group
