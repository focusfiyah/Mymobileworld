#!/usr/bin/env bash
cd "$(dirname "$0")/.."
python3 -m pytest -q tests 2>&1 | tail -3
python3 -m pytest -q tests >/dev/null 2>&1 && echo TESTS_OK || echo TESTS_FAIL
