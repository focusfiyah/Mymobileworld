# QC report template (save as ugc/<job>/qc_<version>.md; Ralph must never find the problem first)

Cut: ____  Date: ____  Checked on the FINAL file, frame by frame where hands or product cross the face.

| Check | Pass | Evidence |
|---|---|---|
| Real product identical in every shot (top, cap, label, color) | | frames |
| Product never cropped off or smeared | | |
| Drift strip (`grace/qc/strip.py`) looked at for every pasted/patched/tracked shot: attached, background moves with the camera, no smear/blocks/AI leftovers, no slide | | strip files |
| No shimmer/flicker (measured on final) | | number |
| Hands: from frame edge, whole wrists, no background through hands, `qc_hands.py` all frames | | |
| No forehead wrinkles / face artifacts | | |
| Same outfit and nails in every shot | | |
| People and room pass (Ralph 2026-11-14 audit: 3 flaws he caught himself): the SAME person in every shot (face, age, hair; never two different children), same skin tone in every shot (brown/light brown/dark brown for Grace + HofR), same room and background, no drifting marks, stamps or props, looked at on the frame sheet | | frame sheet |
| Sound check: earshot `es critique` on the final cut (loudness, sound on the cuts, too many/missing hits); each fix applied or skipped with a reason (Ralph 2026-11-14: every video, all jobs) | | critique.json |
| Every clip speed >= 1.0x (no stretch) | | min speed |
| Lips move whenever a face shows during VO | | |
| Real moving clips: no freezes, no Ken Burns on photos, no pictures Ralph didn't ask for | | |
| Audio: pauses trimmed, cuts on word timings, words/s in range | | |
| Caption/hook text from frame 0, readable | | |
| Banned phrases / price / client name absent (gate) | | |
| `REMOVED.md` checked: list every element in the cut against it and last round's notes | | elements |
| `tiktok.py compare` vs winner (gate `--stage cut`) | | file |
| Cost: running total vs quote | | $ vs $ |

Verdict: SEND / FIX FIRST (list). Free fixes before any reroll.

## Round 3 additions (2026-11-29, Creator Pathway round 2 pull; source `research/creator-pathway/ROUND3.md`)
Add rows: one clear focal point in frame 1; no glare; subject centered; background noise, corners and colour clash checked; our first frame next to the top video for this exact product (does ours look like it belongs?); movement completes across the cut (same object, same hand); close-up sharp; watched once "as a stranger"; sound check (earshot). Source: calls 11/18, 11/25 (production before script).
