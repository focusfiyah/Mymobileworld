# Gates: suit walk 8 s, PLAN stage

OWNS: **

Scope: plan, storyboard prompts and review page for the 8 s twin suit walk, shown to Ralph before any spend.

- [x] G1: the new room has its source and licence saved
  CHECK: grep -q "pexels.com/photo/gray-chair-3124079" rooms/SOURCES.md && test -s in/04_room_lobby.jpg && echo room_ok
  EXPECT: room_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=29a607f34ec7274c9281e9e45eb03ce8c9c2e8bbece1cf2da2414e5c8a21396c; exit=0; EXPECT=matched; output-sha256=35f9a2746359e273b9d670c84775e91e40cc0dbc24a3ffde1c8d64a7ddc5861f; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=70d22dcfdf7f/16 entries

- [x] G2: all 6 prompts pass the prompt lint and are marked checked
  CHECK: n=0; for f in prompts/*_still.txt; do python3 ../../grace/prompt_check.py lint $f --refs 4 | grep -q PROMPT_LINT_OK && n=$((n+1)); done; for f in prompts/*_clip.txt; do python3 ../../grace/prompt_check.py lint $f --refs 3 | grep -q PROMPT_LINT_OK && n=$((n+1)); done; test $n -eq 6 && test -s proof/prompts_checked.json && echo lint6_ok
  EXPECT: lint6_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=daa32bb3329b0bd81cac456643bfd9df197d550cd78b495f92b911db2e93b80f; exit=0; EXPECT=matched; output-sha256=2deec751b3937ec3fbbb174b6f11c6944be926eb717660f2995fc7aafed3a86b; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=70d22dcfdf7f/16 entries

- [x] G3: the twin prompt check passes on the stills and clips kits
  CHECK: cd ../.. && python3 tools/twin/twin_check.py prompts ralph/suit-walk/kit/stills.json ralph/suit-walk/kit/clips.json | tail -1
  EXPECT: TWIN_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=f141cfc10d2a910d37ec3402cc1b7e03bf081a0a56d6dbfbd5aca0f6d5c846ed; exit=0; EXPECT=matched; output-sha256=dd6b4a93df268833fcd95ed651e2c8c5406ded63d5b28bca438ea7134b7de7bb; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=70d22dcfdf7f/16 entries

- [x] G4: the book has one total line and no dollar spend above zero
  CHECK: test "$(grep -c "^TOTAL: \$0 cash" BOOK.md)" = 1 && echo book_ok
  EXPECT: book_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=b5c7823903641e012067b40b12899c5e87a535e862841e6677ce2123b2d836fa; exit=0; EXPECT=matched; output-sha256=a47e7f8530c11e82733648849ccb7fa293db9857b54456fa7d51ec0210db8e9e; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=70d22dcfdf7f/16 entries

- [x] G5: the review page is dark (color-scheme dark, never light dark)
  CHECK: grep -q "color-scheme:dark" page/index.html && ! grep -q "color-scheme: *light" page/index.html && echo dark_ok
  EXPECT: dark_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=e5ae74b962ac4379ee43abc1937519e9d6c3f3efd5587c11c6f725c7e174bafa; exit=0; EXPECT=matched; output-sha256=f6c66dfbb12aff9d14f3bc357fe939416569e4900a98fa4ff3239e377d89b72b; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=70d22dcfdf7f/16 entries

- [x] G6: the page was published and its body rendered dark in a light-mode browser (manual: artifact link + measured rgb)
  EVIDENCE: https://claude.ai/artifact/U3iHXTwnHsqtDDkKqKhLNs version 1797466173-bd48; Playwright colorScheme light: body rgb(15,17,21), text rgb(232,234,238), 2 of 2 images loaded (2026-12-17)

## CUT stage (2026-12-17)

- [x] G7: the cut is 1080x1920, 7.5-9 s, with audio
  CHECK: python3 -c "import subprocess,json;d=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height:format=duration','-of','json','cut/suit_walk_v1.mp4'],capture_output=True,text=True).stdout);v=[s for s in d['streams'] if s['codec_type']=='video'][0];a=[s for s in d['streams'] if s['codec_type']=='audio'];t=float(d['format']['duration']);print('cut_ok' if v['width']==1080 and v['height']==1920 and a and 7.5<=t<=9 else 'bad')"
  EXPECT: cut_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=0a6645f35ba0828133c3b0d0b68d2222d49209e07f0b125120c8e40553519c19; exit=0; EXPECT=matched; output-sha256=7e85402983dab18ccd4ec8ec57bb61444ec082603f17a6722030e84cd845013f; output-bytes=7; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=64a2c5b49b1c/16 entries

- [x] G8: the face matches Ralph and the cut is bright (twin_check rows)
  CHECK: cd ../.. && python3 tools/twin/twin_check.py cut ralph/suit-walk/cut/suit_walk_v1.mp4 --critique ralph/suit-walk/work/critique_v1.json 2>/dev/null | grep -E "^PASS  (face matches|bright)" | wc -l
  EXPECT: 2
  EVIDENCE: automatic-evidence=v1; definition-sha256=a43dad8a756680f0d342dbc1d2f9b5ec396c3ad7965a7ec102e293dbd8d1bbb3; exit=0; EXPECT=matched; output-sha256=53c234e5e8472b6ac51c1ae1cab3fe06fad053beb8ebfd8977b010655bfdd3c3; output-bytes=2; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=64a2c5b49b1c/16 entries

- [x] G9: earshot sound check ran and has no critical issue
  CHECK: cd ../.. && .claude/skills/earshot/scripts/es critique ralph/suit-walk/cut/suit_walk_v1.mp4 --video ralph/suit-walk/cut/suit_walk_v1.mp4 --out ralph/suit-walk/work/critique_v1.json 2>&1 | grep VERDICT
  EXPECT: 0 critical
  EVIDENCE: automatic-evidence=v1; definition-sha256=c6eed380d9806e7ddc6f82abb56f04d2bb0c22034ac3247d3f870c9e31de0b5f; exit=0; EXPECT=matched; output-sha256=3d20985abfe2cbf660391ba5fa02b16e6d651cd06b4734e2d66fe968de45c09c; output-bytes=104; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=64a2c5b49b1c/16 entries

- [x] G10: Flow credits used stay within the 40 cap (recorded in the book)
  CHECK: grep -q "20 + 12 = 32 of 40" BOOK.md && echo credits_ok
  EXPECT: credits_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=4d5a6c0c9d441854a84292ba870451296233b5da2f8e12ee0147a299d8d4cc05; exit=0; EXPECT=matched; output-sha256=903538826707cf25b50db1a02a47cf1d076800b865d4902ab2a71e9ae6927863; output-bytes=11; shell=/bin/sh; cwd=/home/user/Mymobileworld/ralph/suit-walk; path=64a2c5b49b1c/16 entries

- [x] G11: the cut is on the dark review page, checked in light mode (manual)
  EVIDENCE: https://claude.ai/artifact/U3iHXTwnHsqtDDkKqKhLNs version 1797471668-9c91; light-mode render body rgb(15,17,21); hook text and accent rows N/A (no text, no voice, Ralph's picks); 2x edges and frame 0 looked at (2026-12-17)
