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

## One session per subject (Ralph 2026-12-04)
"Moving forward always create a new session so that it's not confusing and easy to find when needed", refined the same day: "only start a new session on laptop if it's a new subject. If it's a continuation of something we are doing it can stay in the same session." A NEW subject gets a new session on the laptop's bridge environment (create_session; environment = the DESKTOP-O3O9AFK bridge from list_environments; title = the subject; prompt = the LAPTOP CARD). The next step of the same subject (Then You Decide PART 8 clips after PART 7, a redo, a follow-up) goes to that subject's existing laptop session with send_message, even when idle; start a new one only if it is archived or unreachable. Cloud-to-laptop messages and new laptop sessions go through the Laptop hub (next section). First job: "Twin week 4 Flow clips (R4-R6)" session_01Y1Pt3pUbiokaEP6SvMoVpc (12 Flow clips via the Chrome extension).

## Laptop hub (Ralph 2026-12-06: "Yes, set up the hub session and save it")
Why: the trust that lets a cloud session message or create a session on the laptop is approved per CLOUD SESSION,
not per device. Tested 2026-12-06: the fresh session "Trusted device issue" was refused
(`elevated_session_untrusted_device`) although Ralph had approved another session on 2026-12-04. So every new job
session used to send him a new trust card.

Hub: cloud session **"Laptop hub"**, `session_01Y1Pt3spKDSd4NYSmETsEFk` (created 2026-12-06, repo Mymobileworld).
Ralph approves it ONCE; it is the only cloud session that talks to the laptop.

How a job session uses it:
1. Put the inputs in Drive `Laptop handoff/<job>/in` and write the LAPTOP CARD as usual (its "message the cloud
   session" line names the JOB session's ID, not the hub's).
2. `send_message` to the hub: `HUB: <subject> | from <job session_id> | new subject or continuation` + the card
   (or the follow-up note, or Ralph's OK for a paid laptop step word for word).
3. The hub finds the subject's laptop session (one per subject) or creates one on the DESKTOP-O3O9AFK bridge
   environment, passes the card, and answers with the laptop session's ID.
4. The laptop reports "LAPTOP DONE: <job>" straight to the job session (laptop-to-cloud messages need no hub).

Rules: never ask Ralph to approve trust for any other session; if the hub is archived or unreachable, create a new
hub, have him approve it once, and update this section and the CLAUDE.md rule. Never fire a scheduled task into the
hub (approved sessions refuse scheduled firings: the Zernio task broke that way on 2026-12-04). The hub never edits
cards, never spends, and holds a second Chrome job while one laptop session is using Chrome.

## The 4 steps
1. The cloud session puts the input files in `Laptop handoff/<job>/in` (Composio upload route, size checked) and
   gives Ralph a **LAPTOP CARD** (template below), on the review page and in the chat.
2. On the laptop Ralph opens a local session in the "AZ sessions" folder and pastes the card. It does the work and
   saves the results + HANDOFF.md in `Laptop handoff/<job>/out`.
3. When it finishes, the laptop session sends the cloud session `send_message` "laptop done: <one-line result>" itself (cloud session ID in the card). Ralph tapped Always allow for send_message once on the laptop. Only if that fails does he type **"laptop done"** in the cloud session (Ralph 2026-12-05, tapped "Yes, save it").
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
Make ONLY the files listed here: no extra clips or remakes, even of one that looks wrong (note it in HANDOFF.md). Hard cap: <N> credits.
Do not post anything or spend money. When done, message the cloud session yourself (send_message to <cloud session_id>, starting "LAPTOP DONE: <job>"); if that fails, tell Ralph: "type laptop done in the cloud session".
```

## Lessons
- 2026-12-05 Ralph: "you guys should be able to communicate with each other ... As long as you have my permission, you have my approval, you should be good to go." The cloud session relays his OK for a paid laptop step word for word, and the laptop session reports back with send_message. First test: Tiger Eye round 3.
- 2026-12-05 Tiger Eye: asked to remake A3, A5, B2 and B4, the laptop also remade B6 on its own (10 extra Flow credits). Every card now says "make ONLY the files listed" with a hard credit cap.
- 2026-12-04: Remote Control folder "AZ sessions" not_available to cloud sessions (two sessions). Retry after a
  Claude desktop app update; if it ever attaches, the cloud session can run Blender there directly and the card
  step is skipped.
- 2026-12-05 (TAAFT test): the laptop session has send_message and reported back itself; its first call waited on the laptop's permission prompt, so Ralph taps Always allow once. Two laptop sessions must not drive Chrome at the same time: hold one until the other is done.
