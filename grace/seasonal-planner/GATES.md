# Gates: TikTok Shop seasonal planner (Grace msg 896-899, 2026-11-29)

- [x] G1: Every checked holiday date matches the Nager.Date public holiday API
  CHECK: python3 check_dates.py
  EXPECT: DATES_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=d56e042ae5837bc443fb38bf47a2c3a1d23eae2d9b9789df24a728ac447bb95c; exit=0; EXPECT=matched; output-sha256=dceeeabdb417a79321a424c898aea53fe4315a76e3d3994a7f8c8423929585f0; output-bytes=293; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=ea5c507fef57/16 entries
- [x] G2: The countdown sheet builds with 20+ moments and live formulas
  CHECK: python3 -c "import openpyxl;ws=openpyxl.load_workbook('countdown.xlsx')['Countdown'];n=sum(1 for r in range(6,ws.max_row+1) if ws[f'A{r}'].value);f=str(ws['H6'].value).startswith('=IF(TODAY()');print('SHEET_OK' if n>=20 and f else f'SHEET_FAIL n={n}')"
  EXPECT: SHEET_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=baaf6593c46cc21d5f59abb1aae6d4d7df1256e11ab3f50711d2f0d0ac831a3b; exit=0; EXPECT=matched; output-sha256=13755046e36583c42ddc1aa76634dc72c1d8396345c5ead366a1d475e68e4b7d; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=ea5c507fef57/16 entries
- [x] G3: Grace's message and poll read at grade 6 or lower
  CHECK: python3 -c "import re;g=[float(re.search(r'Kincaid\): ([\d.]+)',open(f).read()).group(1)) for f in ('proof/readability_msg.txt','proof/readability_poll.txt')];print('READ_OK' if max(g)<=6 else g)"
  EXPECT: READ_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=b250f81783eea8adf8196eca428016845e9981932132cc1de41dee79af4a19d9; exit=0; EXPECT=matched; output-sha256=94461fc37c7ae6f3ab58167a0fd7157296b21c8fbe3c651961fd7cbe0e594a18; output-bytes=8; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=ea5c507fef57/16 entries
- [x] G4: Telegram sends logged OK (Grace advice reply to 899, poll alone in a pre block, Ralph line)
  CHECK: python3 -c "import json;l=[json.loads(x) for x in open('proof/telegram_log.jsonl')];k={x['kind'] for x in l if x['ok']};print('TG_OK' if {'grace_advice','grace_poll','ralph_line'}<=k else k)"
  EXPECT: TG_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=8b3fa6ecf90847597defd84deae6b0f2eaeeafe171a84f6ceff17a587273edb3; exit=0; EXPECT=matched; output-sha256=879c8497798954265c664f7eaa704b82ad4554e6f08efeee0bf5cea5579c6b61; output-bytes=6; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=ea5c507fef57/16 entries
- [x] G5: (manual) Drive folder in Grace Tiktok assets shared anyone-with-link writer, sheet read back with live formulas
  EVIDENCE: 2026-11-29 get_file_permissions on sheet 1Y3eP_-lLkhLRi6FPqqSXr_3yCmk7gwtkzQ_JCox2XwY shows anyoneWithLink writer (inherited from folder 1lT3eJl2VYLkBFysWSSvaoiky9VwySoD0); read_file_content showed live TODAY() status column.
- [x] G6: (manual) Ralph asked with AskUserQuestion + push + email about selling it and how it relates to his public products
  EVIDENCE: 2026-11-29 push requested, Gmail id 1a224b1f5c1fbe53, AskUserQuestion answered "Grace's own product".
- [x] G7: Brain note + session log, brain check
  CHECK: cd /home/user/Mymobileworld && python3 tools/brain/check.py --terms "seasonal planner"
  EXPECT: BRAIN_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=4a2586957d076abd03f087a5db53adcb7c42ac52e579faee55e24879d2f94956; exit=0; EXPECT=matched; output-sha256=150c398682111570077ef8766d7b94aaea7997b13cc2d223d3def32e3f6a0403; output-bytes=51; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=ea5c507fef57/16 entries

## Standalone app on Netlify (Ralph 2026-11-29: "host it on Netlify ... so that Grace can use it outside of Claude")
- [x] G8: Live site passes the browser test (24+ moments, no overflow at 400px, manifest + icons, notes kept after reload, calendar file with 50+ events, backup then restore)
  CHECK: NODE_PATH=$(npm root -g) node test_site.js https://ahead-of-the-game.netlify.app/
  EXPECT: SITE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=90c275a55e61ee7502b74be4ac73bc217c1037c6ce80e275ae3b90832d490697; exit=0; EXPECT=matched; output-sha256=972f3d48a5153c5034aa43673fdd4bcc411b61dc910d2cc83d351550cf89f82d; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=3cd71f048a61/16 entries
- [x] G9: (manual) Works offline after first visit (service worker)
  EVIDENCE: 2026-11-29 Playwright on the live site, offline reload showed 24 cards (OFFLINE_OK).

## 10-Product Focus System (Grace msg 960, 2026-12-01)
- [x] G10: Live site passes the focus test (10/10 spots filled, product page with results/ideas/scripts, promote refused when Proven is full, replace -> bench, promote after, saved after reload, backup holds products, no overflow at 400px, no page errors)
  CHECK: NODE_PATH=$(npm root -g) node test_focus.js https://ahead-of-the-game.netlify.app/
  EXPECT: FOCUS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=30ef18c9e8b96fc4a6ee2e4a3ab83b4f2f67e8cb4311f66213fd21f9569817c1; exit=0; EXPECT=matched; output-sha256=eea4d99914dd74c8b8f9012e858a4979ab2cc860913b7e52db99197277639134; output-bytes=21; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=02b2d49e9cbd/16 entries
- [x] G11: Countdown still passes on the live site after the change
  CHECK: NODE_PATH=$(npm root -g) node test_site.js https://ahead-of-the-game.netlify.app/
  EXPECT: SITE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=90c275a55e61ee7502b74be4ac73bc217c1037c6ce80e275ae3b90832d490697; exit=0; EXPECT=matched; output-sha256=3aa3c913674eeceb9cb298d804faa4c6ad1bfee49f49bc714217866541f5dbad; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=02b2d49e9cbd/16 entries

## 7 products + GMV (Grace msgs 1055-1056, 2026-12-05)
- [x] G12: Live site passes the updated focus test (7/7 spots 3/2/1/1, GMV in results and KPIs, old evergreen products move to Up next, over-capacity seasonal flagged)
  CHECK: NODE_PATH=$(npm root -g) node test_focus.js https://ahead-of-the-game.netlify.app/
  EXPECT: FOCUS_OK products=8
  EVIDENCE: automatic-evidence=v1; definition-sha256=0dfce8587f1042fa52752c99da66ba1449e01296354eeab46488a43019eeb72e; exit=0; EXPECT=matched; output-sha256=be8da2f54010b275e8da1b0ce5579e79219905406ab7fcf9a27605f5da975193; output-bytes=20; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=1b4246406d4e/16 entries

## Home Screen app saving (Grace msgs 1061-1062, 2026-12-05)
- [x] G13: On iPhone-size screens, work typed in one copy (Telegram/Safari page) moves into a separate empty copy (Home Screen app) with Copy/Paste my data, stays after reload, bad paste is refused without wiping data, save line shows the time
  CHECK: NODE_PATH=$(npm root -g) node test_move.js https://ahead-of-the-game.netlify.app/
  EXPECT: MOVE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=ccffe0f3a1b1c6fdcf4a59def50110ddab1d9e5a7f3ede75ca0cff48d9bb5f83; exit=0; EXPECT=matched; output-sha256=67d5afc17186fc2332a7f64030c345192ca0c24f1f162caa42b988e23dd593d3; output-bytes=21; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=b7725a035d97/16 entries
- [x] G14: Countdown test still passes live
  CHECK: NODE_PATH=$(npm root -g) node test_site.js https://ahead-of-the-game.netlify.app/
  EXPECT: SITE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=90c275a55e61ee7502b74be4ac73bc217c1037c6ce80e275ae3b90832d490697; exit=0; EXPECT=matched; output-sha256=029100ec71ad48c1056f63ae97c5626bdc5ebee464ed561630e82e13e8e15ed3; output-bytes=52; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=b7725a035d97/16 entries
- [x] G15: (manual) Real iPhone Home Screen app not tested here (no iPhone or Safari engine in the cloud; Chromium iPhone emulation only)
  EVIDENCE: 2026-12-05 said so to Ralph; Grace asked to try the steps.

## Load my data fix (Grace msg 1068, 2026-12-05)
- [x] G16: Live move test passes with the harder cases (no clipboard permission on the copy side, code shown to copy by hand, empty/bad/cut pastes give a message under the button, messy paste with extra words loads, Paste from clipboard fills the box, old compressed code still loads, kept after reload)
  CHECK: NODE_PATH=$(npm root -g) node test_move.js https://ahead-of-the-game.netlify.app/
  EXPECT: MOVE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=ccffe0f3a1b1c6fdcf4a59def50110ddab1d9e5a7f3ede75ca0cff48d9bb5f83; exit=0; EXPECT=matched; output-sha256=23492b564e964a0e5fd99a5d92b5822b5b155e65378d5f3bd2753ec0e25a23e5; output-bytes=21; shell=/bin/sh; cwd=/home/user/Mymobileworld/grace/seasonal-planner; path=25734b569ab8/16 entries
