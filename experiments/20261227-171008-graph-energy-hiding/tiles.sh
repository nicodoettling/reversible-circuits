#!/bin/bash
set -euo pipefail
out=/tmp/srday
g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -Wall -Wextra -O3 fixed.cpp -o "$out/serial"
g++ -std=c++20 -D_GLIBCXX_ASSERTIONS -Wall -Wextra -O3 -fopenmp fixed.cpp -o "$out/tiled"
python3 -B tiles.py >tiles.jsonl
