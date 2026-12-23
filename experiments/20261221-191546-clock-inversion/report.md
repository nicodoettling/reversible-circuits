# From clock leakage to Assumption B

**Verdict — promote for mathematical review.** Start with [the ten-page note](proof.pdf). This is the simplest inversion assumption from this run. The two endpoints are full circuits. Row i of the additional information contains independent samples at T ordinary attempts if secret key bit i is zero, or 2T if it is one. The observer knows the public image h(x) and must give **any** valid preimage.

If just one h resists this information with inverse polynomial failure, the manuscript's B follows at T=M³. [Pages 3–5](proof.pdf#page=3) prove the implication. A clock test could recover every key bit by thresholding independent repetitions. The earlier [clock comparison](../20261221-141808-unmarked-clock/proof.pdf#page=2) then recovers the marked bound. The size of the inversion instance pays for its long auxiliary trajectory. [Page 6](proof.pdf#page=6) gives an equivalent ordinary deterministic length-preserving function on uniform inputs. The input length is m^(1+o(1)) in the key length m, stretched-exponential in n.

[Page 7](proof.pdf#page=7) gives the reverse statement. At stretched-exponential circuit size and precision in n, marked security preserves every existing weakly one-way base function for suitable parameters. This does not derive the required survival from bare one-wayness. [Page 8](proof.pdf#page=8) specifies a possible base made only from the same clock sampler and linear maps. Its converse requires an information condition supplied on long intervals by [the direct 3-CNF argument](../20261221-191204-witness-information/proof.pdf). The original iO route additionally requires the separate chosen-edge and Boolean path results of [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex).

## Which note to use

| Research question | Best entry point | Scope |
|---|---|---|
| Can we state an ordinary one-wayness assumption? | [This note, pages 1–8](proof.pdf) | One specific function suffices. Its hardness is open |
| Can we stay at exactly T and polynomial size in n? | [One fair bit](../20261221-190306-unmarked-bit/proof.pdf) | Two-way equivalence via an alternating sign and wire symmetry |
| What does worst-case SAT hardness imply? | [Unique witnesses](../20261221-190736-worst-case-witness/proof.pdf) | Bare SAT hardness handles the unassisted part. Witness-dependent help remains |
| Is the statistical information there? | [Information on intervals](../20261221-191204-witness-information/proof.pdf) | Conditional on NP ≠ coNP and the direct 3-CNF path lemma |
| Which auxiliary encoding is needed? | [Independent observations](../20261221-185727-one-way-leakage/proof.pdf) | Both directions, arbitrary preimages, and a native base image |

The further branches in this run are [two-key deterministic expansion](../20261221-185331-two-key-function/proof.pdf), [balanced isolation](../20261221-184922-balanced-isolation/proof.pdf), [ordinary average-case SAT](../20261221-184453-hashed-satisfiability/proof.pdf), [quadratic observations](../20261221-183823-quadratic-observations/proof.pdf), [planted recovery](../20261221-182901-planted-recovery/proof.pdf) and [edge correlation thresholds](../20261221-183321-edge-correlation/proof.pdf). Those notes used the earlier eight-periodic color. None is a dependency of the clock implication. The quadratic branch uses an external statistical encoding theorem. The two-key note's reverse implication uses an ideal public random function. This note uses neither.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Weak inversion failure bounds clock gap | Proved implication | Equation (1) | Lemma 2 | Midpoint and asymmetric row laws | Keep |
| Recovery of the marked guarantee | Proved implication | Same size budget as the inversion task | Theorem 1 | Sibling centering and 28 path sums | Keep |
| Ordinary deterministic one-wayness | Proved equivalence | Both encodings in equation (3) | Page 6 | Full toy preimage sets | Keep |
| Preservation for every base function | Conditional | Larger native size and accuracy | Page 7 | Record replacement costs | Keep scoped |
| Specific native base image | Conditional converse | Additional statistical information | Pages 8–9 | Clock loss and interval exponents | Keep scoped |
| Independent hardness for this function | Unresolved | Specific public image and observation law | Page 10 | No proof from generic one-wayness | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Clock comparison | Two ordinary lags from iid roots | Every redraw preserves product | Inapplicable | 243 three-wire words, four lags and seven path lengths | Keep |
| Key image and observation rows | Arbitrary preimages and iid trials | Inapplicable | Inapplicable | 4,096 inputs, 32 images, 15 row laws, 4,988 length transitions | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. Twenty-one records. The checker uses the adjacent unmarked-clock kernel class. The tests verify finite algebra and model conventions. They do not prove a circuit lower bound.
