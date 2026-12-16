# Claim ledger

The statements marked proved have single-session mathematical arguments.
Independent checks refer to separate counting methods, small exhaustive
enumerations and derivations. No separate referee or formal proof is claimed.

claim | status | assumptions | evidence/artifact | independent check | action
---|---|---|---|---|---
The global proposal is a state-independent exact refresh on success | proved | valid even-length ordered identity words, the stated dyadic rank policy | Section 26 (LR.2)-(LR.5), refresh.py, connected.py | exhaust small labeled fibers, tree and support ranks, exact local reverse probabilities | promote
Exact polynomial expected time for fixed lengths below any constant c strictly below c_* at scale N^(2/3)(log N)^(4/3) | proved | explicit degree and length, unbounded fair randomness for repetition | Theorem 26.1, (LR.4)-(LR.8) | switching on invalid descriptions, monotonic upper envelope, entropy maximization via derivative and grid | promote separately from archived candidate
Leading threshold for occurrence of a macroscopic component | proved | positive finite limiting ratio away from b_*, fixed sufficiently small cap fraction | Theorem 26.2 | half-word spanning-tree lower bound and independent upper via code, keep exact (2k)!/(4^k k!) | promote
Polynomial mixing of this same global code above that constant and at balance | refuted | sequences of fixed positive ratio b<b_*, or the balanced family of Theorem 24.4 | (LR.9), cap crossing argument | common conjugation of the early tail at every prefix of all connected S3 length four and S4 length six words | reject
The finite support improvement is useful at N=100,m=48 | proved for these integers | optional cutoff L squared, L=7 | results.jsonl capacity rows | independent exact counts and code sizes, separate dyadic normalization | keep as finite data
A bounded mean-length sampler and walk for every nonnegative rational mean | proved | maximum entropy on the specified interval or nearest even lengths, expected bit costs | Theorem 26.3, (LR.10)-(LR.14) | compare DYZ to labeled walks through degree eight, bracket rational and algebraic roots, independent spectral check | promote with full statement of length bias
The bounded law efficiently yields the fixed intermediate length by conditioning | refuted for rejection | prescribed r strictly between S and B | (LR.12) | log-convex interpolation at both endpoints | reject
The uncapped Gibbs law can be sampled exactly | proved | linear cost in a rare long output times a polynomial, including the empty word | Proposition 26.4, unbounded.py | extrapolate moments beyond interpolation degree, test mean coins | keep separately
A polynomial mean prevents almost all uncapped draws from being empty | refuted | maximum entropy on all finite identity words | (LR.15) | first two spectral moments and explicit tail mixture | reject
Logarithmic work per step | proved in stated models | in-place local steps and thinning for expected work, or two buffers and a phase for sparse worst-case microsteps | Section 26 final subsection | probability of executing the refresh, phase hitting-time recurrence and two-cycle overwrite | keep separate from edit count
Global rapid mixing at every prescribed length with polynomial work | unresolved | unmodified fixed-length target and unrestricted jumps | Section 26 first missing connected sampler | balanced obstruction applies to this proposal only | keep open
Mean absolute deviation is o(mu) at the balanced scale | proved | default bounded law, mu asymptotic to c_* N^(2/3) (log N)^(4/3), adjacent lengths if mu<=S | Theorem 26.3 discussion and computed S in (LR.10) | first failure bracket from both sides of Theorems 26.1 and 26.2, twice the mean lower deviation | promote for the relaxed target
Jump setup and per-attempt CPU costs | empirical | reference Python, three seeds on the recorded machine | timing.py and timing.jsonl | checked every successful word and compared hit rates to exact ratios | keep as finite data
