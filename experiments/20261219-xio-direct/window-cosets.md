# Q40. Exact components and deterministic output for shared windows

20 December 2026. **Author proof, restricted.** This strengthens
[the overlapping-window construction](review-q9-q11/patch.md),
Sections 3-4, for whole-window replacements. It also explains which
prefix information a common schedule would have to accommodate.
We use the [Q35](local-matrix.md) convention, not a uniform word law
or the original all-transposition chain.

## 1. Component theorem

Let the product group be any finite group, in particular the group
of GL(50,2)-valued functions on the h-bit addresses. Write a word as

    B_0 S_1 B_1 S_2 ... S_m B_m.

Each B_i is a private interval with any fixed list of allowed
spellings and products. Here private means in just this one window.
Use the same notation for its product. A shared interval S_i may
have multiple spellings; its allowed products are precisely a
specified subgroup H_i. All menus are common. The windows are
B_0 S_1, then S_i B_i S_(i+1), then S_m B_m. Empty private intervals
with product I are fine. A legal move replaces one whole window by
any other allowed spelling of the same product. No change outside
the window is permitted. For m=0 use the whole private word.

For each i=1,...,m let P_i be the prefix product just **before**
S_i. Two words are connected if and only if

    total products agree,    P_i H_i = P'_i H_i  for all i.        (40.1)

Equivalently P_i^(-1) P'_i belongs to H_i. One can use the prefix
just after S_i without changing the coset. Necessity follows since
a window strictly before or after a cut has no effect on that
coset. For the left incident window the prefix **through** S_i is
unchanged; for the right incident window the prefix **before**
S_i is unchanged. The proof includes changes of just a spelling.

For sufficiency align windows from left to right. First set B_0
to the desired spelling and take S_1 to have product
(B'_0)^(-1) B_0 S_1, which belongs to H_1 by (40.1).
In the next window set S_1 and B_1 to their desired spellings.
In general, at the window ending with S_i, the earlier completed
intervals already agree. Write P_i for the **current** prefix.
Put the desired spellings before S_i in this window and take
the new product of S_i to be (P'_i)^(-1) P_i S_i. It belongs to
H_i by necessity along the already made moves. The equality of
the prefix through S_i and cancellation of the earlier common
prefix make the window replacement legal. Finally set the last
window to its desired spelling, using total product equality.
Thus m+1 replacements suffice. This concerns whole-window edges;
a connectedness claim for only the smaller pair moves does not
follow from it.

## 2. A deterministic selector

At a window ending with S_i choose the lexicographically least
spelling of its **non-final part**, with product U, such that

    U^(-1) D in H_i,

where D is the window's current product. Set S_i to any fixed
spelling of U^(-1) D. A candidate exists (the old one). Only the
chosen non-final part is committed. At the final window choose
the least whole spelling giving its current product. For m=0
this last rule suffices. Use lexicographic comparisons of tuples
of interval spellings, to avoid ambiguity about lengths.

The test at cut i depends just on D H_i. This is the coset in
(40.1) left translated by the inverse of the already committed
prefix. Consequently words satisfying (40.1) commit the identical
part in each window and the entire last window. The temporary
value of S_i is **not** returned at that stage and need not agree
on the two runs. Conversely equal final lists imply (40.1) by
necessity. This removes the finite-tape corrections of the random
sweep. It is not a uniform sampler on the component.

For the bounded windows of the review, enumeration of all allowed
spellings with all h-bit evaluations costs bounded poly(N) time
per window. There are 2^o(n) slots in total. The canonical final
list still uses the original slots, so the Q36 bit readout costs
2^o(n) five-state instructions. Verification, public padding and
the outer dependencies are as in Q35. Alternatively the same
deterministic rule works with any efficient selector for these
particular local tests. A double translate U_i H_i V_i in place
of H_i is reduced to the stated case by absorbing fixed factors
into the private menus on either side and changing the shared
spelling interpretation, not by treating a coset itself as a
subgroup.

## 3. Limitation of one fixed schedule on arbitrary roots

Consider the literal layout (35.2) with the length-L program
written out in the first L slots, padding on the right, and
allow arbitrary one-bit even five-state letters in those slots.
Suppose one fixed expanded schedule is meant to connect **all**
such roots for the constant zero bit. For large L compared with
the maximum window length there is an overlap starting strictly
inside those slots. More precisely choose any cut before an S_i
with at least one of the first L slots before it and one on or
after it. If the menus reject any such root, this demand already
fails. Otherwise use the all-identity program and, in the two slots
flanking this cut, U(x_r), U(x_r)^(-1), leaving all others blank.
Include the inverse copy as in (35.2). These are legal scalar
programs with the same full product. By (40.1), H_i must contain
D_0(U(x_r)) for every address bit and all even permutation choices,
including constants.

This forces at least 2^(2^h) different elements of H_i. Indeed,
for each single address w, take the AND of its literals as a
whole-product program with output one fixed nonidentity 5-cycle
at w and identity elsewhere, by the balanced commutator rule of
Q35. Its channel-0 embedding belongs to H_i by closure. Products
over different subsets of addresses are distinct because evaluating
at w detects membership of w. This argument counts elements in
the subgroup; it does not prescribe which spellings it uses.
A shared interval of O(n/log(n+2)) Q35 slots has only 2^O(n)
spellings, too few for h>=n/4. The same issue applies to any
shared interval with fewer than 2^(2^h) available spellings.

Even randomizing over common schedules cannot make the **failure
of this component criterion** negligible for every pair on these
roots if every schedule must use such an internal cut. Take the
union bound over the all-identity root paired with every such
two-letter insertion at every position, including all choices of
r,U. There are only O(L h) pairs up to a constant group factor.
If each failed with negligible probability there would be a
common draw succeeding on all of them, contradicting the count.
Use L=2^o(n) here. This only rules out this particular fixed
schedule strategy (even if chosen from the common endpoint).
It does not concern a compiler that preprocesses the program,
changes its layout or need not join the compared roots by the
same constrained moves. In particular removing visible inverse
pairs before forming the layout is not covered by this argument.

**Remaining question.** A useful application to the general
scalar task would need a different representation or a way of
changing schedules. Merely requiring that all intermediate
shared products lie in some small common groups does not yet
give such a representation.
