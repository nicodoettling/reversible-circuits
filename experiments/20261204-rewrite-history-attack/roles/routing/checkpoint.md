# Checkpoint: exact generation and finite attacks

At 12:55 UTC the exact full K sampler is implemented with complete length-2 /
length-3 meet-in-the-middle fibers. Validation passed 24,735 stored-word
products, exhaustive small-alphabet fiber counts, and source/reverse history
verification at n=1..4 and m=0,2,4,6,16. This is the actual half-lazy K,
not a substitute heuristic generator.

The first main n=4,m=32,T=1024 circuits (six seeds) all have blind accepted
paths to arbitrary palindromes: 247--304 moves, below T. Pure commutation
failed all six; focused exact-fiber perturbations plus commutation/cancellation
succeeded. Full circuits and certificates are in JSONL. The initial n=5 attack
budget shows successes and failures; an extended budget is recorded separately,
not substituted for failures. n=6 main schedules are running.

The attacker accepts only (core, public word, public T, independent seed),
never the planted seed/history. All proposed successes are replayed and checked.
Full-domain byte permutations limit this diagnostic implementation to small n;
no asymptotic attack is inferred from finite success. Positive and short-time
controls, further scaling and independent verification remain in progress.
