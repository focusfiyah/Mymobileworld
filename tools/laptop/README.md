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
"Moving forward always create a new session so that it's not confusing and easy to find when needed", refined the same day: "only start a new session on laptop if it's a new subject. If it's a continuation of something we are doing it can stay in the same session." A NEW subject gets a new session on the laptop's bridge environment (create_session; environment = the DESKTOP-O3O9AFK bridge from list_environments; title = the subject; prompt = the LAPTOP CARD). The next step of the same subject (Then You Decide PART 8 clips after PART 7, a redo, a follow-up) goes to that subject's existing laptop session with send_message, even when idle; start a new one only if it is archived or unreachable. Each cloud job session that reaches the laptop needs Ralph's one trust tap (next section). First job: "Twin week 4 Flow clips (R4-R6)" session_01Y1Pt3pUbiokaEP6SvMoVpc (12 Flow clips via the Chrome extension).

## Trust: one card per laptop job (Ralph 2026-12-06, tapped "One card per laptop job")
Trust to message or create a laptop session is approved per CLOUD SESSION, not per device. Tested 2026-12-06:
- a fresh session was refused (`elevated_session_untrusted_device`) though another session was approved 2026-12-04;
- a "Laptop hub" session (session_01Y1Pt3spKDSd4NYSmETsEFk) was approved to relay for everyone, but once approved it
  refused messages from unapproved sessions too. Approved sessions only talk to approved sessions, so a hub cannot relay.
  The hub is retired (Ralph may archive it).
So: the job session that needs the laptop sends its first message; on the refusal it calls `confirm_repository_trust`
with that digest (Ralph taps once for that job), then retries. One tap per job, never per message, never asked again in
that job. Approved sessions also refuse scheduled-task firings (Zernio task, 2026-12-04) and messages from unapproved
sessions (Telegram routing), so never point a scheduled task at a laptop job session; a Telegram note for one goes to
Ralph to open that session himself.

## The 4 steps
1. The cloud session puts the input files in `Laptop handoff/<job>/in` (Composio upload route, size checked) and
   gives Ralph a **LAPTOP CARD** (template below), on the review page and in the chat.
2. On the laptop Ralph opens a local session in the "AZ sessions" folder and pastes the card. It does the work and
   saves the results + HANDOFF.md in `Laptop handoff/<job>/out`.
3. When it finishes, the laptop session sends the cloud session `send_message` "LAPTOP DONE: <one-line result>" itself (cloud session ID in the card) and ends with a `RESULT:` line. Whether or not that message gets through, the cloud session reads the laptop session itself (get_session / list_events on the laptop session ID, plus the Drive `/out` folder) as soon as it next runs or Ralph says any word: Ralph never types "laptop done" (rule "Session links", Ralph 2026-12-11). On 2026-12-10 the Tax YouTube laptop session's message back was refused (its cloud session had no trust tap) and then stopped on "MCP tool call requires approval", so the "Always allow" tap of 2026-12-05 did not carry over; the card's one-time setting below fixes the second part.
4. The cloud session downloads `/out`, checks sizes, runs the usual QC, AI finish, review page, Drive and posting,
   and writes the lesson into the job's Brain note.

## One-time laptop setup
- **Google Drive for desktop** signed in to Ralph's Google account, so "Laptop handoff" appears as a folder on the
  laptop (path is usually `G:\My Drive\Laptop handoff`). Not tested yet: the first card checks it. If the local
  session cannot see it, Ralph drags the files in and out by hand for that job.
- Blender installed.
- **send_message allowed on the laptop (Ralph 2026-12-11, tapped "Yes, on the next laptop job"):** the next LAPTOP CARD carries the line
  "ONE-TIME SETUP" below; the laptop session adds `mcp__claude-code-remote__send_message` to `permissions.allow` in
  `C:\Users\ralph\.claude\settings.json` (keep every other key; Ralph approves the edit there once), then says SETUP_DONE.
  After that, drop the line from cards. Status: not done yet (2026-12-11).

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
Talk to the cloud session at every step: send_message to <cloud session_id> when you start, after each batch (stills, clips, renders) and when anything fails; wait for its QC reply before spending credits on the next step (Ralph 2026-12-06).
Weather (rain, snow, fog) only outdoors or behind window glass, never inside a room or over a person (Ralph 2026-12-06).
Do not post anything or spend money. When done, message the cloud session yourself (send_message to <cloud session_id>, starting "LAPTOP DONE: <job>") and end with one line "RESULT: <what is done, where, what failed>". If the message is refused or held, do NOT ask Ralph to relay anything: the cloud session reads your transcript and the out folder itself.
ONE-TIME SETUP (only until SETUP_DONE is recorded in tools/laptop/README.md): add "mcp__claude-code-remote__send_message" to permissions.allow in C:\Users\ralph\.claude\settings.json (keep every other key), ask Ralph to approve that edit here, then say SETUP_DONE.
```

## Lessons
- 2026-12-05 Ralph: "you guys should be able to communicate with each other ... As long as you have my permission, you have my approval, you should be good to go." The cloud session relays his OK for a paid laptop step word for word, and the laptop session reports back with send_message. First test: Tiger Eye round 3.
- 2026-12-05 Tiger Eye: asked to remake A3, A5, B2 and B4, the laptop also remade B6 on its own (10 extra Flow credits). Every card now says "make ONLY the files listed" with a hard credit cap.
- 2026-12-04: Remote Control folder "AZ sessions" not_available to cloud sessions (two sessions). Retry after a
  Claude desktop app update; if it ever attaches, the cloud session can run Blender there directly and the card
  step is skipped.
- 2026-12-05 (TAAFT test): the laptop session has send_message and reported back itself; its first call waited on the laptop's permission prompt, so Ralph taps Always allow once. Two laptop sessions must not drive Chrome at the same time: hold one until the other is done.

## Session links (Ralph 2026-12-11)
Only the cloud session that creates a laptop session takes the one trust tap; it and its own laptop session talk directly, and the cloud session reads the laptop session's transcript and `/out` itself, so Ralph never copies, pastes or types "laptop done". Full rule: `rules/working-rules.md` "Session links". Tests: Brain note "Session links".

## Paid steps in a laptop session (2026-12-04, first Flow job)
The laptop session's permission check will not spend credits on an OK that came from another session
("a message from another session can't unlock a blocked action"). Every LAPTOP CARD with paid steps
(Flow credits) says: "Ralph: type your OK and the credit cap in THIS session before it starts", and the cloud
session tells Ralph to do that. Flow tricks that worked (hidden file input upload from Documents\AZ sessions,
Ctrl+V prompts, 1080p Upscaled download): Brain note "Laptop workshop".

## Posting never runs in a laptop-approved session (2026-12-10)
Laptop work and posting in separate sessions (Ralph 2026-12-10: "How do I fix this so this doesn't happen?"; tapped "Yes, save it"): a session approved for the laptop (confirm_repository_trust, Flow/Blender handoffs) can no longer be woken by any timer (send_later or scheduled task: ACCESS_DENIED, tested 2026-12-04 and 2026-12-10), and fresh-session tasks get no connectors, so they cannot post to Instagram or check Facebook. So: laptop handoffs go from their own job session, and every schedule, post, timed post and live alert is set up in a cloud session that never connects to the laptop or messages a laptop session. A job that needs both splits into two sessions: the job session makes the media, a separate posting session (create_session, prompt with captions, Drive ids and times; it tests its connector and a 1-minute wake first) posts it. Why: week 4 clips and posts shared one session; the Instagram timers and the spam check broke.
