# Quadratic observations of a hidden bit

**Verdict — keep as a reduction for review.** [Theorem 1](proof.pdf#page=3) gives a sufficient assumption phrased as predicting one uniform bit from a public list of ternary quadratic and linear observations. All coefficients are public. The input variables are independent fair bits. One can equivalently give a random matrix in the translate of a particular linear space by a symmetric matrix of rank at most one, with a distinguished input coordinate.

The [forward implication](proof.pdf#page=9) uses decoding and the stated external correctness guarantee. The reverse implication has an additional quantitative generator term. The construction uses the approach of [Applebaum, Ishai and Kushilevitz](https://doi.org/10.1007/s00037-006-0211-8) and the statistical encoding theorem of [Orsini and Patra, Theorem 4.12](https://opencryptology.org/2026/2817.pdf#page=33). The latter is applied to the vector of tables, for which the branching-program size is polynomial. The claim does not require the entire walk sampler to admit small branching programs. The external theorem was checked at statement level and has not been independently proved here.

The list is specific to the endpoint generator. Its public incidence pattern and distinguished coordinate are essential. A bound for independently random quadratic systems, generic pseudorandomness of an expansion function, or hardness of finding one satisfying assignment would require an additional argument. The desired bound for this list remains open.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Table decoding, size and private simulation | Proved with explicit error term | Polynomial total expansion program size | Pages 4–6 | All two-input gate functions, both port patterns | Keep |
| Quadratic reduction | Conditional | Orsini and Patra, Theorem 4.12 | Pages 7–9 | Hypotheses applied to table vector only | Keep dependency explicit |
| Arity reduction and public shift | Proved | Fresh bits for every coordinate | Pages 8–9 | Exact parity histograms and shift equality | Keep |
| Symmetric matrix formulation | Proved | Fixed public measurement space | Pages 10–11 | Enumerated affine fibers | Keep |
| Prediction hardness | Unresolved | Specific structured distribution | Page 12 | No inference from random equations | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Table and branch representation | Local decoding and row formulas | Inapplicable | Inapplicable | 69,632 gate cases, 128 path counts | Keep |
| Masked reports | Uniform on stated parity | Inapplicable | Inapplicable | Sums of one to five monomials | Keep |
| Linear-space lift | Conditional law given a specified bit | Inapplicable | Inapplicable | Eight assignments, all 256 tests and 16 predictors | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. Nine records in results.jsonl. These check the algebra of the reductions. They do not instantiate the external theorem or the asymptotic generator premise.
