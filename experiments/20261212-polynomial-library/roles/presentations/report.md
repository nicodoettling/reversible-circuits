# Short presentations and the fixed-length obstruction

Verdict: **keep as an algebraic candidate; fixed-length connectivity and
efficient implementation remain unresolved.**

## Scope and convention

N=2^n, with n>=3 for the simple alternating group. The desired law is
uniform on literal ordered length-m identity words in an alphabet A_n of
distinct permutations, with |A_n|=poly(n). Products act rightmost first.
The graph has all nonwrapping contiguous, same-length, same-product
replacements of at most b slots. The report proves no mixing assertion.

## Checked primary-source input

Guralnick, Kantor, Kassabov and Lubotzky, *Presentations of finite simple
groups: a quantitative approach*, arXiv:math/0602508v2:

- Theorem A: boundedly many generators and relations, actual total word
  length O(log N) for A_N.
- Theorem 3.17: the symmetric-group construction has 18 generators and 58
  relations, of total length O(log N).
- Corollary 3.23 passes to alternating groups and perfect central extensions.
- Section 1.2 distinguishes literal word length from binary exponent length.

Source: https://arxiv.org/pdf/math/0602508

The later *Computational Approach*, Theorem 3.40, uses three generators and
seven relators of bit-length O(log N). Its explicit formulas require the
corrections in Huxford, *Short presentations of finite simple groups* (2019):
https://arxiv.org/abs/1907.10828 . The corrected asymptotic result survives.
This report does not rely on those formulas.

## Original algebraic deduction: O(n) symbols suffice for pair relations

**Proved conditional on the cited presentation theorem.** There is an
alphabet A_n of O(n) elements of A_N, symmetric and containing I, for which
the group defined by the pair heat-bath relations is exactly A_N.

Take a presentation <X | R> of actual total length L=O(n). For each relator
w=a_1...a_l, introduce symbols p_j representing the prefix a_1...a_j,
for 1<=j<=l, with p_0=I and p_l=I. Replace the relator by

    p_(j-1) a_j = p_j.

These are Tietze transformations: adding the prefix generators with their
definitions and the terminal identity relation neither enlarges nor
shrinks the group. Every definition is an allowed two-slot equality

    (p_(j-1), a_j) <-> (p_j, I).

Add inverse symbols, inverse cancellation, and I. The alphabet contains
O(L)=O(n) elements. If two prefix symbols evaluate to the same permutation,
identify them. Since the presented group was already A_N, these semantic
identifications do not change the group. Finally, adding every other true
two-slot equality also leaves the presented group unchanged: all are
already identities in A_N.

Thus the familiar hidden-group obstruction is absent for this abstract
alphabet. Any assignment of alphabet letters to another group that respects
every pair heat-bath equality factors through A_N. In particular it cannot
label identity words by a nontrivial extra group element.

This statement is about the group completion of the rewrite system. It
does **not** say the fixed-length word graph is connected, nor that it has
a bounded number of components.

## Why the user’s theorem does not follow

The relation p_(j-1) a_j=p_j may be used in either direction in a group
proof. On fixed-slot circuits the expansion

    (p_j, I) -> (p_(j-1), a_j)

requires an available idle slot. A presentation guarantees a finite
derivation of each identity, but bounds neither the number of simultaneous
nonidle letters nor the need for such expansions. There need not be an
idle slot at the point where a proof needs one. Connectivity after
arbitrary identity padding is weaker than connectivity at the original m.

The standalone missing lemma is:

> For the chosen prefix alphabet, every length-m identity word admits a
> derivation to I^m using only the two-slot relations (or all b-slot true
> equalities, b=O(log n)), with all intermediate words having exactly m slots.

A bounded-component version would need a fixed finite collection of target
words at every permitted m, together with the same length-control proof.
Neither the source nor this report proves either claim. Even a complete
presentation does not supply the required geometric length control.

## Implementation caveat

Every added prefix is a product of O(n) original generators. Therefore, if
the original X generators have cost C(n), the enlarged alphabet has cost
O(n C(n)). This implication is elementary and preserves any explicit
ancilla convention of the original implementation.

However, poly(n) Toffoli cost of the source generators is **not established
here**. The quantitative paper’s Remark 3.14 and Theorem 3.15 use a second
PSL(2,p) copy conjugated by an orbit-enumerating permutation sigma. The
paper does not provide a short word for sigma. Efficient evaluation of
arithmetic generators alone does not certify that this conjugated copy has
small reversible circuits. No discrete-log hardness claim is made; this
is a missing implementation proof.

## Boundary and falsification audit

- n<3 can be handled separately and carries no asymptotic claim.
- m=0 is the empty singleton; m=1 contains I alone for a distinct-value
  alphabet. No issue arises there.
- At m=2, all identity pairs connect by one complete two-slot heat-bath
  update. The first possible difficulty is at larger m.
- Odd lengths are allowed because I belongs to this alphabet.
- A claimed proof that merely triangulates a presentation fails exactly
  at the unproved availability of idle slots for expansion.
- No computation or random experiment was performed. The source definitions
  and theorem statements were checked with the web tool; the Tietze and
  pair-relation deductions were reconstructed directly.

## Claim ledger

| Claim | Status | Assumptions | Evidence | Action |
|---|---|---|---|---|
| A_N has total presentation length O(n) | proved literature input | N=2^n, n>=3 | Theorem A / Corollary 3.23 | keep |
| An O(n)-element alphabet has a defining set of pair heat-bath equalities | proved deduction | cited presentation theorem | prefix construction above | keep |
| Prefix generators inherit polynomial implementation cost | conditional | polynomial cost of original generators with same ancilla convention | concatenation | keep condition explicit |
| Source generators have polynomial Toffoli cost | unresolved | none established | orbit-conjugation caveat | do not claim |
| Fixed-m graph has O(1) components | unresolved | no length-control lemma | expansion issue above | do not claim |

Changed files owned by this role: checkpoint.md and report.md only.
