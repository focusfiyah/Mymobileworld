# QC, Liapu House of Rameau V1 (2026-12-24), on cut/v1_music.mp4 and cut/v1_nomusic.mp4
| Check | Result |
|---|---|
| Size, length, audio | 1080x1920, 30 fps, 32.6 s, AAC stereo |
| Hook text | HOOK_OK: whole hook from frame 0, held 3.7 s, inside the safe zone |
| Words | faster-whisper: every word right on the music mix; on the no-music mix it heard "Grab a couple" as "I have a couple" (that line reads right in the raw take, the joined voice and the music mix) |
| Loudness | -14.4 LUFS both; peak -2.3 dB (music), -2.8 dB (no music) |
| Black or frozen frames | none found (music mix, same picture in both) |
| Cuts | first and last frame of the shots looked at (work/cuts.jpg); one soft tub shot swapped; no clip slowed |
| 2x look | pour, first frame, bottle in hand: no halo, smear or changed label; no label shown in the AI pour |
| AI clips | clip_check OK x3 (0.95, 0.96, 0.89) |
| Illustration tag | on both pipe shots, all the way through |
| Feet | none |
| earshot | 19 of 23, 0 critical. "Too many hits" = speech and water, skipped. Mono / thin low end = voice-led mix, skipped |
| Compare vs @getyourstephon_ 5.3M | qc/compare: winner 3 cuts in 55 s, first word at 2.7 s; ours 13 shots, voice from the first moment. No change needed |
| AI finish | on the AI clips only; real footage gets a light neutral lift |
| REMOVED.md | checked: no feet, no Grace voice, powder never shown as dirt, no captions, no price |
| Cost | $0.72 of the $0.99 lock |

## V2 (2026-12-24, after Ralph's note: no shaky or moving camera, faster cuts)
| Check | Result |
|---|---|
| Shots | 26 real (V1: 10) + the same 3 AI clips; real shots about 0.8-1.5 s |
| Camera movement, real shots (work/shake.py) | median 165 -> 11 px/s; share over 150 px/s 53% -> 4% (what is left is water and the hand) |
| Method | calmest window per slot + per-frame lock (stab.py), crop 1.0-1.4x (one shot 1.03 unlocked); slow push of 3-6% on the dry-tub and label shots |
| Reused footage | none |
| Audio | byte-identical to V1's music mix |
| Hook, loudness, black, frozen | HOOK_OK, -14.4 LUFS, none, none |

## FINAL (2026-12-24, cut/CURRENT.mp4: V2, no music, --final render)
| Check | Result |
|---|---|
| File | 1080x1920, 32.6 s, 57,334,653 bytes, Drive size equal |
| Hook, loudness, black, frozen | HOOK_OK, -14.4 LUFS, peak -2.8 dB, none, none |
| Words | faster-whisper: all ten lines match the script ("Grab a couple" included) |
| Frames | whole video looked at, 2 a second: no feet, tag on both pipe shots |
| earshot | 17 of 23. Critical "no music" = Ralph's choice (adds it in TikTok). Major "too many hits" = speech and water, skipped |
