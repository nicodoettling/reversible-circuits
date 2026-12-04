# Formal local-rewrite assumption and twenty-minute attack pass

Date: 2026-12-04. **Verdict: the full growing-parameter assumption remains
unresolved, but the tested finite instances are easy for the developed
certificate-recovery algorithms. Do not recommend it as a security basis.**
The pair-only variant is refuted by a polynomial-time algorithm, and a
polynomial-time noisy decoder excludes a growing range below half corruption.

The substantive pass ran **12:50:32–13:10:33 UTC (1201 seconds)**, using the
coordinator and three workers for implementation, computation, analytic
falsification and independent checks. This is wall-clock audit time, not
twenty minutes of continuous CPU time or four independent security reviews.
Final synthesis and map maintenance follow that window. All computational
jobs are complete. No new external theorem or literature claim is used.

## 1. The frozen assumption and its one-way-function interpretation

The full definitions, verifier and reduction are in [formalization.md](formalization.md).
For n>=4 wires, use all distinct positive-control NOT/CNOT/Toffoli instructions,
uniform over individual gates, with d=(n^3-n^2+2n)/2. Set

    h=n^2, m=2h, T=m^2, t=floor(m/16).

Choose an iid uniform h-gate word C and start from the palindrome C C^-1.
Products act rightmost first. Take T steps of the exact half-lazy heat bath:
uniform feasible length in {2,3,4,5}, uniform nonwrapping window, uniform
same-product replacement. Publish the entire output word W.

The clean task is to find any palindrome and at most T legal local rewrites
ending at W. The noisy version replaces exactly t randomly marked gates
independently uniformly, allowing coincidences, and publishes Y. It accepts
any such endpoint W' with gate-Hamming distance d_H(W',Y)<=t. Neither task
requires the original seed, original history or original clean endpoint.
The candidate statement is negligible success for every classical PPT
algorithm, as a function of n. No secure parameter recommendation is implied
by freezing these schedules for falsification.

**Proved formalization:** each task is polynomial-time equivalent to inversion
of an explicit deterministic sampler map F_n on uniformly random fixed-length
tapes, up to negligible error. Its input specifies the seed and local draws
(plus noise); its output is the published word with a valid-output flag.
Rejection draws are capped at R=n+ceil(log_2 Q)+40 attempts, where
Q=h+4T+2t+1 bounds their count, giving abort probability at most 2^(-n-40).
Aborts have a distinct output tag. Every valid local history has a supported
tape encoding by enumerating the bounded-window fiber and encoding its rank.
Every distance-at-most-t noisy witness can mark additional agreeing positions
to reach exactly t marks. These facts give both directions of the equivalence.

This ties the proposed one-way function to our local moves. All clean outputs
evaluate to identity on every input; semantic output unpredictability is not
the proposed source of hardness. Equality of an old/new bounded block is
checkable on at most thirty involved wires. Exhaustive local enumeration is
polynomial in n with a large fixed exponent, so no arbitrary-circuit identity
oracle is hidden in the definition.

## 2. Clean finite recoveries

The implemented sampler uses a complete meet-in-the-middle join of length-two
and length-three word-product buckets. A uniform rank over the weighted
matching buckets samples each legal replacement exactly once. It implements
the specified full K, not a heuristic generation kernel. Random.Random seeds
are reproducibility devices for the finite experiment; ideal uniform tape
bits define the theoretical assumption, not the Python generator's state.

The recovery algorithm receives the public word and a separately seeded
search stream. It finds cancellable equal gates across commuting gates,
extracts their identity pairs while preserving total length, and introduces
same-product local changes when this reduction gets stuck. It restarts within
explicit iteration budgets. Every success supplies a complete legal path to
a palindrome, reversible to the required verifier witness.

| Wires n | Gates m | Allowed steps T | Distinct clean instances recovered |
|---:|---:|---:|---:|
| 4 | 32 | 1024 | 6/6 |
| 5 | 50 | 2500 | 18/18 |
| 6 | 72 | 5184 | 12/12 |
| 7 | 98 | 9604 | 3/3 |
| 8 | 128 | 16384 | 1/1 |

These are **40 distinct instances with eventual success**, not forty successes
under one preselected resource bound. Early budgets failed on some instances;
all failures and adaptive reruns remain in the raw data. Eighteen fresh n5/n6
instances succeeded under budgets chosen before those held-out batches.
The n8 extension used a fresh seed and a separately declared larger budget.
It found a 4390-step certificate in 6.69 seconds of search, after 132.53 seconds
of exact source sampling; those timings exclude core precomputation.

Pure commuting cancellation failed on all six initial n4 main samples, so
the successful algorithm needs the extra local equalities. A shorter T=m
control also defeated this particular router despite having a known short
generating witness. These negative results show the algorithm is incomplete.

The finite implementation stores full 2^n-point permutations. The clean
strategy has a polynomial-in-n implementation using bounded-support equality
and exhaustive constant-length fibers, but **no nonnegligible success theorem
for growing n is established**. Finite success through eight wires cannot
supply that missing asymptotic statement.

## 3. Noisy finite recoveries

A transported-error equation enumerates nearby identity endpoints using
hash joins for up to three corrected gates. Each candidate is passed to the
blind local router; semantic identity alone is never counted as a success.
The pipeline uses no original history, original fault positions or original
clean word to select its answer.

| n | m | T | Marked gates t | Distinct recoveries | Fresh held-out recoveries | Certificate length |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 32 | 1024 | 2 | 16/16 | 8/8 | 230–726 |
| 5 | 50 | 2500 | 3 | 16/16 | 8/8 | 575–938 |

Seventeen of the 32 accepted endpoints differ from the original clean word.
This confirms why any-witness recovery, rather than original-instance
recovery, is the appropriate metric. Initial routing budgets succeeded only
4/8 and 2/8; their failures and an intermediate failed n5 attempt are retained.

The endpoint stage costs O((md)^2 2^n) in the implemented representation and
only handles at most three corrections. The frozen t grows as n^2/8, so this
does **not** refute the asymptotic noisy candidate. A separate syntactic DP
failed at the main low noise rate in all 64 tested cases for each n, although
the endpoint-plus-routing pipeline succeeds at these finite sizes.

## 4. Proved failures of related variants

### Pair-only NCT rewrites are invertible

The [theory proof](roles/theory/proof.md) classifies every two-gate NCT fiber:
an identity product permits arbitrary doubled gates; a distinct commuting
pair permits its two orders; a noncommuting ordered pair is a singleton.
The proof uses changed output coordinates and uniqueness of algebraic normal
form. Thus pair-only generation from a palindrome stays in the class reduced
to empty by commuting swaps and equal-pair cancellation.

A terminating, confluent cancellation argument makes greedy reduction
complete on this class. It produces a fixed-length certificate using only
two-gate updates, of length at most h^2. The useful extraction step is

    (b,a,a) -> (b,b,b):

refresh the last pair, then regard the first two b's as the extracted identity
pair and the last b as the preserved residual gate. The pair's label may
change. Summing extraction and common-pair refresh costs gives h^2.
Consequently the pair-only clean assumption is **refuted for T>=h^2**, even
when its verifier also allows only pair updates. This is a polynomial-wire
algorithm and an asymptotic result.

The full kernel can leave that class: opposed CNOTs a,b satisfy aba=bab,
so the palindrome abaaba becomes bababa in one legal length-three update.
The latter is identity but has no commuting-cancellable pair. Thus the
pair-only proof cannot be imported into the full frozen candidate.

### Sufficiently high gate noise makes witnesses easy

The [noise proofs](roles/noise/proofs.md) give an O(m^3) dynamic program for
the closest freely cancelling word. Noncrossing perfect matchings encode
free cancellation; matching unequal observed symbols costs one substitution.
Every repaired word has an explicit local route of at most h^2 moves to a
palindrome. This algorithm requires no semantic evaluation.

First, literal palindrome repair succeeds with probability at least

    Pr[Bin(ceil(t/2),1/d) >= h-t].

In particular constant slack h-t=a gives success at least d^-a, when
t>=2a-1, excluding negligible-success hardness even strictly below h errors.

More strongly put q=ceil(sqrt d), b=floor(m/(12q)). If T>=h^2, t>=m/3 and
h-t<=b/4, the noncrossing DP succeeds with probability at least

    max(0, 1-2b exp(-q/4)-exp(-b/16)).

The proof finds cross-parity birthday collisions among freshly corrupted
symbols in disjoint blocks and completes them into noncrossing matchings.
It holds for every clean-word law. At m=2n^2, d=Theta(n^3), this excludes
t=h-c sqrt(n) for sufficiently small fixed positive c, with negligible
failure for large n. It does not reach the frozen low noise t=floor(m/16).

These are failures of explicit variants, not a claim that the full main
candidate has been asymptotically broken.

## 5. Independent checks and limitations

The coordinator read all final role reports/proofs and relevant implementations,
rederived the sampler-map equivalence, pair classification/confluence,
pair-only extraction and the noisy birthday bound. The latter was also
independently checked by the theory worker. Internal reviews are correlated;
there is no external or formal proof certification.

The coordinator's scalar checker uses direct bit-level evaluation independent
of the sampler's byte-permutation code. It inspected all 124 saved routing
and noisy-run records, verified all 97 successful certificates including
repeated/control runs, and the n8 generating history: **86,690 local moves**.
It exhaustively counted six small fiber models (270,928 words in total),
checking 334 selected complete endpoint fibers against the MITM counts.

Additional root checks cover all pair-chain reachable states in six small
cases (2624 total states), using the corrected pair-only implementation.
The sampler-encoding checks cover 32,896 supported finite draws, 100 histories,
1022 local fiber ranks and 660 exact-t marking encodings. These test reduction
components, not a complete large-parameter bit-level sampler implementation.

Worker checks include exhaustive commutation, confluence, local fibers,
noncrossing repair and noise-mask calculations. Raw failures are retained,
including an early route implementation error corrected before use. All 28
JSONL files parse (1210 records); 21 routing artifact hashes and all five
noise code pins reconcile. A root hash-audit type mismatch was corrected and
recorded; it was not an evidence mismatch.

Every reported successful answer is reviewable through its full saved
certificate. Broader attacks remain untested, and no small sample can certify
asymptotic security. The main empirical result argues against recommending
this candidate now. The concrete unresolved question is whether the recovery
algorithm, or a stronger bounded-rewriting method, has nonnegligible success
at growing n in polynomial wire time. Fast mixing and the older noisy-encoder
audit establish neither side of that question.

See [claim-ledger.md](claim-ledger.md), [run_manifest.json](run_manifest.json),
the three role reports, and [audit-results.json](audit-results.json).
