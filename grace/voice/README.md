# Grace's voice (ElevenLabs, Starter plan = instant clones only; professional clone not allowed, tested 2026-10-18)

**"Grace" `KI3g39BKXX7dow9OHoHI` is Grace's ONE voice** (account name "Grace cloned v5"; Ralph 2026-10-28: "The new Grace voice is
approved"; built from 6 of her own posted VOs, round 5 below; grace.json). It replaced `Rh3oAQMqRVf78UIVpBoQ` (round 4, now
"Grace cloned (old)" in the account, kept until Ralph says delete). Use it for every Grace voiceover and skit line.

**The sound Ralph approved is the power bank flashlight VO (2026-10-21); the Shnuggle next-bath VO the same day had an
echo.** Measured with `echo.py` (lower = drier): flashlight final 150 ms, Shnuggle final 171 ms (raw 200, after
`pace.py` 200, after `clean.py` 171). Same voice, same settings: the raw renders differ, and pace.py + clean.py did not
bring Shnuggle down to the flashlight's level. So:
1. Render: eleven_v4, stability 0.4, similarity 0.8, style 0, speed 1.0.
2. Tighten and pace the flashlight way (template `ugc/powerbank-flashlight/vo.py`): scribe_v2 word times, cut the
   pauses between words, then ffmpeg `atempo` up to 3.5 words/s (never above 1.25x) + `loudnorm=I=-16:TP=-1.5`.
3. **Echo gate before the VO goes in any cut:** `python3 grace/voice/echo.py FINAL.mp3` must read rt60_est_ms <= 150
   (the approved flashlight level). Above it: run `clean.py` (free, about 8 min) and measure again; still above, ask
   Ralph before a new render (ElevenLabs characters, quote them). Put the reading in the plan/QC report.
4. Then the usual STT stutter check (PLAYBOOK §6) and listen once on the review page.
`pace.py` and `clean.py` stay as tools, not as the default steps.

## How it was made (2026-10-20, three rounds)
- Round 1 (echo): a clone from 7 of her TikToks picked for low echo alone. Grace: "too American". Those clips turned out
  far from her natural voice (closeness 0.807 to Ralph's video vs 0.93+ for her best clips). Deleted.
- Round 2 (accent): Ralph sent a video of Grace talking in her Haitian accent (VID-20261019-WA0017.mp4, not committed).
  Her @shewiththeglow TikToks (display name GraceWithTheGlow; only posted before 2026-09-25, before any AI voice on her
  account) were ranked by resemblyzer closeness to that video; the 10 closest that were not echoey, plus the video,
  make 173 s of speech (accent_rank.json). Whisper language ID could not rank accent (P(en) ~0.999 everywhere).
  Tests: same clone on eleven_v4 (C) 0.835, on multilingual_v2 (E) 0.839; round-1 voice on v2 or with a "[Haitian
  accent]" tag did not move (0.761 / 0.749). Grace liked C's sound with E's pace.
- Round 3 (pace): `pace.py` retimes C for free; G (3.5 words/s, closeness 0.844) picked over F (E's 4.1).
- Round 4 (echo): Ralph heard an echo in G (fast decay 171 ms vs 100 for the round-1 voice). WPE dereverb changed nothing
  (the echo is in the clone's voice, not a room); resemble-enhance at temperature 0.1 brings it to 100-150 ms and keeps
  every word (`clean.py`). The meter cannot judge accent after cleaning, so that was by ear.
- Review page: https://claude.ai/artifact/ERywTwEf9dwoxqgtH8jqyH. Gates: GATES.md (`check.py`).
- Cost: about 920 ElevenLabs characters over the three rounds (test lines only; cloning is free).

## To rebuild it
Get a fresh video of Grace talking naturally (her accent), re-download her TikToks (`yt-dlp --impersonate chrome`, needs
`pip install curl_cffi`), rank them by closeness to that video, look at the frames (Grace on camera, no reposts), drop
echoey ones (`echo.py`), trim (silenceremove), clone, then A/B against the current voice on the review page before
swapping ids. Ask Ralph first; delete the old voice only on his OK.

## Retired (deleted from ElevenLabs 2026-10-20)
- Round-1 "Grace" `gjmt5xZqVE6mjSY4NfQM`: low echo but American-sounding.
- Grace C `P8OUGBCvq8OBS4xlb65A`: cloned from her Wag Bag takes; room echo and no accent.
- Grace B `bGrsdLmwBbYUgHRuMFOI`: 1-sample clone; Grace said it didn't sound like her.
- Old Seedance skit clone `3dmagVYZFvrGkBbWWmGC`: already gone from the account (API 400 on 2026-10-20).
Job notes that name these voices are history. `test_B.mp3` / `test_C.mp3` stay as the echo meter's control.

## Round 5: learn from the VOs Grace records herself (Ralph 2026-10-28)
Ralph: "She still does not like her voice clone. We need to keep improving it with the VOs that she does not
accepting the ones we provide to her." Grace keeps re-recording our scripts in her own voice (all 7 of her selling
videos), so those recordings are the best samples we have: her current voice, her phone, her pace, her accent.
1. For every Grace VO (her posted TikTok, or a file she sends): pull the audio (`tiktok.py video`), remove the music
   (`demucs --two-stems=vocals`, venv `/root/.demucs-venv`, `r5/sep.sh`), cut silence, check echo (`echo.py`), add it to
   `r5/samples.json` (source link, product, seconds, echo).
2. Rebuild the clone from her newest own VOs (instant clone, free), keep the current voice until Ralph picks.
3. A/B on the review page: the current voice vs the new one on the same line, next to Grace's own take of a line
   (ElevenLabs characters: ask Ralph with the count first).
4. Swap ids in grace.json + CLAUDE.md only on Ralph's OK; delete the old voice only on his OK.

### Round 5 test result (2026-10-28)
- Test clone "Grace v5 own VOs (test)" `KI3g39BKXX7dow9OHoHI` (`r5/v5.json`), built from 6 of her own posted VOs; her
  PRITECH Oct 23 take held out as the reference. One render of the PRITECH script, 494 characters.
- Closeness to her real take (resemblyzer, `r5/measure.py`): new 0.893, current clone 0.804 (V1 final). Echo 150 ms
  both (gate OK). Scores `r5/ab/scores.json`; review page https://claude.ai/artifact/8ffWs9JrDiC9Q5GS9GsZs3.
- 2026-10-28 APPROVED (Ralph: "The new Grace voice is approved"): grace.json now names `KI3g39BKXX7dow9OHoHI`, renamed
  "Grace cloned v5" in ElevenLabs; the old voice is "Grace cloned (old)" until Ralph says delete. Job vo.py files copied
  from older jobs hardcode the old id: read the id from grace/voice/grace.json instead.

## Before every take: VO word check (Ralph 2026-11-10)
`python3 tools/public_apis/lookup.py vo <script file> <job>/vo/vo_words.md` ($0) lists the brand and coined words the dictionary does not know; set how each is said (respell in the VO text or an ElevenLabs pronunciation) before the first take, so a mispronounced brand never costs a redo.

## Round 3 additions (2026-11-29, Creator Pathway round 2 pull; source `research/creator-pathway/ROUND3.md`)
Delivery note per script (course "Delivery" lesson, calls 11/11-11/25): pain lines a bit tired, intro calm; expert authority ends sentences down, lived pain is slower with small breaths; tone must match the words. Never speed up Grace's voice (members and coaches: a sped-up voice sounds like AI). Echo gate and voice id are unchanged.
