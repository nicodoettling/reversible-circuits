# Prescribed-word coupling result

Verdict: **promote**. Run classification: **proof-progress**. Project decision:
**continue-local-chain**.

The dense sufficient length is now **C N^4 log N**, down from the preceding
C N^5 log N. The conductance lower bound c/(m^3 d^4), spectral-gap lower bound
c/(m^5 d^4), and worst-case mixing bound retain their previous exponents.
This improves the sufficient length by a factor N. It does not prove the hoped-for
N^3 log N scale, change the sparse slow band, or settle quadratic mixing.

The main idea is to replace extracted fresh squares with a forest of witnesses
that move through any prescribed reference word. A backward copying identity
provides many useful witness births. Forest acyclicity prevents charging several
of them to one two-cycle reset. This yields quadratic-in-distance progress;
counting distinct current images at successive radius phases then synchronizes
all entrance decks in O(N^4 log N) physical gates. Only one square remains
necessary for the final instruction encoding.

The full statement, dependencies, proof and first unresolved step are in
[proof.md](proof.md). The manuscript-ready version is
[marked_forest_mixing.tex](../../papers/transposition_identity_samplers/sections/marked_forest_mixing.tex).
Review consists of coordinator reconstruction and analytic worker audits, with
no independent human or formal certification.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Original pair/K345 chain with improved comparison proof | global fixed-length uniform identity law | inherited kernel; new preparation checked | inherited square refresh | marked transport/forest S3--S7; fixed-gate classes S3--S8; preparation S3,m4 and S4,m4,6 | promote theorem; kernel unchanged |

The exact preparation check caught and corrected a formula in the draft: after
the two positional extractions the front pair is (c,cbc), c=bab, rather than
(c,b). Equality is still equivalent to a=b, so the probability bound and theorem
are unchanged. Fixed-gate quotient bookkeeping also corrected the 22-separated
self-transition to (N-4)/N^2. These corrections were made before promotion.

The switching simulations cover seven deterministic schedules, N=6,12,24,48,
three seeds and two initial discrepancy classes. They found no censored trial
at the 10N^3 cap. This supports investigating N^3 but supplies no uniform theorem.
Negative findings are retained: a surviving reset pair is not automatically
uniform after conditioning on no encounter, and a fixed-buffer excursion proof
does not remain valid under arbitrary switching.

Odd identity lengths are empty; m=0 and N=2 at even length are singleton cases;
m=2 has no K345 update window. Near-minimal connected lengths lie outside the
new sufficient regime. Complexity is polynomial in explicit N,m.

Repository integration retains historical N^5 and earlier results. Nine
pre-existing source fingerprints and unrelated inventory drift remain pending;
they were not hidden by refreshing unrelated evidence. The paper builds, and
new deterministic checks pass. See validation.json for final check outcomes.
