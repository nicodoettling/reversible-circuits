# Explicit slow band and fast-route audit

**Classification: obstruction-progress. Decision: continue-local-chain in
regimes outside the newly proved slow band.** The user stopping condition
is met by a verified improvement to the slow bound, before the four-hour
limit; no sharp phase-transition claim is made.

## New theorem and intuition

For all sufficiently large N, there are absolute C large and epsilon small
such that, at EVERY even length

    C N^(2/3)(log N)^(4/3) <= m <= epsilon N,

the project {3,4,5} and adjacent-pair heat baths have worst-case mixing time
at least exp(c N/sqrt(m)), hence at least exp(c' sqrt(N)) throughout the band.
Each fixed power m=N^alpha+O(1), 2/3<alpha<1, is covered. Small fixed
multiples of N are covered; arbitrary linear or quadratic lengths are not.

The [complete proof](../../papers/transposition_identity_samplers/sections/rare_cap_mixing.tex)
uses existing connected-map and conditional switching estimates, without
requiring the trap to be balanced. Let A_K be words whose support components
all have at most 2K gates, K=floor(aN/sqrt m). Throughout

    A m <= N <= a0 m^(3/2)/(log m)^2,

the trap is nonempty but has stationary mass <=2^-m. Within it, components
with half-length k have conditional expected count <=C0 N4^-k. A b-slot move
cannot exit unless one old component already has half-length at least
sb=floor((K-b/2)/(b+1))+1. Those boundary states are exponentially rare
*within the trap*, so Q(A_K,A_K^c)/pi(A_K)<=C N4^-sb.

The numerator and denominator may both be tiny; their ratio is the escape
rate that matters. Starting from the conditional stationary law, stationarity
alone bounds the probability of exit by t times this rate. Thus some starts,
and indeed almost all starts conditional on A_K at a slightly shorter
exponential time, remain at TV distance 1-o(1) from global uniformity.

This gives a broader parameter range than the previous existential balanced
family. Its starting-state conclusion is different: the slow set certified
here has exponentially small global mass. We do not infer typical global
slowness, hardness of direct sampling, or a monotone slow/fast transition.
The original balanced theorem and its almost-all-global-start guarantee
remain valid at their original parameters.

## Model, dependencies and boundaries

Target is uniform ordered transposition words of product identity in S_N;
products act rightmost first. P is half-lazy, uniform nonwrapping adjacent-pair
exact same-product heat bath. K holds with probability1/2, otherwise chooses
uniform feasible r in {3,4,5}, uniform nonwrapping window and exact conditional.
These physical kernels are unchanged. More generally the negative argument
allows ANY uniform-stationary kernel changing at most fixed b positions,
including state-dependent noncontiguous choices. Reversibility is required
only for the ordinary spectral-gap conclusion, gap<=exp(-c_bN/sqrt m).

Dependencies: unchanged manuscript CB.1--CB.4 and their prior internal audit.
The coordinator reread the map-count, switching, factorial and embedded-alphabet
bounds; their estimates are uniform over the displayed range. The sum of
Lambda_k begins at k=2, with doubled edges handled separately. No new external
theorem or Hurwitz classification is assumed. The strengthened theorem has
no additional unproved step. Explicit numerical constants/onset and external
human certification are not supplied.

For growing budgets, b=o(N/(sqrt(m)log(N+m))) yields superpolynomial
worst-case mixing along any sequence in the same band. Odd identity fibers
are empty; m0 and even-length N2 are singletons; m2 has no project window and
is outside the asymptotic band. No conditional near-minimal connected-fiber
claim is made. Polynomial comparisons concern N,m, not log N wires.

## Fast approaches retained and rejected

The latest unconditional fast threshold is still C N^6 log N. The earlier
N log N correction-buffer calculation removes factorial counting losses,
but its one-length all-endpoint local gap remains unresolved. A polynomial
ratio between two circuit-length scales does not bound local path congestion
or mixing time; no reverse implication from the dense theorem is available.

Exact fresh-square transitions suggest a stronger contraction for
V=D+c2/8: all 65 even nontrivial cycle types through S10 have positive
N²-scaled relative drift. The worker supplied a universal proof candidate
with W=D+c2/128 and contraction1/(50N²), recorded in its report. Its
branchwise adverse-event estimates need a full audit and are NOT promoted.

There is already a decisive obstacle to using either potential in the current
sparse-square schedule. Let the discrepancy be a 3-cycle and the prescribed
gate a be disjoint from it. All compatible ordinary instructions and fallbacks
on other labels preserve the 3-cycle type. Each of the three support-label
fallbacks, of conditional probability1/N², yields two 2-cycles. Therefore

    E[V'-V] = 3/(4N²) > 0.

For W the increase is 6/(128N²). Thus arbitrary intervening gates can undo
the potential benefit; contraction at selected squares cannot just multiply.

Making the squares contiguous also has a density obstruction. For a fixed
run of K adjacent pairs, the stationary probability that every pair is equal
is exactly d^-K mu_(m-2K)(id)/mu_m(id). If m-2K>=B, smoothing bounds it
by (17/15)d^-K. Any law supported on that event has maximum density at least
(15/17)d^K. Allowing any start location still gives a lower bound
(15/(17m))d^K. This refutes bounded-density compaction in the stated regime;
it does not refute other preparations, auxiliary encodings, or fast mixing.

The next positive obligation remains physical local transport at one all-endpoint
base length B+1, or a preparation/coupling argument that controls all intervening
updates. The single most useful human review item for this pass is the uniform
conditional switching estimate CB.2 and its use for a globally rare trap.

## Reproducibility and review

Start commit efe2ad8ea422a05ffc0ed4dceb6b9e2ae41721fb. The 37 files from the
preceding endpoint-buffer turn were present and preserved. Local date Dec4;
experiment directory uses its Dec3 UTC timestamp. Python3.12.3, standard
library, deterministic exact arithmetic, seed null. No packages installed.

```sh
python3 -B experiments/20261203-232415-fast-slow-frontier/check.py > experiments/20261203-232415-fast-slow-frontier/results.jsonl
python3 -B experiments/20261203-232415-fast-slow-frontier/fast_probe.py > experiments/20261203-232415-fast-slow-frontier/fast-results.jsonl
```

The first script verifies 4446 arbitrary-slot boundary instances in S3,m4
and S4,m4,6, exact pair/project cut masses and flows, 31 nonreversible rare-trap
escape times and the reversible indicator quotient. The fast probe reuses
hashed exact square transition data (65 types) and checks the prescribed-gate
counterexample for N5..20 and seven square-run count identities. All checks
pass. Finite tests validate mechanisms, not the asymptotic onset or theorem.

| Role | Strongest claim | Evidence | Verdict | Next lemma |
|---|---|---|---|---|
| r1 slow | Explicit rare-cap slow band | independent supplied-input derivation | promote after source audit | extend beyond small linear lengths |
| r2 audit | Stationarity suffices for escape; reversible gap guard | independent rederivation, quantifier checks | promote scoped theorem | external audit of inherited switching |
| r3 fast | Potential candidate and compaction obstruction | analytic branches, exact count identity | candidate retained; obstruction promoted | control intervening gates and physical density |

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Existing P and K | global uniform identity fiber | yes, unchanged exact conditionals | yes | small cut flows, general-slot boundary geometry | explicit slow band proved |
| Potential-based prepared routes | proof coordinates, not a new sampler | physical route still required | not newly established | square evidence plus prescribed-gate refutation | no fast-threshold promotion |

Workers lacked tools and reviewed supplied excerpts. Coordinator transcribed
their checkpoint/final analyses, read actual proofs and ran all computations.
This is correlated internal review, not a blind full-source, human or formal
certification. Negative findings are retained in the [claim ledger](claim_ledger.md).
No commit, push or campaign launch. The integration receipt lists every changed
file and the completed verification; goal completion uses the user's explicit
verified-improvement stopping condition, not a claim that the sharp transition
has been resolved.
