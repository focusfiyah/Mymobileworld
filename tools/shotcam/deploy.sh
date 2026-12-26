#!/bin/bash
# Publish the Shot Cam app (page + API) to https://shotcam-azariah.netlify.app
# Site 3ef9e069-06a1-4ff2-ad8b-507f57399e81 on the FIRST Netlify account (team focusfiyah). The proxy injects the key.
# Each publish costs 15 of the account's 300 monthly credits, so publish only when the app itself changes:
# shot lists, scripts and status go through store.py (free, no publish). Log each publish in tools/websites/README.md.
# deploy.sh --draft: a private preview address for 0 credits; run check_live.py <that address> on it before the real publish.
# Batch app changes into one publish, and tell Ralph the count it prints (Ralph 2026-12-26).
set -e
cd "$(dirname "$0")"
curl -sS https://api.netlify.com/api/v1/accounts | grep -q '"slug":"focusfiyah"' || { echo "WRONG_ACCOUNT: not connected to focusfiyah"; exit 1; }
case " $* " in *" --dry "*|*" --draft "*) ;; *) python3 ../websites/credits.py --before ;; esac
[ -d node_modules/@netlify/zip-it-and-ship-it ] || npm i --silent
node deploy.mjs "$@"
