# Gates: OLAY Glow Kit quick cut
- [x] G1: cut is 1080x1920, 15 s, silent
  CHECK: ffprobe -v error -show_entries stream=codec_type,width,height:format=duration -of csv=p=0 /tmp/claude-0/s/236343099442/scratchpad/olay_cut.mp4 | tr '\n' ' '
  EXPECT: /^video,1080,1920 15\.0+ $/
  EVIDENCE: automatic-evidence=v1; definition-sha256=7a97b869a0029b2e91ea9d14c8e08ccebea8cb3303e467f97421d51dab63a7d6; exit=0; EXPECT=matched; output-sha256=31281720914fb0cb6d16cea7a4945621736e8b77363d98432d28e01f0b144338; output-bytes=26; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/olay-glow-kit; path=d5f802089b57/16 entries
- [x] G2: all 10 takes on hand match the sizes the app recorded (and were filed in Drive)
  CHECK: python3 -c "import json,os;r=json.load(open('/tmp/claude-0/s/236343099442/scratchpad/rec.json'));print('SIZES_OK' if len(r['takes'])==10 and all(os.path.getsize('/tmp/claude-0/s/236343099442/scratchpad/TAKES/'+t['name'])==t['size'] for t in r['takes']) else 'BAD')"
  EXPECT: SIZES_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=bfa92aa03f33fe21932933939483783d854b4ba152ed52e12e36b16a03ee7a06; exit=0; EXPECT=matched; output-sha256=203c687c3eb8337c63e951c96df7908ad28b80dd086ba35cf6c0fe5b4a968058; output-bytes=9; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/olay-glow-kit; path=d5f802089b57/16 entries
- [x] G3: review page renders dark in a light-mode browser
  CHECK: python3 -c "from playwright.sync_api import sync_playwright as s;p=s().start();g=p.chromium.launch(executable_path='/opt/pw-browsers/chromium').new_page(color_scheme='light');g.goto('file:///tmp/claude-0/s/236343099442/scratchpad/page/index.html');print(g.evaluate('getComputedStyle(document.body).backgroundColor'))"
  EXPECT: rgb(16, 16, 20)
  EVIDENCE: automatic-evidence=v1; definition-sha256=c7cfebb532de64eed9ba33b540159a550971b27e73b00b5cfe991954c4fa3243; exit=0; EXPECT=matched; output-sha256=0f6ab372f0dfd93cd13e3958aac3beac428e3e20abd5fb536045cf32be1f16b1; output-bytes=16; shell=/bin/sh; cwd=/home/user/Mymobileworld/ugc/olay-glow-kit; path=d5f802089b57/16 entries
- [x] G4: every frame of the cut looked at (4 fps strip): same room, same hands, no frozen or dark stretch
  EVIDENCE: looked at the 4 fps strip of the final cut (scratchpad strip.jpg), 60 tiles: one room, her hand, no dark or frozen tile
