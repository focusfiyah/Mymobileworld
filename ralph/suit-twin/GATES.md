# Gates: suit twin fashion video, PLAN stage

OWNS: **

Scope: research, script and plan for an AI-twin fashion video of the 3-piece suit, shown to Ralph before any spend.

- [x] G1: the product facts, reviews and flags are saved with their source
  CHECK: test -s research/PRODUCT.md && grep -q FLAGS research/PRODUCT.md && echo product_ok
  EXPECT: product_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=77ccc340e54876e62480769fc016af886c83ffcb6b2a003aeb4db2f8e7b51d54; exit=0; EXPECT=matched; output-sha256=71856954fa742751c1c1aad6e2cbc96ac81ad6ab91528ba77a6991e38c951fc5; output-bytes=11; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-twin; path=57774e25895a/16 entries

- [x] G2: at least 5 reference videos with measured views are listed
  CHECK: test "$(grep -c "^| @" research/REFERENCES.md)" -ge 5 && echo refs_ok
  EXPECT: refs_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=b13b20dd1a3465cf3ecbf678d2303c2dd3f6ac32d5e68056a541e8fae8d57611; exit=0; EXPECT=matched; output-sha256=cbdf33ae4484cf4e989f611b089f1e1595f6f211dcc2ec81247355b5dee70915; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-twin; path=57774e25895a/16 entries

- [x] G3: the script has no price number and no dollar sign
  CHECK: if grep -E '[0-9$]' script.txt; then echo bad; else echo no_price_ok; fi
  EXPECT: no_price_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=9f3f0bd060ed23e435816a541fc894a5e0674436ad4b7c58cf144e0f831a94be; exit=0; EXPECT=matched; output-sha256=b1eaaec02a65b65b8e3e25c6f9b6b0305bc245de5e4e3564933b6148bbcb8d86; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-twin; path=57774e25895a/16 entries

- [x] G4: the script closes with the orange cart line
  CHECK: tail -1 script.txt | grep -qi "^it.s in the orange cart" && echo ending_ok
  EXPECT: ending_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=2497fd3f1938a13c9b88101891adac22da327b89c93b30c084d63b663c1282b4; exit=0; EXPECT=matched; output-sha256=a8c02da20ad4bec16fa3a123f6599bcff4e61f2ebdd07b3dbc77e946350cb7dd; output-bytes=10; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-twin; path=57774e25895a/16 entries

- [x] G5: the script reads at grade 6 or lower
  CHECK: python3 ../../.claude/skills/tiktok-shop-coach/scripts/tiktok.py readability script.txt | awk '/Grade level/{ if ($4+0<=6) print "grade_ok" }'
  EXPECT: grade_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=5b2d2ad73ed5e136764ef3230cb7bce5cb014efaaae2153efb43d9dfcd141bfa; exit=0; EXPECT=matched; output-sha256=6d4e52de24b442524809ed9935522e4e589af91f3ffc98f7bc564c48cf1dcf1f; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-twin; path=57774e25895a/16 entries

- [x] G6: the hook scores 50 or more
  CHECK: head -1 script.txt > /tmp/h.txt && python3 ../../.claude/skills/reels-script/scripts/hookscore.py /tmp/h.txt | awk '/HOOK SCORE/{ if ($(NF-1)+0>=50) print "hook_ok" }'
  EXPECT: hook_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=a56de334ce19f09ef9c3bffc958e5e80e24d75c4f77304b426061d9b887e4ee6; exit=0; EXPECT=matched; output-sha256=df05c0bf9a48a2b300115947f96442646312645687685878ce44cd0ca10aba9f; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-twin; path=57774e25895a/16 entries

- [x] G7: the plan page is published, dark in light mode, with one TOTAL line
  EVIDENCE: 2026-12-16 artifact CkcS8Lv9FZLicrAQ9Yw7FV; rendered in light mode body rgb(15,17,21); TOTAL line present

## DELIVERY stage (2026-12-16)
- [x] G8: the approved final is in Drive at the local size
  EVIDENCE: Drive 1LWs8Q3pgDlVuJFQ5vnGxj0IJHQ_JPO38 "CURRENT - Suit twin V1.mp4" size 90151413 = local cut/suit_twin_v1_final.mp4; folder 1QNXUfiuwwAc9Hrox0zqXWgwYpuIdGGDu
- [x] G9: the cut says every script line (transcript of the final cut matched all 7 lines)
- [x] G10: job media stored in Drive
  CHECK: python3 ../../tools/media/media.py check | tail -1
  EXPECT: MEDIA_OK
- [x] G11: twin check on the cut: 6 of 8 PASS; hook-text row N/A (no on-screen text by Ralph's default), accent row FLAG accepted by Ralph by ear ("Cut it, I'll listen", then "Approve it")
