# Decoder audit: semantic meet-in-the-middle repairs

Date: 2026-12-05. **Verdict: inconclusive for the asymptotic assumption; keep
the attack as a concrete small-instance baseline.** It recovered 11/11 sampled
codewords at the frozen n=4 and n=5 schedules. These have only two or three
errors and therefore lie in an already-known polynomially searchable boundary
regime. They do not refute hardness when t=Theta(n^2).

## Frozen model and interface

Use the exact definition from
`experiments/20261204-computational-local-mixing/report.md`: n>=4, distinct
positive-control NCT alphabet of size d=(n^3-n^2+2n)/2, h=n^2, m=2h,
T=m^2, t=floor(m/16). Products act rightmost first. The public program has
half-lazy steps, uniform r in {2,3,4,5}, a uniform nonwrapping window and a
uniform b-bit offset, b=n+ceil(log2 T)+ceil(log2(d^5))+40. Each local update
cyclically shifts lexicographic fiber rank. The source C is uniform over
S_n^h. Corrupt exactly t distinct coordinates, with independently uniform
replacement gates; replacement may coincide. Attacker receives full (R,Y).

All instances here use that frozen offset width, not the older 128-bit
diagnostic shortcut. The clean conditional law is uniform over Code_R; no
global identity-fiber uniformity is asserted.

## Proved attack identity

Let Y=(y_0,...,y_(m-1)), P=product(Y), and A_i=y_0...y_(i-1). Replacing y_i
by g defines the conjugated defect

    D_i(g)=A_i g y_i A_i^-1.

For ordered distinct positions i_1<...<i_s, the corrected product is exactly

    D_(i_1)(g_1) ... D_(i_s)(g_s) P.

Proof: expand the conjugated factors. Adjacent A_i^-1 A_j telescope to the
original intervening subword; y_i^2=id removes each replaced symbol.
Consequently identity repairs satisfy the ordered product equation

    D_(i_1)(g_1) ... D_(i_s)(g_s)=P^-1.

For two substitutions, index the Q=m(d-1) one-position defects and query
D_i=P^-1 D_j^-1, retaining i<j. For three substitutions query
D_i=P^-1 D_k^-1 D_j^-1 while iterating j<k, retaining i<j. Check zero- and
one-substitution cases as well, because replacement noise can coincide.

Each identity repair W is only a *candidate*. The decisive code check is
B=Phi_R^-1(W), accepting precisely when B is a palindrome. An accepted
half C' is then re-encoded and its actual residual dist_H(Phi_R(C'C'^-1),Y)
is measured. Any qualifying codeword counts, including one different from
the planted C. In these runs every recovered word happened to be the original.

With explicit 2^n permutation tables, candidate-key generation costs O(Q 2^n)
for the two-error case and O(Q^2 2^n) for the three-error case, plus validation
of hash matches. The Q^2 factor uses a one-versus-two split, not exhaustive
Q^3 triples. A general split gives roughly (md)^ceil(t/2) semantic keys,
plus collisions and validation; this remains exponential at frozen growing t.

There is a compact-circuit fingerprint implementation route: evaluate each
defect word and P^-1 D_j^-1 (or the three-error analogue) on a public set of
probe inputs, index matching tuples, and perform the exact public inverse
palindrome check on every match. Genuine semantic matches never disappear.
False matches can increase work but cannot create accepted invalid witnesses.
No separation bound for short probe sets is claimed; in the worst case this
falls back to polynomial-size exhaustive candidate search for fixed t. The
implemented version uses full tables for clean, unambiguous finite checks.

## Empirical results

| n | m | T | nominal t | seeds | successful witnesses | identity candidates before acceptance | attack seconds |
|---|---:|---:|---:|---:|---:|---:|---:|
| 4 | 32 | 1024 | 2 | 3 | 3/3 | 1--2 | 0.012--0.082 |
| 5 | 50 | 2500 | 3 | 8 | 8/8 | 1--4 | 0.036--6.45 |

The n=5 seed 6121 had two actual substitutions. All other n=5 instances
had three. These times exclude source generation and preliminary inverse
diagnostics. The complete per-instance times are retained in the raw files.
No search reached the 5,000 semantic-candidate budget. Seed sets are
2317,4049,6121 for both dimensions, and held-out 7919,10103,12203,14207,16301
for n=5. The held-out group was run without additional random-repair probes.

The direct inverse-palindrome mismatch objective did not supply a useful
greedy signal in the initial six instances. Its scores were 14--16 of 16 at
n=4 and 23--25 of 25 at n=5. Actual one-error removals did not reliably lower
the score; wrong random changes sometimes lowered it further. For example,
n=5 seed 4049 had baseline 25, true single-error removals 25,23,23, while
one unrelated coordinate/gate change scored 22. At n=5 seed 6121 one true
error removal worsened the score from 23 to 25. This rejects the proposed
monotonicity heuristic on those finite samples. It does not rule out more
sophisticated local search, message passing or different objectives.

## Reproducibility and independent check

Source commit b96b214f636af3e865bf3eb3bbf44859205d1a13; Python 3.12.3,
standard library only. Exact commands:

```
python3 experiments/20261205-public-rewrite-code-attack/roles/decoder/attack.py --n 4 --seeds 2317 4049 6121 --diagnostics 8 --output results-n4.jsonl
python3 experiments/20261205-public-rewrite-code-attack/roles/decoder/attack.py --n 5 --seeds 2317 4049 6121 --diagnostics 8 --output results-n5.jsonl
python3 experiments/20261205-public-rewrite-code-attack/roles/decoder/attack.py --n 5 --seeds 7919 10103 12203 14207 16301 --diagnostics 0 --output results-n5-heldout.jsonl
python3 experiments/20261205-public-rewrite-code-attack/roles/decoder/audit.py
```

Raw JSONL retains the full public program, source, clean/noisy words, marked
coordinates, actual error count, returned witness, diagnostics and timings.
`audit.py` regenerates every R from its recorded seed, re-encodes every source
and returned witness, checks residual <=t, and independently evaluates clean
and recovered circuits by direct integer-bit gate application on every n-bit
input. This independent semantic evaluation does not call Core.evaluate.
`audit-results.json` records its verdict.

## Dependency and claim ledger

| claim | status | assumptions | evidence | action |
|---|---|---|---|---|
| Ordered semantic defect-product equation | proved | involutory gates, rightmost-first convention | telescoping argument above | keep |
| Two-/three-error semantic candidate search is complete without budget cap | proved | exact key equality, all ordered positions inspected | equation and attack loops | keep finite baseline |
| Every returned witness belongs to the specified public code and has residual <=t | directly verified | exact fiber backend | re-encoding plus independent audit | retain |
| Recovery in all 11 frozen small instances | empirical | the recorded seeds and small n | raw JSONL | no asymptotic inference |
| True coordinate repair monotonically reduces inverse-palindrome mismatch | refuted | proposed score | explicit saved counterexamples | reject heuristic |
| Growing-noise instance decoding is polynomial-time | unresolved | t=Theta(n^2), compact input | no algorithm supplied | do not claim |
| Frozen computational indistinguishability is secure | unresolved | full public (R,Y) | this role supplies no positive security evidence | defer broader attacks |

The baseline LPN analogy is compatible with easy fixed-error examples: ordinary
noisy linear-code problems also permit polynomial exhaustive decoding when the
number of errors is fixed. Finite decoder success is therefore useful for
testing witnesses and implementation, but is not a reason to reject the
growing-noise conjecture on its own.
