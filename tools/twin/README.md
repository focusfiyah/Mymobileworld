# AI twin checks (rule map)

Audit 2026-12-06 (Ralph: "if these things are not locked in, how are we going to be able to talk to people and show them
what we're doing"; tapped "Yes, audit + lock all"). The rules themselves live in Mymobileworld CLAUDE.md ("Ralph's own look
in AI", "AI twin videos of Ralph"). This page says which check holds each one.

Run, in the job folder:
- `python3 ../../tools/twin/twin_check.py prompts kit/kit.json` before any prompt goes to Flow/TAAFT (the kit)
- `python3 ../../tools/twin/twin_check.py clips clips/*.mkv` on the clips as they come back (after brightening)
- `python3 ../../tools/twin/twin_check.py cut cuts/A.mp4 --hook x,y,w,h [--white] --critique work/critique_A.json [--script lines.txt --own]`
  before a cut goes on a review page. TWIN_OK or it does not go out (fix first, rule "Flagged = fixed").
- Setup (new container): `python3 tools/twin/face_match.py --setup` (opencv + two pinned models) and the two reference
  photos from Drive "Ralph AI Assets" into /root/.cache/face/ref (glasses01.jpg = Glasses 01, face01.jpg = Face 01).
- Tests: `python3 grace/tests/test_twin_lock.py`.

| Rule | Held by | Kind |
|---|---|---|
| Face lock sentence in every twin prompt, any tool | prompt_check `twin_errors` (refuses paid calls), twin_check prompts | lint |
| Face actually matches Ralph in each clip and the cut | `face_match.py` (YuNet + SFace vs his real photos, median >= 0.40) | measured |
| Athletic build, flat stomach, fit chest in the prompt | `twin_errors` + "athletic" in twin_check prompts | lint |
| No jewelry, rings, watch | `twin_errors` | lint |
| US accent line in Flow prompts | `twin_errors` | lint |
| US accent in what we hear | `ralph/twin-shorts/accent_check.py` via twin_check cut | measured |
| TAAFT: spoken line last, nothing after it | `twin_errors` | lint |
| Spoken keywords lowercase (Veo spells capitals) | twin_check prompts | lint |
| Quick, upbeat pace asked in Flow prompts | twin_check prompts | lint |
| No pause over 0.3 s inside the talk | twin_check cut (silencedetect) | measured |
| TAAFT clips brightened (bright, not dark) | twin_check clips/cut (mean luma >= 95) | measured |
| Hook whole from frame 0, 2 s, safe zone | `tools/hookcheck/hook_check.py` via twin_check cut | measured |
| Earshot sound check on the final cut | twin_check cut (critique file newer than the cut) | measured |
| Ending: follow first, then comment (Ralph's own account) | `ralph/content-batch/checks.py scripts`, twin_check `--own` | lint |
| No spoken "link in bio" | twin_check cut `--script` | lint |
| Different camera angle per shot | `checks.py kits` (weekly batch kits with an `angle` field) | lint, batch only |
| Bald, rimless glasses, beard as the reference sheet (grey at the chin kept) | prompt text (batch.py HEAD + FACE_LOCK); face check catches a different face, not a beard colour | eye QC |
| Room matches the line; brand text removed from rooms | eye QC on the frame sheet | eye QC |
| Ralph's voice via speech-to-speech in his clone | job voice script (sts.py / voice.py) | by the tool |
| 1.1x speed-up after pause trim | job cut script / pace.py | by the tool |
| AI finish last | job cut script (ai_finish.sh) | by the tool |

Calibration (2026-12-06, Sleep Earbuds): Ralph's 7 good clips scored 0.49-0.76; 14 Pexels photos of other bald, bearded
men (some with glasses) scored 0.24 or less; TAAFT A1, which looked "looser" to the eye, scored 0.23-0.25 and is flagged.
The face check cannot see beard colour, build or glasses: those stay an eye check at 2x on the frame sheet.
