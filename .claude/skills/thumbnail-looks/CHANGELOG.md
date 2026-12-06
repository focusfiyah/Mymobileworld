# Changelog

- 2026-10-23: created from the "Pixar to Clawd" prompt pack Ralph shared ("YouTube is flagging AI content,
  especially the thumbnails looking the same"). looks.py with 9 bands, sameness check calibrated on the 22 old
  template thumbnails, text fit, bot-wall and cookie-box guards; first used on canva-craft, higgsfield-content-factory
  and higgsfield-3d-angles; wired into Dayone-ai produce.py (`look` block, `--thumb`).
- 2026-10-23 (Ralph: "use this not just for Day one but for others as well if needed"): renamed day-one-looks ->
  thumbnail-looks; spec files for any channel (own pool, ledger, mark); 9:16 covers (6 bands); safe zones (YouTube
  duration stamp, TikTok 3:4 grid crop and side rail) caught the D1 mark under the stamp on 6 bands, fixed and the
  three Day One thumbnails re-rendered; empty badge hides; photos default to centre focus; loupe capped at 1.2x.
- 2026-10-23 (Ralph: "Will use this skill when called for on anything outside Day One"): Day One always, other channels only on his call.
- 2026-10-23: scene template first used (Day One sting, Dayone-ai intro/); its note now points there.
- 2026-10-23: Ralph turned the board sting down ("they all look the same"); lesson in formula.md, template note updated.
- 2026-10-29: closest() compares scores only; a 0.0 tie with the (0.0, None) start crashed `render --band` (AI on Autopilot r03p cover).
- 2026-10-29: optional "ink" key in a spec/look block sets the dark background colour (ink bands could only be #141414, so a poster cover read 0.37 alike the last ink-topped cover; navy took it to 0.12).
- 2026-12-06: spec key `repeat_window` (default 5). Day One Shorts covers use 2: old Shorts have only 4 vertical bands (the paper ones match the old cream card frames), so 5 could never pass (Ralph: Shorts thumbnails all looked the same, fix it).
- 2026-12-06: repeat_window 0 now means no band rule (items[-0:] returned every look, blocking every band).
