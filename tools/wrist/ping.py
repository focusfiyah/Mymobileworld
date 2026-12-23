#!/usr/bin/env python3
"""Relay a SHORT note to Ralph's Azariah Wrist watch (private Cloudflare relay downlink).

Usage:  python3 tools/wrist/ping.py "note text (<=180 chars)" ["Title"]
Prints WRIST_OK on success, WRIST_FAIL <reason> otherwise (exit 1).

Standing rule (Ralph 2026-12-23): every session relays quick notes meant for Ralph on the
go (a done/confirmation, a heads-up, a reminder, a value he asked to check, a "needs your
eyes" flag) to his wrist, IN ADDITION to the chat reply and the phone push -- never instead.
Keep it one or two short sentences; the watch caps title+body at 196 bytes. Not for long
write-ups or routine progress.

Token: resolved from env AZ_WRIST_RELAY_TOKEN; otherwise the proxy injects the Authorization
header for host az-wrist-relay.life22watch.workers.dev (saved once via request_credential),
and the placeholder below is replaced. The token is NEVER committed to git.
"""
import os, sys, urllib.request, urllib.error

BASE  = os.environ.get("AZ_WRIST_RELAY_BASE", "https://az-wrist-relay.life22watch.workers.dev")
TOKEN = os.environ.get("AZ_WRIST_RELAY_TOKEN", "")   # empty -> rely on proxy injection
TOPIC = "az-wrist-dl"                                  # Azariah -> wrist

def main():
    if len(sys.argv) < 2 or not sys.argv[1].strip():
        print("usage: ping.py \"note\" [title]"); sys.exit(2)
    msg   = sys.argv[1].strip()[:180]
    title = (sys.argv[2].strip() if len(sys.argv) > 2 else "Azariah")[:40]
    req = urllib.request.Request(BASE + "/pub?topic=" + TOPIC,
                                 data=msg.encode("utf-8"), method="POST")
    req.add_header("Title", title)
    req.add_header("Authorization", "Bearer " + (TOKEN or "proxy-will-replace"))
    req.add_header("User-Agent", "AzariahWrist/1.0")   # Cloudflare 403s the default Python UA
    req.add_header("Content-Type", "text/plain; charset=utf-8")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            if r.status == 200:
                print("WRIST_OK"); return
            print("WRIST_FAIL http", r.status); sys.exit(1)
    except urllib.error.HTTPError as e:
        hint = " (no relay token on this environment yet)" if e.code == 401 else ""
        print("WRIST_FAIL http", e.code, hint); sys.exit(1)
    except Exception as e:
        print("WRIST_FAIL", e); sys.exit(1)

if __name__ == "__main__":
    main()
