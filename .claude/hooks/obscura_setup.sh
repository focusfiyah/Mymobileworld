#!/usr/bin/env bash
# Installs the Obscura headless browser (github.com/h4ckf0r0day/obscura, Apache-2.0) at SessionStart.
# Pinned release + sha256, so a changed archive is refused. ~72 MB download, a few seconds. Reviewed 2026-11-29.
VER=v0.2.7
SHA=11b53d27cd743e00e196e216920e7f3f794cf378e3f1792b8d25d3beabaf9cad
BIN=/usr/local/bin
if command -v obscura >/dev/null 2>&1 && obscura --version 2>/dev/null | grep -q "${VER#v}"; then echo OBSCURA_OK; exit 0; fi
T=$(mktemp -d); cd "$T" || exit 0
curl -fsSL -o o.tgz "https://github.com/h4ckf0r0day/obscura/releases/download/$VER/obscura-x86_64-linux.tar.gz" || { echo OBSCURA_DOWNLOAD_FAILED; exit 0; }
echo "$SHA  o.tgz" | sha256sum -c - >/dev/null 2>&1 || { echo OBSCURA_SHA_MISMATCH; exit 0; }
tar xzf o.tgz && install -m755 obscura obscura-worker "$BIN"/ 2>/dev/null || install -m755 obscura obscura-worker "$HOME/.local/bin"/
obscura --version >/dev/null 2>&1 && echo OBSCURA_OK || echo OBSCURA_FAILED
rm -rf "$T"
