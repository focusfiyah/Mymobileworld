#!/usr/bin/env bash
# Runs python with PolicyEngine available (sets up the venv first if needed).
VENV=${TAXBOT_VENV:-/tmp/claude-0/s/420752928824/scratchpad/pe/venv}
[ -x "$VENV/bin/python" ] || bash "$(dirname "$0")/setup_pe.sh" >/dev/null
exec "$VENV/bin/python" "$@"
