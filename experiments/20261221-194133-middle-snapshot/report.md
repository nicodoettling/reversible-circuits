# Which snapshot came in the middle?

**Verdict — promote for mathematical review.** [Theorem 1](proof.pdf) gives a two-way comparison at the exact original budget and horizon. Start from an iid uniform word, run the ordinary walk for 2T attempts, and randomly shuffle its full words at times 0,T,2T. The task is to identify the position of time T, scored by the hidden permutation even when words coincide. For optimal excess e over 1/3 and the marked gap β, with polynomial size overhead separately in each direction,

    β² ≤ 96 e          and          e ≤ (2T/3) β.

[Page 4](proof.pdf#page=4) turns a difference of conditional means into a square using just two independent simulations. [Pages 5–6](proof.pdf#page=5) use the positive mass of a first contact shared by two locally different starting words. The algorithm never needs to recognize the event. [Page 8](proof.pdf#page=8) derives computational indistinguishability of all polynomial-size labeled tree shapes by sliding one edge at a time. [Page 9](proof.pdf#page=9) gives an explicit ordinary weak one-wayness premise using only equal-lag walks, extending the [prefix inversion note](../20261221-193749-prefix-inversion/proof.pdf).

**Unresolved.** This is a characterization of the required computational claim. It does not prove that the correct middle is difficult to identify. Dropping the intermediate observation in this proof loses a conditional variance term. There is no new two-word clock conclusion at the original size from this argument.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Independent check | Action |
|---|---|---|---|---|---|
| Middle excess implies marked gap bound | Proved | Reversible projection redraw and first contact | Equations (3)–(8) | 512 score evaluations and finite domination checks | Keep |
| B implies hidden middle | Proved implication | Stationary path | Page 3 | Exact three-state and Toffoli components | Keep |
| All labeled trees | Proved implication | Independent walks on tree edges | Proposition 4 | 21 slides on binary laws | Keep |
| Inversion assumption | Conditional | Weak one-wayness of this particular enlarged function | Proposition 5 | Repetition budget and triangle audit | Keep scoped |
| Two-snapshot mixed regime | Unresolved | No bridge sampler provided | Page 7 | Conditional variance is absent | Open |

## Finite controls

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Three snapshots | Reversible Toffoli words | All local products preserved | Inapplicable | Exact length-four components and length-five first-contact checks on three wires | Keep |
| Projection control | Exact marked and middle laws | Inapplicable | Inapplicable | 18 chain/time cases, all two-state tests, 64 schedule checks, ties retained | Keep |
| Tree control | Labeled tree laws | Inapplicable | Inapplicable | 3–8 vertices, one edge per slide | Keep |

[Plan and exact commands](plan.md). Base 2fd03c2d382715024983f6dbe1bc3a86f889259d, Python 3.14.4 standard library, TeX Live 2025, no seeds. 38 records. The checker uses the earlier unmarked-clock kernel class. No production sampler was changed. The finite controls check the proof identities only.
