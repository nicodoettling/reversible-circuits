# Reproduction commands

Run from the repository root with Python 3.12.3, no dependencies. Below `R`
is only an abbreviation for
`experiments/20261204-noisy-code-attack-pass/roles/search` in the displayed
shell commands. Every invoked script imports the frozen parent `core.py`.
Seeds and circuit hashes are repeated in each raw record.

```bash
R=experiments/20261204-noisy-code-attack-pass/roles/search
python3 -B "$R/search.py" --attack landscape --n 24 32 48 64 --seeds 17 29 43 --samples 8 > "$R/landscape_deep.jsonl"
python3 -B "$R/search.py" --attack landscape --n 24 32 48 64 --seeds 17 29 43 --samples 8 --mode identity > "$R/landscape_identity.jsonl"
python3 -B "$R/search.py" --attack greedy --n 24 32 48 64 --seeds 17 29 43 --samples 12 > "$R/greedy_deep.jsonl"
python3 -B "$R/search.py" --attack greedy --n 24 32 48 64 --seeds 17 29 43 --samples 12 --mode identity > "$R/greedy_identity.jsonl"
python3 -B "$R/search.py" --attack greedy --n 24 32 48 64 --seeds 17 29 43 --samples 12 --mode shallow > "$R/greedy_shallow.jsonl"
python3 -B "$R/search.py" --attack greedy --n 24 32 48 64 --seeds 17 29 43 --samples 12 --mode linear > "$R/greedy_linear.jsonl"
python3 -B "$R/search.py" --attack greedy --n 24 32 48 64 --seeds 17 29 43 --samples 12 --no-noise > "$R/greedy_noiseless.jsonl"
python3 -B "$R/search.py" --attack greedy --n 48 64 --seeds 71 89 101 --samples 128 > "$R/greedy_holdout.jsonl"

python3 -B "$R/error_search_visited_v1.py" --n 24 32 48 64 --seeds 17 29 43 --samples 12 > "$R/error_deep.jsonl"
python3 -B "$R/error_search_visited_v1.py" --n 24 32 48 64 --seeds 17 29 43 --samples 12 --mode identity > "$R/error_identity.jsonl"
python3 -B "$R/error_search.py" --n 24 32 48 64 --seeds 17 29 43 --samples 12 > "$R/error_deep_selected.jsonl"
python3 -B "$R/error_search.py" --n 24 32 48 64 --seeds 17 29 43 --samples 12 --mode identity > "$R/error_identity_selected.jsonl"
python3 -B "$R/error_search.py" --n 24 32 48 64 --seeds 17 29 43 --samples 12 --mode shallow > "$R/error_shallow_selected.jsonl"
python3 -B "$R/error_search.py" --n 24 32 48 64 --seeds 17 29 43 --samples 12 --mode linear > "$R/error_linear_selected.jsonl"
python3 -B "$R/error_search.py" --n 48 64 --seeds 71 89 101 --samples 128 > "$R/error_holdout.jsonl"

python3 -B "$R/constraint_search.py" --n 24 32 48 64 --seeds 17 29 --samples 2 --steps-factor 2 --restarts 2 --no-rounding > "$R/constraint_deep.jsonl"
python3 -B "$R/constraint_search.py" --n 24 32 48 64 --seeds 17 29 --samples 2 --steps-factor 2 --restarts 2 --mode shallow --no-rounding > "$R/constraint_shallow.jsonl"
python3 -B "$R/constraint_search.py" --n 24 32 48 64 --seeds 71 89 --samples 2 --steps-factor 2 --restarts 2 --initialization reverse > "$R/constraint_reverse_holdout.jsonl"
python3 -B "$R/constraint_search.py" --n 48 64 --seeds 71 --samples 2 --steps-factor 2 --restarts 2 > "$R/constraint_rounded_holdout.jsonl"
python3 -B "$R/constraint_search.py" --n 48 --seeds 43 --samples 2 --steps-factor 8 --restarts 2 --initialization reverse --randomness 0.05 > "$R/constraint_cold.jsonl"
python3 -B "$R/constraint_search.py" --n 48 --seeds 43 --samples 2 --steps-factor 8 --restarts 2 --initialization reverse --randomness 0.6 > "$R/constraint_hot.jsonl"
python3 -B "$R/constraint_search.py" --n 64 --seeds 149 --samples 1 --steps-factor 8 --restarts 2 --initialization reverse > "$R/constraint_long64.jsonl"

python3 -B "$R/anneal.py" --n 48 64 --seeds 137 149 --samples 32 --chains 8 --steps 256 > "$R/anneal_holdout.jsonl"
python3 -B "$R/error_gradient.py" > "$R/error_gradient.jsonl"
python3 -B "$R/error_gradient.py" --n 48 64 --seeds 151 163 179 --samples 512 > "$R/error_gradient_replication.jsonl"
python3 -B "$R/control_check.py" > "$R/inverse_controls.jsonl"
python3 -B "$R/summarize.py" > "$R/summary.jsonl"
```

The initial `error_*` exploratory runs used the original interpretation of
`recovered` as visited planted error; the archived v1 script retains it.
Later files and all main conclusions use the actually selected return value.
The v1 reproduction emits extra metadata explaining the same distinction.

The first constraint runs predated prefix rounding. The current script's
`--no-rounding` flag reproduces their substantive algorithm and results;
its extra rounding metadata and elapsed times may differ. The exact
executed original command omitted this flag because rounding did not yet
exist. Other command arguments are unchanged. Timings are never expected to
reproduce byte-for-byte, especially with concurrent workers.
