#!/usr/bin/env bash
# Installs PolicyEngine-US (AGPL-3.0, ~1 min) into tools/.venv for the cross-check and the NY return.
set -e
cd "$(dirname "$0")/.."
VENV=${TAXBOT_VENV:-/tmp/claude-0/s/420752928824/scratchpad/pe/venv}
if [ ! -x "$VENV/bin/python" ]; then python3 -m venv "$VENV"; "$VENV/bin/pip" install -q policyengine-us; fi
"$VENV/bin/python" -c "import importlib.metadata as m; print('PE_READY', m.version('policyengine-us'))"
