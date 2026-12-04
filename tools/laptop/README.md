# Laptop workshop: phone runs it, laptop builds it, Drive carries it

Ralph 2026-12-04 (tapped "Yes, save it"): "whatever we can't do on the mobile, we do on the laptop, and then the
laptop's gonna hand off to the mobile so that we can continue."

Why: a cloud session cannot reach his laptop. Remote Control lists DESKTOP-O3O9AFK / "AZ sessions" but the laptop
does not offer it to cloud sessions (tested 2026-12-04 in two sessions, reason not_available). So the laptop gets
one task at a time through Drive, and the cloud stays home for every workflow, skill, key and the brain.

Drive folder "Laptop handoff": https://drive.google.com/drive/folders/1SjtwipPwzhL-7LTTPO1InPFdMuLVoEdV
Drive folder id: 1SjtwipPwzhL-7LTTPO1InPFdMuLVoEdV

## Who does what
- **Cloud (phone, or claude.ai/code on the laptop) = home.** Every job starts and ends here: plan, script, VO,
  AI clips, QC, AI finish, review page, Drive, brain, posting. All rules and gates apply here.
- **Laptop local session = workshop.** Only what the cloud cannot do: Blender, heavy renders, desktop apps.
  It has no repos, keys or hooks, so it never makes paid calls and never posts.
- **Drive = bridge.** One subfolder per job: `Laptop handoff/<job>/in` (files for the laptop) and `/out` (results).

## One new session per job (Ralph 2026-12-04)
"Moving forward always create a new session so that it's not confusing and easy to find when needed." The cloud session starts a NEW session on the laptop's bridge environment for each job (create_session; environment = the DESKTOP-O3O9AFK bridge from list_environments; title = the job; prompt = the LAPTOP CARD). Never send a new job into an existing laptop session. A cloud-to-laptop message needed Ralph's one-time trust OK (given 2026-12-04). First job: "Twin week 4 Flow clips (R4-R6)" session_01Y1Pt3pUbiokaEP6SvMoVpc (12 Flow clips via the Chrome extension).

## The 4 steps
1. The cloud session puts the input files in `Laptop handoff/<job>/in` (Composio upload route, size checked) and
   gives Ralph a **LAPTOP CARD** (template below), on the review page and in the chat.
2. On the laptop Ralph opens a local session in the "AZ sessions" folder and pastes the card. It does the work and
   saves the results + HANDOFF.md in `Laptop handoff/<job>/out`.
3. On the phone, in the same cloud session, Ralph types **"laptop done"**.
4. The cloud session downloads `/out`, checks sizes, runs the usual QC, AI finish, review page, Drive and posting,
   and writes the lesson into the job's Brain note.

## One-time laptop setup
- **Google Drive for desktop** signed in to Ralph's Google account, so "Laptop handoff" appears as a folder on the
  laptop (path is usually `G:\My Drive\Laptop handoff`). Not tested yet: the first card checks it. If the local
  session cannot see it, Ralph drags the files in and out by hand for that job.
- Blender installed. Nothing else.

## LAPTOP CARD template
```
LAPTOP CARD: <job> (<date>)
Goal: <one line, e.g. Blender pass on the 4 You Decide clips: camera move + light, same length>
Inputs: G:\My Drive\Laptop handoff\<job>\in\ (<list of files>)
Do: <numbered steps; exact Blender settings when we know them>
Keep: 1080x1920, 30 fps, same length and audio as the input, no text, no logos added.
Save to: G:\My Drive\Laptop handoff\<job>\out\  (one file per input, same names + _blender)
Then write HANDOFF.md in that out folder: what you did, every setting and script, anything that failed.
Do not post anything or spend money. When done, tell Ralph: "type laptop done in the cloud session".
```

## Lessons
- 2026-12-04: Remote Control folder "AZ sessions" not_available to cloud sessions (two sessions). Retry after a
  Claude desktop app update; if it ever attaches, the cloud session can run Blender there directly and the card
  step is skipped.

## Paid steps in a laptop session (2026-12-04, first Flow job)
The laptop session's permission check will not spend credits on an OK that came from another session
("a message from another session can't unlock a blocked action"). Every LAPTOP CARD with paid steps
(Flow credits) says: "Ralph: type your OK and the credit cap in THIS session before it starts", and the cloud
session tells Ralph to do that. Flow tricks that worked (hidden file input upload from Documents\AZ sessions,
Ctrl+V prompts, 1080p Upscaled download): Brain note "Laptop workshop".
