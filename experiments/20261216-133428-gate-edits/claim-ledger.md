# Claim ledger for gate edits and global refreshes

December 16, 2026. Single investigator. “Proved” means a complete
author argument is given, pending independent review. The check column
records a second calculation, enumeration or reconstruction in this
session. No external referee or independent statistical replication is
implied. All labels refer to the current
[manuscript](../../papers/transposition_identity_samplers/main.pdf).
Model and costs are specified in the [report](report.md).

| claim | status | assumptions | evidence/artifact | independent check | action |
|---|---|---|---|---|---|
| Push/pop gives a reversible uniform union with polynomial gap comparison both ways | proved | Even cap R, sorted uniform edge proposal with excess holds | §27 (LE.1–2), stack.py | check.py enumerates every random branch, padding, connectivity and detailed balance | promote |
| Slow even before balance, fixed and uniform capped | proved | m~cF, fixed c>c₀, at most η(c)m edits per side | §27 (LE.3–5) and §26 | profiles.py checks exact component masses and numerically locates both stationary points. Differentiate the exponent to get ln(8√2 x√(1−x)/b) | promote |
| Slow for any conditional-uniform length law, including lifts | proved | Finite mean with liminf μ/F≥c_*, μ≤ρN for fixed ρ<1/3, budget in (LL.4) | §27 (LE.6–9) and §31 | profiles.py checks 106 mixed factorial moments and 44 coefficients. Rechecked flow on the two sides including unbounded support | promote |
| Worst-case polynomial local gap at long lengths | proved | Feasible product, m≥32768Nℓ | §28 (CP.1–5), §24 (MW.3–6) | carrier.py checks both reverse choices, restricted columns and adaptive suffix permutations. Recounted density powers including six reserved gates | promote |
| Arbitrary short product always permits a fair collision | refuted | No long-length or identity assumption | carrier.jsonl | 24 of 1296 length-four lists at degree four have zero passage mass | retain the length condition |
| Polynomial mixing for pairs at sparse lengths | proved | Identity, even m≤c N^(3/8)(ln N)^(1/4) for small c | §30 (SP.1–6) | release.py checks first-moment tails and inverses, reverse_check.py checks the lost-label case on 124476 successful strings | promote |
| Prescribed mean with logarithmic worst-case work on auxiliary states | proved | Rational μ, even V≥max(32768Nℓ,2μ), low buffer as specified | §29, replicas.py, §27–28 | replica_check.py exhausts dyadic weighted path edges, selector masses, whole display law, abstract rank lift | promote, state linear-mean caveat |
| Exact full-cycle sampler at every feasible length | proved | Any full cycle from identity, or unspecified full cycle from any prefix | §32 (TC.1), tree_walk.py | tree_check.py recurs on every permutation through degree six | retain as a subroutine |
| Corrected tree independence walk is uniform but exponentially slow | proved | Standalone proposal, min(N,m) growing for global version | §32 (TC.2–5) | Exact code multiplicities vs determinant, detailed balance, minimum-density indicator, doubled star counts | reject standalone walk |
| Exact polynomial expected refresh at N ln N plus additive allowance | proved | Feasible endpoint, m≥N H_N + min(40N H_ceil(H_N),4000000N) | §33 (FR.1–7), long_refresh.py, survivors.py, linear_refresh.py | survivor_check.py checks reversed tuples on literal tapes, long_check.py sums complete compact trials, spectrum.py checks moments and inequalities, linear_check.py exhausts subset codes and compact trial masses | promote, large constants |
| Exact fixed refresh and computable lower bound for all lengths | proved | Global even identity, expected cost and state-independent thinning | §34 (FB.1–4), fixed.py | fixed_check.py compares every rank with whole fibers, profile counts and finite probabilities | keep |
| This fixed kernel is polynomially mixing at all lengths | refuted | m~cF with fixed c>c_* | End of §34 and §27 | Partition lower bound from distinct parts, check independent refresh flow divided by the smaller cut mass is at most p | seek a cheaper connected decoder |
| Some other fixed global walk mixes in polynomially many affordable steps for every length | unresolved | Exact uniform full identity fiber | See final paragraph of report | None of the obstructions controls all computationally cheap global changes | keep open |

## Negative checks and interpretation

The first length-barrier attempt in the checkpoint used a second moment.
The final proof uses travel distance at excessive lengths and a stationary
strip bound for the rest. The stronger mean-only statement supersedes it.
The cap argument rederives the needed (RC.4) estimate from (CB.2–4).
It does not rely on treating a stale source fingerprint as reviewed.

One candidate collision counterexample was the binary network of
release.py. The predicted W=2/v fails. In dimension h, perform the h
perfect matchings that flip single bits, then the all-ones matching.
The product is identity. A carrier from layer i keeps a difference with
bit i set, so cannot equal a later single-bit edge. To reach the final
layer it must start in layer one and change the difference in every
other single-bit layer. At each such layer its endpoints occupy distinct
edges and exactly one must move, with probability 1/2. The matching
edge at the final layer is then unique. Thus W=(v/2)2^(1−h)=1,
verified directly for h=1 through 7. A uniform positive lower bound
for W over all nonempty identity lists is unresolved by this example.

The true count inputs are (SC.2) with the moment estimate there,
(TJ.2–3), (LR.4–9), (CB.2–4,7), (EX.1,5), and the specific marked
record comparison cited above. Section 29 uses (LR.10) only for the
optional concentrated low buffer. The connected scalar recurrence and
its normalization are traced in the
[earlier verification](../20261216-130439-length-refresh/report.md)
to [Dubrovin, Yang and Zagier](https://people.mpim-bonn.mpg.de/zagier/files/tex/ClassicalHurwitz/HurwitzRevised.pdf),
equations (13), (17), (19) and (20). The linear-slack argument also uses the inductive Pieri rule as
checked in the report. No arbitrary-genus polynomial
decoder or orbit classification is assumed. The exploratory search
for such a decoder supplied no proof premise.
