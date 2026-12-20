#!/bin/bash
set -euo pipefail
g++ -std=c++20 -O3 -march=native census.cpp -o /tmp/fourcensus1218
/tmp/fourcensus1218 > census.jsonl
g++ -std=c++20 -O3 -march=native audit.cpp -o /tmp/fouraudit1218
/tmp/fouraudit1218 > audit.jsonl
