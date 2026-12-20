#!/bin/bash
set -euo pipefail
tmp=$(mktemp -d /tmp/validate-1218.XXXXXX)
python3 -B check.py > "$tmp/core"
python3 -B validate.py > "$tmp/extra"
cat "$tmp/core" "$tmp/extra" > results.jsonl
