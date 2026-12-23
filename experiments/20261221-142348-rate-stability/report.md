# Learning local rates from two endpoint circuits

**Verdict — keep as an author proof for review.** [Proof](proof.pdf) · [LaTeX](proof.tex) · [Plan](plan.md) · [Checker](check.py) · [Records](results.jsonl)

## A sufficient average-case question

Use [Section 53](../../papers/transposition_identity_samplers/sections/stationary_rewrites.tex), all ordinary positive Toffolis, rightmost gate first, even n at least 26, M=2n⁴+5, w=M−3 and T=M³. Sample the starting word iid uniform. Choose an independent fair sign at every nonwrapping window start. Choose public j uniformly in 1 through T+1 and let p=j/(10T(T+1)). On every attempt choose a uniform start i. Redraw uniformly at the old four-gate product including self with probability (1+pσᵢ)/2 and hold otherwise. Use the same hidden signs for the whole run.

Show the predictor **both ordered circuits** and j. At T or T+1 attempts, can it predict the majority sign in the fixed set of starts congruent to 0 or 1 modulo four? Ties are settled by an independent fair coin. Time and class may also be sampled uniformly and announced. No sign, distinguished location or trajectory is public.

- [Theorem 3](proof.pdf#page=5) proves that a stretched-exponential prediction bound for polynomial-size tests implies B at T with polynomial losses in both size and accuracy. Differentiating the expected signed endpoint law and subtracting adjacent lengths isolates the effect of one initial change. Positive strengths suffice by centered interpolation and symmetry. The public mark is recovered from a phase average by commuting disjoint projections.
- [Proposition 2](proof.pdf#page=4) gives an alternative comparing a fixed homogeneous rate change with the ordinary walk. It requires no interpolation.
- [Theorem 6](proof.pdf#page=9) gives a reverse implication at nT and nT+1 for the stated small biases. A long stretch of ordinary steps absorbs changes on either side. Consequently, with the choice of a polynomial horizon left open, all three security existence statements are equivalent. This does not claim a same-time converse.
- [Proposition 8](proof.pdf#page=11) proves the prediction bound for the rich joint count observations of the [earlier overview](../20261221-135348-native-counting-reduction/overview.pdf#page=4). The schedule density estimate works at p²m=o(n) for m attempts. The full terminal word is outside this proof.

No hardness assumption from another area is asserted to imply this prediction bound. Its role is to isolate a learning problem with independent hidden parameters and remove the explicit marked intervention, at the same precision and polynomial size. Conditional iO still requires the separate compiler proof.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Fixed homogeneous bias implies B | Proved reduction | Two lengths, two fixed phase choices | Lemma 1 and Proposition 2 | Ordered products and reflection of marked windows | Keep |
| Majority prediction implies B | Proved reduction | Average random signs and stated strength grid | Theorem 3 and Lemma 4 | Monomial, sign and finite native operator identities | Keep |
| Later-time converse | Proved reduction | Polynomial horizon allowance, sufficiently small bias | Lemma 5, Theorem 6 and Proposition 7 | Exact probabilities of untouched stretches | Keep scoped |
| Count observation security | Conditional on prior modular proofs | Stated masks and rate envelope | Proposition 8 | Schedule density second moment | Keep scoped |
| Full prediction hardness | Unresolved | Whole ordered endpoint | Page 13 | Equivalent existence result is not independent hardness evidence | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Native weighted kernels | Signed derivative | All products preserved on the three-wire states | Inapplicable | 111,936 entries across length 4, 5, 6 and 8 cells | Keep |
| Reflection | Window transformation | Exact inverse labels | Inapplicable | 35,559 word/location combinations | Keep |

Base commit 2fd03c2d382715024983f6dbe1bc3a86f889259d, CPython 3.14.4 standard library and pdfTeX from TeX Live 2025. All inputs fixed or exhaustive, no seeds. The checker uses the adjacent unmarked-clock kernel class. The commands in [the plan](plan.md) reproduce all 15 records. To check a replay use

~~~sh
python3 -B check.py > /tmp/reversible-conditional-1221-rate-stability/replay.jsonl
cmp results.jsonl /tmp/reversible-conditional-1221-rate-stability/replay.jsonl
~~~
