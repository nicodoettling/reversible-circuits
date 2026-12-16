# How small can the window be?

**Verdict — promote the three scoped results for mathematical review.**
Single-session proof work, pending independent review. The
[proof in Section 24](../../papers/transposition_identity_samplers/sections/marked_windows.tex)
and [compiled paper, pp. 83–91](../../papers/transposition_identity_samplers/main.pdf#page=83)
give the full arguments. The [claim ledger](claim-ledger.md) records
the dependencies. The [manifest](run_manifest.md) gives the checks.

For N>=3 take the full uniform law on words of m transpositions of
[N] with prescribed product g, acting rightmost first. Hold with
probability 1/2. Otherwise choose a uniform nonwrapping window of a
specified width w and draw uniformly from that window's length and
ordered product fiber. Each conditional law is a heat bath, giving
reversibility. The results include pairs, max(2,ceil(log2 N)), and
every other width from two to m. They also include the original
uniform choice of feasible widths from {3,4,5}. Put d=binom(N,2).

| Scope | Result | First remaining question |
|---|---|---|
| Every feasible endpoint and every starting word | At m>=C N^(3/2) sqrt(log N), gap >= c/(m^11 d^14). Pairs gain another factor m. | Can exceptional words reach a marked record with low congestion at m of order N log N? |
| Every feasible endpoint, individual starts counted under uniform law | At m>=C N log(N/epsilon), all but an epsilon fraction are within epsilon TV after O(m^17 d^14 (m log d + log(1/epsilon))) updates, 0<epsilon<=1/2. | Worst case at that same scale |
| Identity for all lengths | A budget depending only on N must be at least Omega(N^(2/3)(log N)^(4/3)). At the specified sparse lengths, changing even delta m slots for a sufficiently small fixed delta is exponentially slow. | Reduce the O(N log N) all-length upper bound or raise the lower bound |

The threshold for worst-case pair mixing improves by order
sqrt(N)/(log N)^(3/2) over Section 21. Keep the previous rates in
their ranges. These are polynomial counts of updates in explicit N,m.
Pairs and logarithmic windows are implementable in expected polynomial
bit time by direct enumeration for pairs and Section 5 for short
blocks. The proof uses auxiliary kernels for comparison only.
The old overlapping-block result has a much faster update count
and can refresh the entire word at short lengths. These new bounds
do not establish its update count with small windows.

## Audit

1. **Supply.** In the weighted graph, summing over distinct pairs
   of neighbors before squaring avoids subtracting a crude O(N^3)
   error from the fourth trace. Rechecked Lemma 21.3 under the weaker
   density premise. The rank bound sums over all candidate residual
   positions incident to the common vertex, and the partner of the
   new first gate is unique in the enlarged first list. The most
   expensive requirement is q t of order N log N with q=k/N^2.
   No use of the later constant-branch passage is necessary.
2. **Transfer.** Conditional on a complete record, an independent
   tape has a uniform endpoint before the count test. This cancels
   the cost of releasing the first marked block. Holding masks on
   either side of a splice refer to distinct indices. The two
   decodings have the same public evolution, so mixing their symbols
   is valid. Full saturation of a single group replaces all-deck
   synchronization by independent placements. The latter remains
   obstructed by Proposition 21.7.
3. **Exceptional starts.** A comparison only between good inputs
   controls the good-good variance sum. Complete the other terms by
   adding an auxiliary uniform proposal accepted when either endpoint
   is exceptional. One-step average TV error is at most half the
   exceptional mass. Its accumulation over the full polynomial time
   is absorbed in the length constant. This does not yield a worst-case
   spectral gap at the base length. The paragraph following Theorem 24.3
   proves that full conductance is within a polynomial factor of
   minimum escape over nonempty subsets of the explicit exceptional
   set. Apply the good-pair variance inequality to an indicator and
   bound stationary flow into the good part by its mass.
4. **Linear budget obstruction.** The connected moment estimate after
   (SC.2) retains the fourth power of the support fraction for each
   genus increment. The maximum in (MW.9) saves four logarithmic
   factors. Inside the cap, control the total half-length in all
   components larger than a doubled edge by an exponential moment.
   Bounding only the largest old component loses the linear budget.
   At the balanced crossing N changes by one while the cap stays fixed.
   The separate specified-length construction gives a worst-case
   lower bound for each sufficiently large N. Neither argument rules
   out a direct sampler.

## Falsification checks

The test programs use deterministic exact arithmetic. Only the earlier
supply script uses fixed pseudo-random examples in addition to exact
enumeration. No spectra or simulations are extrapolated.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Half-lazy pair and fixed-width baths including logarithmic | Full uniform product fiber | yes | yes by a square refresh inside the window | [counts](counts.json) checks full point masses on S3,m4 and S4,m4,6, covering every word statistic | promote at stated scope |
| Marked path comparison | Auxiliary paths on the same fiber | yes | allowed | [route tests](results.jsonl), [transfer counts](transfer.json) | promote comparison |
| Universal logarithmic-budget claim | All even lengths | stationarity assumed | even arbitrary component changes within budget allowed | (MW.7–9), connected counts checked through S7 and 24 gates | reject |

The nontrivial identity cases have 27, 120 and 3936 words and 4, 13
and 17 labeled profiles. The full-support minimal cases S3,m4 and
S4,m6 have 24 and 2880 connected words. Odd identity length is
infeasible, m=0 and feasible N=2 are singletons and m=2 refreshes a
doubled edge on the active pair step. K345 has no m=2 window.
The route tests cover all four-symbol complete records through S4
and prescribed nonidentity products. Physical slots at an aligned
index needed widths up to nine. The tests verify equal products and
lengths at those rewrites. Bounded simulation by pair moves uses the
proved all-endpoint connectivity lemma. These small cases do not
meet the asymptotic preparation hypothesis.

**Decision.** Continue local-chain work on the base-length preparation.
First seek either a proof of polynomial escape from exceptional words
or a counterexample to that escape. The priority for human review is
the transfer density (MW.6) and its use for mixed decodings.
