# Gates: Cleanwaste Wag Bag November edits (Grace's own footage, 2026-11-19)

OWNS: ugc/wag-bag-nov-edit/**

Scope: 3 edits of Grace's "November Wag Bag Assets" (Drive 1XFgvGUCgiOur-NgC80uUl82dap__y2pY): G1 grey shirt with WagBag2, G2 grey shirt without it (1,3,4), B1 black shirt. Full quality from her originals, QC'd, OK'd by Ralph, CURRENT in Drive, done messages sent. 7 more later (total 10).

- [x] G1: All 4 originals downloaded at full size (local bytes = Drive bytes), 1080x1920 HEVC
  EVIDENCE: 2026-11-19 wb1 206,925,709 / wb2 13,996,041 / wb3 116,006,552 / wb4 72,136,612 B = Drive sizes; all 1080x1920 30 fps HEVC with AAC audio
- [x] G2: Grace's open questions (voice kept or silent, length) answered by her on Telegram
  EVIDENCE: 2026-11-19 group msgs 603-605 (relayed by session_01Y1Pt3ss5QMagk83NH6Jmvo): "Keep my voice and no music", length "As long as I'm talking", keep clip order 1,2,3,4 / 1,3,4, never reorder; her script in msg 605 (CTA written "It's linked below."). Replied msg 606
- [x] G3: All 3 cuts are 1080x1920, the agreed length, within 0.15 s of plan, no black frames, audio as agreed
  CHECK: python3 check.py all
  EXPECT: ALL_CUTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=06eb386ded0cad4b5e32cda6e14c17c0b6f1a49b9f3f2f916ac537da87da8759; exit=0; EXPECT=matched; output-sha256=c08d4d8350f591b7898ee5f326e3e6066941081ec2cd7dbc81ca03231aa521de; output-bytes=142; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=7f4fb4b02918/15 entries
- [x] G4: The 3 cuts are different from each other (no take of the same line used in two cuts at the same source time, different order/framing)
  CHECK: python3 check.py distinct
  EXPECT: DISTINCT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=5b97486201ce443182f73c6d5d64f62c65000b825a3f58e8418aa7bdfaecabbc; exit=0; EXPECT=matched; output-sha256=ed29a59926234dab38a4c18d3c27c5d68a5e9a18998cbea0383fa601b79e3e86; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=7f4fb4b02918/15 entries
- [x] G5: Every cut viewed on a frame sheet + around each cut: right shirt in every shot, every line clean (no flubbed word, no cut mid-word), earshot sound check run (or skipped with reason), REMOVED.md checked
  EVIDENCE: 2026-11-19 qc/*_1fps.jpg + first-second strips + seam strips viewed; fixed stray frames (takes now start on her clip's first frame, source cuts at scene 0.28), clipped "anywhere"/"everyone", grey_v2 hook swapped to the clean 0:23 take; medium.en transcripts qc/tr_* show every line whole; earshot critique qc/critique_*.txt: loudness/sync ok, "no music" + "hit density" skipped (Grace adds music; hits = box rustle under voice); REMOVED.md empty (nothing removed yet). Known: grey CTA takes open on her top ~0.8 s (flagged to Ralph)
- [x] G6: Review page with the 3 cuts stacked; Ralph told (push + email) incl. flagged claims (Pentagon 90 days, "sold out before", the word "shitting"); Grace answered without ✅
  EVIDENCE: 2026-11-19 https://claude.ai/artifact/9SLqU3JZzN6C7cVACyARSQ ; push requested; email 1a1f1579512599c8; Grace group msg 601 (questions, no ✅), Ralph private msg 602
- [x] G7: After Ralph's OK on each exact cut: CURRENT files in the Wag Bag product folder in "Grace Tiktok assets", Drive size = local, older versions moved per rule
  EVIDENCE: 2026-11-19 Ralph tapped "Approve all 3, upload (Recommended)" + "Keep as filmed (Recommended)". WagBag Final Edits 1ZgU9Z8oQkT_Wca_EkXtfd6AbDFHZZgG8: CURRENT - Wag Bag Nov Grey V1.mp4 1uMaNE5j8Wx8AjrZAZtX6I9urI2vKt2Hd 106,510,481 B, Grey V2 186_uvO-nwLyHyi0efMVdp4kSVwQlUPmq 91,030,488 B, Black V1 1b730bVM6wTWwOUYS-AeAMTti7yyJaKGw 69,024,085 B, each = local drive copy (crf 20 of the checked final; host.py verified sha256 of the hosted copy). Nothing replaced (October V1-V5 and the toilet kit are different videos), so nothing moved
- [x] G8: One "✅ ... is done and in Drive: <link>" per version to Ralph and in the group (reply to 598)
  EVIDENCE: 2026-11-19 Ralph private 607 / 609 / 611, group 608 / 610 / 612 (Grey V1, Grey V2, Black V1)
- [x] G9: Brain job note + session log, Active work line removed, BRAIN_OK; media packed MEDIA_OK
  EVIDENCE: 2026-11-19 Brain/Jobs/Wag Bag.md + Sessions/2026-11-19 Wag Bag November edits.md + Index + Jobs.md row, Active line removed (vault pushed). brain check: every term found, only failures are 4 broken links in other live sessions' notes (Grande, Bellavita, EverTrue), not touched. MEDIA_OK (tar 1r-e6D9cr76lRphcJZNTPXcut77CN5Wax, sha256 match)

## Round 2 (V2): close the gaps (Ralph 2026-11-19 ~03:40 UTC, relayed: "Grace lets me know that you are leaving gaps in between the conversations")
- [x] G10: Every V2 cut has no gap between her lines: lead <= 0.15 s, tail <= 0.35 s, no quiet run over 0.25 s (audio meter), her voice at 1.0x
  CHECK: python3 check.py gaps
  EXPECT: GAPS_ALL_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=a9e3551a3b0f82ad82b0fa5649f3f33cd62a5e3d89d4442909a5c7a263d21684; exit=0; EXPECT=matched; output-sha256=61cb6da7d336272f62acc736a1e43e19c390915ad0f56be0765a81ca8b45bb44; output-bytes=465; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=7f4fb4b02918/15 entries
- [x] G11: V2 cuts still pass the round-1 checks (size, voice, loudness, no stray frame, length as planned) and stay distinct
  CHECK: python3 check.py all && python3 check.py distinct
  EXPECT: DISTINCT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=833d187dd76fd03917f5a1afc3dafe7f84a5331aebf48b0b3caf287a54daac60; exit=0; EXPECT=matched; output-sha256=c5a78dc2a6cb4d2727c897e94427c978a31a7bbf213b7afa8bfd49e413197c17; output-bytes=154; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=7f4fb4b02918/15 entries
- [x] G12: Every line still whole in each V2 cut (re-transcribed, compared with V1), clip order and lines unchanged, frame sheets looked at
  EVIDENCE: 2026-11-19 qc/tr2_* (medium.en) show every line of V1 in the same order; grey V1 CTA mumble ("I'll link it below in that orange cart") is in her source the same way (qc/tr_cta_src). qc/*_v2_2fps.jpg looked at: right shirt, demo = rip/place/sit/seal, no flash. Black V1 opening scene change = her own box swing (videos.json scene_ok note)
- [x] G13: V2 review page with before/after gap numbers; Ralph told (push + email)
  EVIDENCE: 2026-11-19 https://claude.ai/artifact/9SLqU3JZzN6C7cVACyARSQ version 4 (Black V2 only after the scope change, before/after table); push requested; emails 1a1f2027f0422e79 (all three, superseded) + 1a1f204409698eeb (black only); hub session told
- [x] G14: After Ralph's OK: "CURRENT - Wag Bag Nov Black V2.mp4" in WagBag Final Edits, Black V1 renamed "Wag Bag Nov Black V1 (2026-11-19).mp4" in Older versions, size matches; one ✅ to Ralph and the group (reply 598). Scope (Ralph ~03:50 UTC, relayed): only the black video is redone; Grace edited the grey ones herself, so grey files stay untouched
  EVIDENCE: 2026-11-19 Ralph tapped "Approve, upload (Recommended)" on Black V2. Drive WagBag Final Edits: CURRENT - Wag Bag Nov Black V2.mp4 10cbzY1_sJ80hcinRGrVk-NSCQuV475So, 65,946,243 B = local drive copy (gapmeter GAPS_OK on it); Black V1 renamed "Wag Bag Nov Black V1 (2026-11-19).mp4" and moved to Older versions 1liz954HDVxBhewTbdgG4JqcGUTI2B-03. Grey files untouched. ✅ Telegram Ralph 613, group 614

## Batch 2: 7 more edits (Grace group msg 626, 2026-11-20: "complete the edits for the remaining videos ... don't use the same three you already used ... no need to use wag bag clip 2 ... make sure the shirt ... matches each edits")
- [x] G15: 7 new cuts (grey_v3-v5, black_v3-v6), each a different unused WagBag1 intro, no WagBag2, no two with the same body takes
  CHECK: python3 check.py distinct
  EXPECT: DISTINCT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=5b97486201ce443182f73c6d5d64f62c65000b825a3f58e8418aa7bdfaecabbc; exit=0; EXPECT=matched; output-sha256=ed29a59926234dab38a4c18d3c27c5d68a5e9a18998cbea0383fa601b79e3e86; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=7f4fb4b02918/15 entries
- [x] G16: All 7 pass the cut checks (1080x1920, her voice, loudness, no stray frames, length as planned)
  CHECK: python3 check.py all grey_v3 grey_v4 grey_v5 black_v3 black_v4 black_v5 black_v6 black_v7
  EXPECT: ALL_CUTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=8a80b4c609fa797b3fe9be42a29cc6660d838ce84241f913ecb3639706f72ef5; exit=0; EXPECT=matched; output-sha256=e6d0638a8765c989d7cd5d81134b2de552de0ccc659a7f2c52b4129522b3761c; output-bytes=361; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=7f4fb4b02918/15 entries
- [x] G17: No gaps in any of the 7 (lead <= 0.15 s, no quiet run over 0.25 s), voice at 1.0x
  CHECK: python3 check.py gaps grey_v3 grey_v4 grey_v5 black_v3 black_v4 black_v5 black_v6 black_v7
  EXPECT: GAPS_ALL_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=447aa8af1da296e938335fcce9c1fb7a91269dde276d167bee080fb5a4c70e52; exit=0; EXPECT=matched; output-sha256=9d4994ee475b7fee1edc8f49cf043ae707218c8922c4692b1e15769d70b5ad12; output-bytes=1220; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=7f4fb4b02918/15 entries
- [x] G18: Every cut re-transcribed (every line whole, order 1,3,4) and its frame sheet looked at (shirt matches in every shot)
  EVIDENCE: 2026-11-20 qc/tr2_<name> (medium.en) for all 7: every line present, order 1,3,4. Frame sheets qc/grey_v3_2fps.jpg, greys.jpg, blacks.jpg, fix2.jpg viewed: first pass caught grey_v5 with a black-shirt intro (wb1 106.74 is black; the shirt changes ~1:58), fixed by giving grey_v5 the 0:00 grey intro and black_v5 the 1:46 intro; recheck matched. earshot critique on all 7: loudness/sync fine; "no music" + "hit density" skipped (her voice-only edit, box rustle)
- [x] G19: Review page with all 7 stacked + gap numbers; Ralph told (push + email); Grace told it is on the way (no ✅)
  EVIDENCE: 2026-11-20 https://claude.ai/artifact/9SLqU3JZzN6C7cVACyARSQ version 5 (batch 2 on top, table + 7 videos); push requested; email 1a1fafdcc1b7b13d; Grace group 627 (plan) + 631 (count correction), no ✅; hub session told
- [x] G20: After Ralph's OK on each exact cut: CURRENT files in WagBag Final Edits (sizes match), one ✅ per version to Ralph and the group (reply 626)
  EVIDENCE: 2026-11-20 Ralph: "When done upload all 8 to drive and send message done" (Grey V3-V5 kept as they are, his tap). WagBag Final Edits: Grey V3 17CD7Ovn9xRuwYx-xjq6cSGe4DXDPL1OD 76,827,588 B; Grey V4 1OL2ldgUScvEgbyPnSe4WQFW9JCK9mWQW 76,496,413; Grey V5 1DvBG43c3-UK0i976AkgtTjfzD3FphGCP 76,517,447; Black V3 1WBTIWDeTiUeVkzeWS1CznyXOc5LniIBa 67,956,749; Black V4 1khZR9tRhsUFTPLfbWauLROzpSDROvXEo 64,368,907; Black V5 1NFlWtOEMb_rdCJ1a9kV1LgbNmrg2ix1s 65,447,901; Black V6 1ty6dczZytUM4thNgGWIGI3c91CTJvvFh 60,624,692; Black V7 1FUpCvFbdwD26PWmmpIMPAcYpfxX5SYZi 67,222,428 (all = local drive copies, sha256-checked hosted copies, gapmeter GAPS_OK on each). ✅ Ralph 643-657 odd, group 644-658 even. Review page v6 has all 8

## Batch 3: 1600s vs 2000s (Grace group msg 671, 2026-11-21; clips 1600VS2000.1 18nt-QLIyZCIrxt3rqGGHPNFUHAAJwxLp, 1600VS2000.2&3 1aF4Eg3sV8SyCoHG2dn8NN0MeykQKFu38)
- [x] G21: Both versions (y1600_beanie, y1600_cap) pass the cut checks
  CHECK: python3 check.py all y1600_beanie y1600_cap
  EXPECT: ALL_CUTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=db18235b8e95c481441f5636700f1a2147ab2c6fe54247b767544d30422184e3; exit=0; EXPECT=matched; output-sha256=971c49dece09e2e98b1049090c883948178395c2b9a8b5457862203174ba3b57; output-bytes=105; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=2076bccc293f/16 entries
- [x] G22: No gaps in either version
  CHECK: python3 check.py gaps y1600_beanie y1600_cap
  EXPECT: GAPS_ALL_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=6212abb2a4b251c0111da34bf64760c13447a461ab189854f9475cf47ecc9942; exit=0; EXPECT=matched; output-sha256=8938c2a70723ae1bb11081618fd6992d668dd89a1d446978acf0d7bd0a243a7c; output-bytes=314; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=2076bccc293f/16 entries
- [x] G23: Her script order, every line present (re-transcribed; NASA stretch re-checked on its own), one hat per video on the frame sheet; claims flagged to Ralph only; review page + push + email
  EVIDENCE: 2026-11-21 qc/tr2_y1600_*, qc/y1600.jpg; review v7; email 1a200422d1f88fd0; Grace told msg 672 (no ✅)
- [x] G24: After Ralph's OK: CURRENT in WagBag Final Edits (sizes match), one ✅ per version to Ralph and the group (reply 671)
  EVIDENCE: 2026-11-21 Ralph: "Approved". CURRENT - Wag Bag Nov 1600s Beanie.mp4 1cVu3Lt43Kml-76b6p1wG0VPq-xBOIMqE 67,150,371 B; CURRENT - Wag Bag Nov 1600s Cap.mp4 1gIJL8gYtMWwZtgEA2SDc08ePKMtcmyWT 68,620,812 B (= local drive copies, GAPS_OK). ✅ Ralph 673, 675; group 674, 676
- [x] G25: 3 more 1600s versions (Grace msgs 677/678: 5 total, one per opener) pass the cut, gap and distinct checks
  CHECK: python3 check.py all y1600_beanie2 y1600_beanie3 y1600_cap2 && python3 check.py gaps y1600_beanie2 y1600_beanie3 y1600_cap2 && python3 check.py distinct
  EXPECT: DISTINCT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=382b7e9aac6b09ddb34734f7926e6b233e0b378d0e3252ffd95b7ae339ddf094; exit=0; EXPECT=matched; output-sha256=7d3b2e2394188e3e72c16ea97ba92f12b35d06aa6e0c8894d2f2d90aafc0d150; output-bytes=634; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=46f9be0bd62d/16 entries
- [x] G26: Every line re-transcribed, one hat per video on the frame sheet (qc/y1600b.jpg), on the review page v8, Ralph told (push + email), Grace told msg 679 (no ✅)
  EVIDENCE: 2026-11-21 qc/tr2_y1600_beanie2/beanie3/cap2; review v8
- [x] G27: After Ralph's OK: the 3 CURRENT in WagBag Final Edits (sizes match), one ✅ each to Ralph and the group (reply 678)
  EVIDENCE: 2026-11-22 Ralph: "Approved". Beanie 2 1l5ckbkHadJKk5bHbc5ik9Mx3ez3muGvG 64,828,014 B; Beanie 3 11ZO3dCGsk5_hp8A_sJZ11Qda6SU4oeNM 64,517,891; Cap 2 1iT2vGZa-FUuUhWCYN8HdcgOd7WQy6vUY 65,105,331 (= local, GAPS_OK). ✅ Ralph/group msgs 680/681 682/683 684/685

## Batch 4: December Wag Bag Assets (Grace group msgs 1247/1248, 2026-12-15; one clip f7478294a13543ba927e545bf00ab494.mov, Drive 1EhgsqH7BRaNm8Dy7aEkjPiQhImntgHO6, 172,657,304 B; each line filmed about 3 times, last two lines 2 takes)
- [x] G28: The clip is downloaded at full size and every line mapped to its takes
  EVIDENCE: 2026-12-15 orig/dec1.mov = Drive size 172,657,304 B, 1080x1920, 196.1 s. Takes: demo x3 (0-41 s), NASA powder x3 (42-79), power goes out x3-4 (79-107), 1800s sanitation x3+ (107-140), 12 kit vs box of 50 x2 (141, 166), sold out / Pentagon / link x2 (150, 180). Same outfit all the way (black top, pink headband). tr/dec1_medfull + dec1_d1/dec1_d2 (re-checks of two stretches the first pass skipped)
- [x] G29: Grace told the plan (3 videos, filmed order, take 1/2/3 of each line, duplicate one take at the end), no ✅
  EVIDENCE: 2026-12-15 group reply to 1248
- [x] G30: 3 cuts (dec_v1-v3), her voice, no music, filmed line order, 1080x1920, no stray frames
  CHECK: python3 check.py all dec_v1 dec_v2 dec_v3
  EXPECT: ALL_CUTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=6b504cbda9cc5754ae58fd1add93881e8ee22ec193cf6146fd802b54e086781f; exit=0; EXPECT=matched; output-sha256=33fd599a6caa3cf24cde3fdde1e6669a2454fcc1e0aa2ad67bd5ef443a4edfb3; output-bytes=139; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=f470710ecdef/16 entries
- [x] G31: No gaps in any of the 3 (lead <= 0.15 s, no quiet run over 0.25 s)
  CHECK: python3 check.py gaps dec_v1 dec_v2 dec_v3
  EXPECT: GAPS_ALL_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=cbd87e170378b175cdaa7de9e18006f65e0040dfb196ae186623f2a762961b2c; exit=0; EXPECT=matched; output-sha256=8b5ec08d5d3eddd93539a4ac5dab9d34de9a0ac96fdcd9e968e0542f9ab87c10; output-bytes=465; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/wag-bag-nov-edit; path=f470710ecdef/16 entries
- [x] G32: The 3 cuts are different (no take used in two cuts except the two reused end takes, which must differ in the order or neighbouring takes), every line re-transcribed whole, frame sheets looked at, earshot run
  EVIDENCE: 2026-12-15 check.py distinct DISTINCT_OK (video 3 = box take 1 + closing take 2, a mix neither other video has); qc/tr2_dec_v1/v2/v3 (medium.en): every line in filmed order, "1800s" in each; qc/dec_all.jpg viewed: same person, black top, pink headband, room in all; earshot critique qc/critique_dec_v*.txt: loudness/sync fine, "no music" + "hit density" skipped (Grace wants voice only, box rustle)
- [x] G33: Review page (dark, per the 2026-12-10 rule) with the 3 stacked and gap numbers; Ralph told by phone push (no email, paused); claims flagged to Ralph only (Pentagon 90 days, NASA powder, sanitation line)
  EVIDENCE: 2026-12-15 https://claude.ai/artifact/9SLqU3JZzN6C7cVACyARSQ version 9; rendered in a light-mode Chromium: body rgb(20,23,29), text rgb(232,235,241), color-scheme dark; older sections made dark in the same update; push requested; hub session told
- [x] G34: After Ralph's OK: CURRENT in WagBag Final Edits (sizes match), one ✅ per version to Ralph and the group (reply 1248)
  EVIDENCE: 2026-12-15 Ralph 'Ok'. Drive CURRENT - Wag Bag Nov December 1/2/3 (14aIwhfmF_RmLY8qnJDKu8E_UV33qTMR4, 1VugRs4P-HlCrkSkR9tTBSDs4NNDBAQ7p, 1ANPSgS1hmuGjC1s0zzwR9Q_ARnQCViBb) sizes 59570372/62409803/61035959 = local; gapmeter on Drive copies longest 0.25/0.25/0.23; Telegram ✅ group msgs 1252,1254,1256 (reply 1248) + Ralph 1253,1255,1257.

## Batch 4b: mirror (Grace msg 1259, 2026-12-16)
- [x] G35: dec_v1m-v3m = hflip of the approved renders; check.py all + gaps pass; box text reads correctly on the frame sheets
  EVIDENCE: ALL_CUTS_OK, GAPS_ALL_OK (longest 0.25/0.25/0.23); qc/mirror/sheet_v1.jpg, sheet_v2m.jpg, sheet_v3m.jpg looked at: CLEANWASTE, THE ORIGINAL WAG BAG, FOR ALL WALKS OF LIFE read the right way. Review page v10.
- [x] G36: After Ralph's OK: mirrored files are CURRENT in WagBag Final Edits (sizes match), the 2026-12-15 December 1-3 renamed v1 (2026-12-15) into Older versions, one ✅ per video to Ralph + group (reply 1259)
  EVIDENCE: 2026-12-16 Ralph 'Approved'. CURRENT December 1/2/3 mirrored = 10Bt9b_iOt63YO-qRTEDA9NOUWVH0yAkk, 1fzwudYRXD5MLK3r3yxr8Aqk8yf2V7RoA, 1-TJilGBwPeeg-OfCC-HzTwq9oGQef4Kh, sizes 59878659/62451853/60802623 = local; old ones renamed v1 (2026-12-15) and moved to Older versions (Composio PATCH; Drive connector refused the move); gapmeter longest 0.25/0.25/0.23; ✅ msgs to group (reply 1259) + Ralph.

## Batch 5: December 16th clips (Grace msgs 1346/1367, 2026-12-17)
- [x] G37: Grace's edit transcribed and sent to her as a copy block (msgs 1370/1371); scripts/grace_dec16_edit_transcript.txt
  EVIDENCE: Telegram ok 1370, 1371.
- [x] G38: 3 cuts dec16_v1-v3 in her edit's line order, no take her edit used (audio-matched: R@2.4 B@16.3 T@34.3 D@52.2 S@71.8 N@87.7 P@125.8 Z@160.3 H@197.7 in dec16b; K@7.4 W@61.4 L@84.1 G@97.6 F@115 in dec16a) except lines with no spare take (flagged)
  EVIDENCE: dec16_v1-v3 built in her order from unused takes; exceptions (only 1-2 takes): kits full take (v3), selling L1 + grab G2 in all 3, bucket B2 in v1+v3, history H4 in v2+v3 (H3 has broken source frames 206.7-207.2); flagged on review v11.
- [x] G39: mirrored (originals read backwards); box text reads right on each frame sheet
  EVIDENCE: grade starts hflip; qc/dec16/sheet_dec16_v1..v3.jpg looked at: The Original WAG BAG, CLEANWASTE, 12-PACK read right.
- [x] G40: every line present and whole (re-transcribed); check.py all/gaps/distinct OK
  EVIDENCE: qc/tr_dec16_v1..v3 all lines whole (2nd model on doubtful spots: 'and', zip bag fixed in v3); ALL_CUTS_OK, GAPS_ALL_OK (0.21/0.23/0.20); gray-frame scan none; distinct: dec16 no clash (only old dec_v*m copies clash, by design).
- [x] G41: review page dark, Ralph sees it before Drive; Grace told it's pending (no ✅)
  EVIDENCE: review page v11 (dark page, Dec 16 on top); Grace told pending msg (reply 1369), no ✅.
- [x] G42: After Ralph's OK: CURRENT in Drive (sizes match), one ✅ per video to Ralph + group
  EVIDENCE: 2026-12-17 Ralph 'Aprroved'. CURRENT - Wag Bag Nov December 16 #1/#2/#3 = 12DVqi8gYYlr_-UHNhmZxig9hNyigdAVX, 1ABQmSxhYJxbcG_K1ZqVDDjSFydE7qvKa, 1YOl2UYH8PIVCYc54xTGj3QOCWkDP0tTZ; sizes 77171001/79672825/79233211 = local; gapmeter 0.21/0.23/0.20; ✅ to group (reply 1367) + Ralph.
