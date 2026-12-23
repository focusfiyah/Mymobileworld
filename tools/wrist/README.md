# Wrist relay — quick notes to Ralph's Azariah Wrist watch

`ping.py "note" ["Title"]` POSTs a short note to Ralph's private Cloudflare relay downlink
(`az-wrist-dl`); the watch app (auto-relay ON) shows and speaks it. Prints `WRIST_OK`.

**Standing rule (Ralph 2026-12-23, "relay quick notes to my wrist by default ... all sessions
moving forward"):** every session relays SHORT notes meant for Ralph on the go — a done/✅
confirmation, a quick heads-up, a reminder, a value he asked to check, a "needs your eyes"
flag — to his wrist, IN ADDITION to the chat reply and the phone push, never instead. Keep it
one or two short sentences (watch caps title+body at 196 bytes; the tool trims to 180). NOT for
long write-ups, routine progress, or anything that only belongs in the chat. Ralph will say
when to stop.

**Token:** never in git. Resolved from env `AZ_WRIST_RELAY_TOKEN`, else the proxy injects the
`Authorization` header for host `az-wrist-relay.life22watch.workers.dev` (saved once via
request_credential). A session that has the watch project can also export the token from its
source. If neither is set, the tool prints `WRIST_FAIL http 401` and the session skips the
relay (best-effort) — the chat reply and phone push still go out.

Relay details and the watch app: Brain note "Watch bridge (Azariah Wrist)".
