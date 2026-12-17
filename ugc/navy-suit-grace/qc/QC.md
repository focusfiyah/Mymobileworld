# QC, navy suit Grace V1 (2026-12-17)
| Check | Result |
|---|---|
| Size / length / audio | 1080x1920, 25 fps, 20.48 s, AAC stereo |
| No face anywhere | tools/chin.py on all 512 frames: 23 flagged, every one looked at (work/final_hits.png): hands or jacket fabric, 0 faces. Crops checked the same way before the cut (16 flagged, all hands). Top edges at 2x: collar, tie and lapels only, no beard |
| 2x edges + first second | qc/z2x.png: hands grip the button, no halo, outline or smear after ai_finish; bicubic scaling used (lanczos rang on the source edges) |
| Frozen / black frames | freezedetect 0.4 s and blackdetect: 0 |
| Words (STT stutter check) | faster-whisper on the voice track: every word of the script, only "two" heard as "too" (same sound) -> qc/words.txt |
| Voice echo gate | grace/voice/echo.py rt60_est_ms 150 (gate <= 150) PASS |
| Loudness | ebur128 integrated about -15 LUFS, true peak -1.3 dB (earshot reads -12.1 LUFS on its meter; both in the web range) |
| earshot (es critique) | "close", 19 of 23 in range, 0 critical. [major] too many salient hits: SKIPPED, these are Grace's speech syllables measured against music-only launch films. [minor] mono: FIXED, the mix is stereo now (side -34.7 dB; the music sits low under a centred voice). [minor] thin bottom, harsh 1-4 kHz: SKIPPED, both come from the voice band; an EQ cut would dull Grace's voice |
| Coach compare vs the 1.1M "how i would dress my husband" | qc/compare/compare.md: winner 36.4 cuts/10 s (music-beat edit, no voice), ours 3.4 -> FIXED to 4.4 by a second angle on the two longest lines (shot 5 at "and", shot 7 at "It's"); every window still inside its clip |
| Same person, room, outfit | the same suit, hands and skin tone in every shot; rooms are the twin's three (hallway, rooftop dinner, street) by design |
| REMOVED.md | S6 not used; no face, beard or chin; no sizes, price or sale; no text, captions or cards; Cat Walk not used; cut lines not spoken: all hold |
| Text in the video | none (build_cut.py draws no text) |
| AI finish | ai_finish.sh last on both versions (grain 6, sharpen 0.6, saturation 0.92) |
| Different from the twin | order, chest-down framing, grade (brightness +0.03, contrast 1.04, 7000 K), music (Mixkit 872 "Gimme that Groove!"), voice, script |

## V2 (2026-12-17, after Grace's colour note)
| Check | Result |
|---|---|
| S4 gone | not in shots_v2.json; 7b second angle is S1 5.1-6.52 |
| No face | 471 frames scanned, 18 flagged, all hands or fabric (work/v2_hits.png) |
| Colours | every shot: black jacket, navy peak lapels, navy vest and trousers |
| Words | all of the V2 script, "two" heard as "too" |
| Splice at 8.57 s | 12 ms fades; largest jump near it 0.37 (inside "Now") vs 0.73 elsewhere in speech: no click |
| Frozen/black | 0 |
| Loudness | -14.5 LUFS, peak -1.4 dB |
