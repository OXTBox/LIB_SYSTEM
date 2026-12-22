#!/bin/sh
# run_all_tests.sh - every test set at once, in parts (tg-02). Options: see run_all_tests.py (--only WORD, --no-mcp, --list).
exec python3 -I "$(dirname "$0")/run_all_tests.py" "$@"
