# Gates: Thirrsty app ad, plan stage (no spend)

OWNS: ugc/thirrsty-app-ad/**

Scope: Ralph sees one plan page for a 31 s lifestyle ad for the Thirrsty app with a visual hook, script, shots, real versus AI, one total cost and the inputs needed. Nothing is generated or paid at this stage.

- [x] G1: The plan page has every section Ralph needs
  CHECK: node -e "const t=require('fs').readFileSync('plan.html','utf8');const need=['Voiceover script','Shot list','Real app screens','TOTAL:','What I need from you','Quality checks','Rules I am following','The visual hook'];const miss=need.filter(n=>!t.includes(n));console.log(miss.length?'MISSING '+miss.join(','):'PLAN_SECTIONS_OK')"
  EXPECT: PLAN_SECTIONS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=e4ea049a09ec77af1d94265915c34b8c59fe493903cecc68ce408f1c7ca771c4; exit=0; EXPECT=matched; output-sha256=a15f67214e09cc1ad4ad678fe7deb535cb39eda2fd0ce6748a07b6c44464587e; output-bytes=17; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/thirrsty-app-ad; path=a3c3bd4731a4/16 entries

- [x] G2: Every shot row says how it is made and what is said
  CHECK: node -e "const t=require('fs').readFileSync('plan.html','utf8');const rows=(t.match(/class=\"card shot\"/g)||[]).length;const how=(t.match(/data-how=\"(AI|REAL|MIX)\"/g)||[]).length;const say=(t.match(/class=\"say\"/g)||[]).length;console.log(rows>=9&&rows===how&&rows===say?'SHOTS_OK '+rows:'SHOTS_BAD '+rows+' '+how+' '+say)"
  EXPECT: SHOTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=0c622e4de6f51567af6b605c5d7ccccbc4f12037e7b11aad13fb90cab92c0cd1; exit=0; EXPECT=matched; output-sha256=38e58e5c0d24192ecebfd2ad9a6a7daa8d14a4241805e414a314daad628adeba; output-bytes=12; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/thirrsty-app-ad; path=a3c3bd4731a4/16 entries

- [x] G3: No money spent on this job (month total still the start figure)
  CHECK: python3 grace/spend.py
  EXPECT: TOTAL $0.92 of cap
  CWD: ../..
  EVIDENCE: automatic-evidence=v1; definition-sha256=20f800b600d8785d5e832f44b94f07a5a0c5d88de8856aa136c98da829fd4512; exit=0; EXPECT=matched; output-sha256=fdfffe8b0e733861e05401040c47f147fa6178fcc0242c49feb6a98293d52b12; output-bytes=176; shell=/bin/sh; cwd=/home/user/Mymobileworld; path=a3c3bd4731a4/16 entries

- [x] G4: Script claims point to thirrsty.com copy and the app features
  CHECK: node -e "const t=require('fs').readFileSync('plan.html','utf8');console.log(/partner venues/.test(t)&&/Go Live/.test(t)&&/thirrsty\.com/.test(t)?'CLAIMS_SOURCED':'CLAIMS_UNSOURCED')"
  EXPECT: CLAIMS_SOURCED
  EVIDENCE: automatic-evidence=v1; definition-sha256=4132967623066b38ccd9699143f9ba4cc90e997b9bd57b2d7cb183fe6c3d1487; exit=0; EXPECT=matched; output-sha256=b66e6e560ae8295d12e6e793265d5e284dbf98e9a5b1e8687df8d4b34fb7455e; output-bytes=15; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/thirrsty-app-ad; path=a3c3bd4731a4/16 entries

- [x] G5: Plan is published as a private page and the link is sent to Ralph
  EVIDENCE: plan page https://claude.ai/artifact/JxCB9Lk4Ha1pwCymRJHr2E created 2026-12-24, link sent to Ralph in chat

## Cut stage (cut 1, $0)

- [x] C1: Cut is 1080x1920, 30 to 35 s, stereo
  CHECK: ffprobe -v error -show_entries stream=width,height,channels:format=duration -of csv=p=0 review/thirrsty_v1.mp4 | tr '\n' ' ' | grep -Eq '1080,1920 2 3[0-4]\.' && echo FORMAT_OK
  EXPECT: FORMAT_OK
  EVIDENCE: run by hand 2026-12-25 on the final file: FORMAT_OK
- [x] C2: No frozen or black stretch
  CHECK: ffmpeg -nostdin -hide_banner -i review/thirrsty_v1.mp4 -vf "freezedetect=n=-50dB:d=0.5,blackdetect=d=0.1:pix_th=0.05" -an -f null - 2>&1 | grep -Eq "freeze_|black_start" && echo BAD || echo MOTION_OK
  EXPECT: MOTION_OK
  EVIDENCE: run by hand 2026-12-25 on the final file: MOTION_OK
- [x] C3: Loudness is close to -14 LUFS
  CHECK: ffmpeg -nostdin -hide_banner -i review/thirrsty_v1.mp4 -af ebur128 -f null - 2>&1 | grep -E "^ +I:" | grep -Eq -- "-1[34]\." && echo LOUD_OK
  EXPECT: LOUD_OK
  EVIDENCE: run by hand 2026-12-25 on the final file: -14.0 LUFS measured
- [x] C4: QR on screen opens thirrsty.com, not a user account
  CHECK: ~/.cv/bin/python -c "import cv2;v=cv2.VideoCapture('review/thirrsty_v1.mp4');v.set(1,570);r={cv2.QRCodeDetector().detectAndDecode(v.read()[1])[0] for _ in range(55)}-{''};print('QR_OK' if r=={'https://thirrsty.com'} else r)"
  EXPECT: QR_OK
  EVIDENCE: run by hand 2026-12-25 on the final file: QR_OK, 55 frames read
- [x] C5: Hook seen frame by frame (15 fps strip), edges at full size, whole cut on a frame sheet; earshot run
  EVIDENCE: 2026-12-25: thumb passes in front of the screen, no halo; spinner and blank app frames found and replaced; earshot 20 of 23 in range, 0 critical, 1 major (many hits = the house beat, kept)
- [x] C7: Cut 2 (sharper) and the 57 s version: format, motion, loudness, QR
  EVIDENCE: 2026-12-25: long 1080x1920 57.00 s, -14.1 LUFS, peak -1.4, no freeze or black (a 0.23 s black at 8.9 s was found and fixed), QR only https://thirrsty.com; cut 2 33.53 s, -14.0 LUFS, no freeze or black
- [x] C8: Long version words, hook and frames checked
  EVIDENCE: 2026-12-25: whisper hears all 13 lines; hook strip at 10 fps clean, frame sheet of the whole cut seen; location popup, stray frames and logo spinner replaced; earshot 20 of 23, 0 critical, 1 major (house beat, kept)
- [x] C6: Ralph OKs the cuts, then Drive upload, media pack, brain session log
  EVIDENCE: 2026-12-25: "Approved"; both videos in Drive, sha256 equal to local; 8 media parts recorded; brain log written
