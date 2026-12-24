# Gates: navy suit, Grace version (faceless re-edit)

OWNS: **

Scope: a Grace TikTok version of the suit video, re-edited from the twin footage, faceless, Grace VO, plan first, then cut after Ralph's OK.

- [x] G1: the script gate passes on the current script
  CHECK: cd ../.. && python3 grace/gate.py ugc/navy-suit-grace 2>&1 | head -1
  EXPECT: GATE OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=cbadac049cf87ac153fdd407344da701a43868e0d65d55d6c35b75e296b5d0f4; exit=0; EXPECT=matched; output-sha256=b4f6bb2295b31bed47ca6d21ff0ffa944ba3155c4d38827b2a8a3393e3c25609; output-bytes=8; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G2: the hook is library H077 word for word with only the blank filled
  CHECK: head -n "$(grep -n '^## V1' scripts.md | cut -d: -f1)" scripts.md >/dev/null; sed -n '/^## V1/{n;p}' scripts.md | grep -qx "Maybe the problem is not your husband." && echo hook_ok
  EXPECT: hook_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=ec26a472c63ada6cf5da5a244d94bd05a0c8c02f1911d868b753c768dec7c45f; exit=0; EXPECT=matched; output-sha256=df05c0bf9a48a2b300115947f96442646312645687685878ce44cd0ca10aba9f; output-bytes=8; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G3: the script has no digits, dollar sign or size words and ends with the orange cart line
  CHECK: B=$(sed -n '/^## V1/,$p' scripts.md | tail -n +2); if echo "$B" | grep -Eiq '[0-9$]|size|small|large|xl'; then echo bad; elif echo "$B" | tail -1 | grep -qx "It's in the orange cart."; then echo script_ok; fi
  EXPECT: script_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=c864bcc43cde2b618a932bc7a4a8d62c734f727de0ad2b034c2c687cea70c8c8; exit=0; EXPECT=matched; output-sha256=3f832700e4827b48b24a4ca9e7e3acdd50f4f4549f7dfa58946e9724bbd5a108; output-bytes=10; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G4: every crop has no detected face in its first second and the crop list has all five shots
  CHECK: test "$(ls crops/S[1-5].mp4 | wc -l)" -eq 5 && python3 -c "import json,sys;bad=[k for k in 'S1 S2 S3 S4 S5'.split() if any(o['chin'] and o['t']<1 and o['chin']<400 for o in json.load(open(f'work/{k}_crop_chin.json'))['frames'])];print('crops_ok' if not bad else bad)"
  EXPECT: crops_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=7e00a8c77967499d6f065fa227186d155ec3462644c6a4ca40e2b3777874cf1c; exit=0; EXPECT=matched; output-sha256=8842bd1a63f199b367d592dd372e39d6ad0d58e8d28239f834afd7e00d61865c; output-bytes=9; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G5: the plan page is published, dark in light mode, with the crop storyboard, script and gate result
  EVIDENCE: 2026-12-17 https://claude.ai/artifact/PSxXhCB4qdekHcgRFWjCa1 v1; Playwright light mode 420px: body rgb(18,20,22), scrollWidth 420; 8 storyboard stills + silent preview, script, gate table

- [x] G6: Ralph's OK is recorded on the book before the voice call
  CHECK: cd ../.. && python3 grace/gate.py ugc/navy-suit-grace 2>&1 | grep -q "BOOK: approved" && echo book_ok
  EXPECT: book_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=48ce7453b845d7d7e0c85cf9a948583f41230b8c42a35db8fa1a8759b2b57a51; exit=0; EXPECT=matched; output-sha256=a47e7f8530c11e82733648849ccb7fa293db9857b54456fa7d51ec0210db8e9e; output-bytes=8; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G7: the final cut exists, 1080x1920, 15-25 s, with audio
  CHECK: python3 -c "import subprocess,json;p=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height:format=duration','-of','json','cut/CURRENT.mp4'],capture_output=True,text=True).stdout);v=[s for s in p['streams'] if s['codec_type']=='video'][0];a=[s for s in p['streams'] if s['codec_type']=='audio'];d=float(p['format']['duration']);print('cut_ok' if v['width']==1080 and v['height']==1920 and a and 15<=d<=25 else (v,d))"
  EXPECT: cut_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=cce7fc0afc6dd9f4d6e5e7720257ed20db34553426ee8f412a2d1ff497dc6fec; exit=0; EXPECT=matched; output-sha256=7e85402983dab18ccd4ec8ec57bb61444ec082603f17a6722030e84cd845013f; output-bytes=7; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G8: no face anywhere in the final cut (detector scan + every flagged frame looked at)
  EVIDENCE: 2026-12-17 tools/chin.py on all 512 frames of cut/CURRENT.mp4 (stereo rebuild): 23 flagged, each looked at in work/final_hits.png: hands or jacket fabric; real faces = 0

- [x] G9: the cut gate passes (compare vs the top winner recorded)
  CHECK: cd ../.. && python3 grace/gate.py ugc/navy-suit-grace --stage cut 2>&1 | head -1
  EXPECT: GATE OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=f3edd8fa40732824b0408e11719640e6153c419077d7c34dbe43b6930c5a141e; exit=0; EXPECT=matched; output-sha256=b4f6bb2295b31bed47ca6d21ff0ffa944ba3155c4d38827b2a8a3393e3c25609; output-bytes=8; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G10: earshot sound check run on the final cut
  CHECK: test -s qc/earshot.txt && echo earshot_ok
  EXPECT: earshot_ok
  EVIDENCE: automatic-evidence=v1; definition-sha256=e169afbdb239e74fbdd970b9067da8716c84b105d4edb004729902265edf4ef9; exit=0; EXPECT=matched; output-sha256=13528e9183a569008bbaafe15eb02bf4a6dedebb6b348a9a19598a7bc6025790; output-bytes=11; shell=/bin/sh; cwd=/home/user/mymobileworld/ugc/navy-suit-grace; path=333525b3d983/16 entries

- [x] G11: files in Drive "Grace Tiktok assets/Men's Navy 3-Piece Suit (Grace)" with a CURRENT - file, shared anyone-with-link editor
  EVIDENCE: 2026-12-17 folder 1K89eB4B72roy7AY3yqV6fGA2ret5fO0T; "CURRENT - Navy suit V1 (no music).mp4" 1df15y_8tkOzYS2F_BSv3PQOfz1nwkjr8 77,883,687 bytes = local; "CURRENT - Navy suit V1 (music).mp4" 1TtqA-RvKCNEm7P-09XDg4VDQHrYvurol 77,902,279 bytes = local; get_file_permissions: anyoneWithLink writer
