#!/bin/bash
set -euo pipefail
for c in "$@"; do
  python3 -B thermometer.py "$c" 112 128 144 168 196 232 272 312 >"level$c.jsonl"
  python3 -B readwork.py "level$c.jsonl" >"readout$c.jsonl"
done
