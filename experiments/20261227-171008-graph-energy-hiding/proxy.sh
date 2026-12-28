#!/bin/bash
set -euo pipefail
g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -Wall -Wextra -O3 fixed.cpp -o /tmp/srday/proxy
python3 -B proxy.py >proxy.jsonl
