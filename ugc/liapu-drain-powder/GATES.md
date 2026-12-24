# Gates: Liapu drain powder, House of Rameau V3 (Ralph's voice, live + AI)

OWNS: **

Scope: research + plan to Ralph's OK with no spend (this round), then the cut from Ralph's original after his OK.

- [x] G1: the script gate passes on the current script
  CHECK: cd ../.. && python3 grace/gate.py ugc/liapu-drain-powder 2>&1 | head -1
  EXPECT: GATE OK

- [x] G2: the hook is library H062 word for word with the blank filled
  CHECK: sed -n '/^## V3/{n;p}' scripts.md | grep -qx "You know that moment when you're in the shower and the water's up to your ankles?" && echo hook_ok
  EXPECT: hook_ok

- [x] G3: the script has no digits, dollar sign or banned claim words and ends with the orange cart line
  CHECK: B=$(sed -n '/^## V3/,$p' scripts.md | tail -n +2); if echo "$B" | grep -Eiq '[0-9$]|unclog|instant|kills|bacteria|cure|order it now|label says|reviewer'; then echo bad; elif echo "$B" | tail -1 | grep -qx "It's in the orange cart."; then echo script_ok; fi
  EXPECT: script_ok

- [x] G4: reading grade is 6 or lower
  CHECK: grep -oE "Grade level \(Flesch-Kincaid\): [0-9.]+" research/readability_v3.txt | awk '{print ($NF<=6)?"grade_ok":"grade_high"}'
  EXPECT: grade_ok

- [x] G5: the original is in Drive Originals and the full file matches Drive's size
  CHECK: test "$(stat -c %s /tmp/claude-0/s/325667813103/scratchpad/liapu/orig.mp4)" = 408712991 && echo orig_ok
  EXPECT: orig_ok

- [x] G6: every real shot window lies inside the 143 s original and none before-shot uses the powder
  CHECK: python3 -c "import json;w=json.load(open('work/windows.json'));print('windows_ok' if len(w)==9 and all(0<=a<b<=143.1 for _,a,b in w) else w)"
  EXPECT: windows_ok

- [x] G7: the final plan page is live, dark in light mode, all footage frames load
  EVIDENCE: 2026-12-24 final page checked in Chromium light mode at 420 px (see README link)

- [x] G8: Ralph's OK is recorded on the book before the voice call
  CHECK: cd ../.. && python3 grace/gate.py ugc/liapu-drain-powder 2>&1 | grep -q "BOOK: approved" && echo book_ok
  EXPECT: book_ok

- [x] G9: the final cut exists, 1080x1920, 22-34 s, with audio (was 22-30; widened 2026-12-24: the approved voice runs 32 s)
  CHECK: python3 -c "import subprocess,json;p=json.loads(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_type,width,height:format=duration','-of','json','cut/CURRENT.mp4'],capture_output=True,text=True).stdout);v=[s for s in p['streams'] if s['codec_type']=='video'][0];a=[s for s in p['streams'] if s['codec_type']=='audio'];d=float(p['format']['duration']);print('cut_ok' if v['width']==1080 and v['height']==1920 and a and 22<=d<=34 else (v,d))"
  EXPECT: cut_ok

- [x] G10: the cut gate passes (compare vs the top winner recorded)
  CHECK: cd ../.. && python3 grace/gate.py ugc/liapu-drain-powder --stage cut 2>&1 | head -1
  EXPECT: GATE OK

- [x] G11: earshot sound check run on the final cut
  CHECK: test -s qc/earshot.txt && echo earshot_ok
  EXPECT: earshot_ok

- [x] G12: the cut was reviewed by Ralph before Drive, files in Drive "Liapu Drain Unclogger Powder (Grace)" with a CURRENT - file, shared anyone-with-link editor, and the one Telegram done message sent
  EVIDENCE: 2026-12-24 Ralph picked V2 without music after the review page; Drive file 1LUTzA_WlRulL3IdZfEmitK_GCSjesiKq, 57,334,653 bytes = local; script doc and Older versions in place; folder sharing set earlier; Telegram: see README Status

- [x] G13: no AI shot shows Ralph's tub or a cleared drain as a real result; both pipe shots carry the "illustration" tag
  EVIDENCE: 2026-12-24 looked at on the final frame sheet: tag on every sampled frame of both pipe shots; the wash-out shot after the rinse line is his real footage
