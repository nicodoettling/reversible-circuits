# Regression applicability and retained findings v1

The complete immutable historical registry is
[intake/computational-moves/reviews/20261114-audit/regression-registry.md](intake/computational-moves/reviews/20261114-audit/regression-registry.md).
Every original proof, failed test and counterexample remains hash-bound in the
intake manifest. No historical claim was upgraded. This table records whether
it was rerun or avoided by an explicit scope boundary; it does not falsely
claim every old experiment was re-executed in this attempt.

| Historical IDs | Disposition for these exact candidates |
| --- | --- |
| H-MIRROR,H-PAIRS,H-FAIL | retained; no inference of uniformity from symmetric completion; F1 is explicitly rejected. F2 uses a separately proved complete uniform pair fiber. |
| G-CLASS | retained; first-symbol uniformity does not certify the word law; dependent tests and unresolved F2 security explicitly recorded. |
| G-SIZE | retained; no group-size-to-gap inference. Full-group DP is finite-only. |
| G-SIGN | retained; only nonnegative failure bounds and positive gap hypotheses used. |
| A-CUBE,A-ODD,A-FACTOR,A-BUDGET,A-AFFINE | retained; no abelian code lower bound, blanket odd-length rejection, quiet-budget assertion, decoder or affine-feasibility reduction used. GL odd relations and unsupported lengths are explicit. |
| A-BITS | retained and applied: exact expected time separated from strict capped approximation; non-dyadic exact bounded-depth claim absent. |
| S-WORD,S-QUOTIENT,S-LIBRARY,S-FALLBACK,S-SEED | retained; actual ordered GL words and declared setup law used; no decoding-word uniqueness, Pauli quotient or ensemble transfer; truncation errors remain approximate. |
| S-AUTO | retained; full F transvection library is invariant under basis conjugation. K refresh stays in its declared transverse-star library; no library-changing stationary move is claimed. |
| S-SP-LENGTH | retained; new rank-length completion proof is GL-specific; no Sp transfer. |
| S-PEEL | retained; endpoint factorization is not presented as a secret decoder. |
| CP-1 | freshly reproduced independently by coordinator/r2/r3:21/2000>1/100, posterior21/221<1/10. K conditions on the full shared bank; F2 truncation uses conditional bounds and union bound. |

New permanent cases:

| ID | Finding and expected treatment | Exact evidence |
| --- | --- | --- |
| NEW-F1-DUP | padded completion always exposes a cyclic duplicate; target probability<=8m2^-d in all admitted polynomial regimes; reject F1 security | r1 proof-v1; r3 nonblind-return-ratio-review-v1 |
| NEW-K1-BANK | one exact output does not imply repeated exact outputs; q2 TV1/(2t) | r2 proof-v1; r3 nonblind checks; coordinator final-exact results |
| NEW-K1-BALANCED | exact balancing defeats this attack and gives ideal triples with perfect refresh; retain exception | r2 proof-v1; r3 balanced q<=6 exact tests |
| NEW-K-PK-AVERAGE | worst-key variance necessity is overstrong; rare bad keys of probability2^-d refute it | r2 clarification-v1, freshly checked by r3 |
| NEW-F2-THRESHOLD | exact complete kernels tested only below admitted nontrivial lengths; never label them GAP-F2 instances | r2 cross-review; r3 nonblind report |
| NEW-F2-ADVERSE | original GL3,m12 seed1401 repeat rate15/20 remains; do not erase because replication differs | r1 results-v2; r3 f2_review_raw_v1 |
| NEW-F2-REPLICATE | frozen-default900-output replication does not reproduce large event excess; no security inference | r3 predeclared plan/raw/receipt |
| NEW-STRICT-FALLBACK | initialization fallback and later-step return differ; exact endpoint/length hold in both, exact stationarity is uncapped only | r1 code; r2/r3 review; forced exhaustion checks |

These regressions constrain future claims. A changed primitive, initialization,
setup law, cap or schedule reopens its dependent claims and needs a new exact
version; earlier review does not transfer automatically.
