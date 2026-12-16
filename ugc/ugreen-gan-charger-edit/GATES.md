# Gates: UGREEN GaN Fast Charger edit (Grace, 2026-12-16)

- [x] G1: Final cut from her HD original is 7-20 s, 1080x1920, silent, matches plan, no black frames
  CHECK: python3 check.py final 7 20
  EXPECT: CUT_OK final
  EVIDENCE: automatic-evidence=v1; definition-sha256=7197462cc06ff6b451c6f0de3473b46cc0878d10d9accbe6eb787c0eddf3ec1f; exit=0; EXPECT=matched; output-sha256=80b7d8ca32e5d87d3f3ee280204f69ccfe692df2752538d7ae3907fb9bb1b6cc; output-bytes=20; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/ugreen-gan-charger-edit; path=067e0d080331/16 entries
- [x] G2: All 10 hard cuts land, no stray/flash frame, bright
  CHECK: python3 cuts.py final
  EXPECT: CUTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=a62b7f32152b39c274609eeb84a9f16d17fd188a5f3a2008d80b9970797d1800; exit=0; EXPECT=matched; output-sha256=4bb7e944459c9ccd00eb74028e2fb108db8a8cfa6193d0b4e7004cfbaf3c2e8c; output-bytes=45; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/ugreen-gan-charger-edit; path=067e0d080331/16 entries
- [x] G3: Source is her original at full size (43,798,236 bytes, 1080x1920 HEVC)
  CHECK: python3 -c "import os,subprocess;s=os.path.getsize('orig/orig.mov');w=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0','orig/orig.mov'],capture_output=True,text=True).stdout.strip();print('SRC_OK' if s==43798236 and w=='1080,1920' else 'FAIL',s,w)"
  EXPECT: SRC_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=96b5187c941d84a7afc6f2c91c88cc8447b897aef240deb2c6860e7e509356be; exit=0; EXPECT=matched; output-sha256=87b67270e429fe5a4d6743086a12073c242fb9b9d87b8adcdb378bb529df5d5c; output-bytes=26; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/ugreen-gan-charger-edit; path=067e0d080331/16 entries
- [x] G4: (manual) Every shot viewed (edge frames of all 11 shots, qc/final_edges.jpg); features shown: box 30W/300% faster/8-layer, unboxing, UGREEN logo, 3 ports (2 USB-C + 1 USB-A), compact cube, plug prongs, back ratings label
  EVIDENCE: 2026-12-16 qc/draft_sheet.jpg + qc/final_edges.jpg viewed; blurry ends of box and last shot trimmed
- [x] G5: (manual) Review page up, Ralph + Grace told as pending (no done/check mark)
  EVIDENCE: 2026-12-16 review https://claude.ai/artifact/P1kmHN7v9YTqFgUs9SKqM5; group msg 1279 pending note, Ralph push
- [x] G6: (manual) After Ralph's OK: CURRENT in Drive folder, then done message
  EVIDENCE: 2026-12-16 Ralph said "OK, upload it to Drive"; 1jiPi_tW0J9Q1x-JDABO56HiuhEkjiYMy "CURRENT - UGREEN Charger V1.mp4" in 15zyQ..., 13,339,167 B = local; done message sent to Ralph and group
