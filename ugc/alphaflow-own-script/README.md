# AlphaFlow Chlorophyll: Grace's own script on camera (Shot Cam)

Status: 2026-12-31: first cut ready, waiting on Ralph. Two versions (with her opening text / no text) on https://claude.ai/artifact/G91cHR8vHfKh1ddHs9x4RR. $0. Next: Ralph's OK on one version, then Drive "Grace Tiktok assets / AlphaFlow Chlorophyll Capsules" as CURRENT, move the clip folder into its Originals, `store.py status ... done --url`.

Record: alpha-flow-chlorophyll-complex-4585-own. Originals (11, sizes checked): Shot Cam takes / AlphaFlow Chlorophyll Capsules / 2026-12-31 own script (1M7TXInrVCxbd9sgPOQqMHVjS4qTpJ7sh).
Rebuild: recut.py TAKES OUT, then the text overlay (classic_caption 64 px, y 400, 0-3.2 s) and a treble lift (+5 dB shelf at 3.2 kHz, loudnorm -14).
Flags, her words unchanged: "studied for its role in odor control" (evidence weak), "even more vitamins and minerals" (not on the listing), "still in stock" (check on posting day).

Lessons: the app turned "Text overlay: ..." and [HOOK] tags into spoken lines, so autocut dropped shot 1 (half her hook). Clean the lines to what she said first. autocut takes Whisper's first word time over the real sound: it clipped "chlor-" off "chlorophyllin". Measure the waveform.
