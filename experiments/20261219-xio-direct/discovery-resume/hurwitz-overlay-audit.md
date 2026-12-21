# Hurwitz overlay: independent audit

21 December 2026 on 146675c with direct drafts.
[Overlay](../hurwitz-overlay.md), [Q226](../all-arcs-cut.md).
**Keep; no blocking error in Sections 1-6.** This is the binary
optional template, rightmost gate first, not an unrestricted
alphabet or a pure braid sampler. I reviewed the proof and read
the finite check and recorded counts; no new run.

**Oblivious overlay.** Distinct adjacent slot types allow no
nontrivial legal crossing: the unaltered crossing factor must
fit both types, and crossing identity only swaps. The sole
adjacent equal pair is at the J2/J3 inverse join. Within the
permitted triples all crossed factors commute with E, including
the inactive center, so displaced intermediate slots are harmless
under the stated end-only rule. These permutations separately
preserve the right cut and its component. In the unconditional
right-only comparison the backward positions are fixed given the
preselected overlay and the current subset, independently of the
older subsets. A hit makes the tracked bit fair, not necessarily
the whole triple. Independence across indices and disjointness
of the marked pairs at each time give hit probability >=k rho/2
since D rho<=1. Summing and using 1/k<=2/(k+1) for k>0 gives
the stated 8/(D-r+1) and the zero-mark term. This argument does
not permit scheduling based on the current refresh or the bits.

**Adaptive center.** Write labels with the outside slot first.
000 and 011 need no change. Both 101 and 110 normalize to 011,
but the remembered partner distinguishes them and distinguishes
either from unchanged 011. Both outside copies are then zero;
the inside pair is equal. Thus the legal center values are
exactly the one or two admissible *core* orientations, with equal
weight, independent of the labels. Moving the remembered swap
to the new outside position restores the same label in every
case, including a forced hold. The composite transition is the
core conditional projection tensor identity. Normalization by
itself is neither injective nor claimed stationary. A changed
orientation can change physical E slots; this is **not** the
unmodified two-center conditional with those physical slots fixed.

**Full kernel.** A legal physical pair flip projects to a core
edge or hold: outside a center transfer no lone E bit can change,
and in a transfer both physical outside copies must already be
zero. Conversely zero the labels, lift any core path, then set
the labels. Thus the original component really is C0 x V^D.
For each fixed label there are three free physical pairs, each
giving a different neighbor at probability rho/2, rho=1/binom(L,2).
The diagonal is also correct: their combined operator is
rho Id+2 rho R_i. All other noncore pairs hold. This gives
(H2) with the full original pair schedule and a nonnegative
residual hold. The product eigenbasis loses alpha gamma_p on a
first core mode and 2 rho per nonconstant label; losses add.
All eigenvalues are nonnegative by the projection mixture.
The coupon bound uses the *mixture* schedule of (H2), not a
claim that a specified physical pair fully refreshes the label.
Binomial averaging of the core L2 contraction gives the stated
TV bound and O(n^6) composite steps at fixed p=1, d proportional
to n and eta=2^(-n^2). No uniform estimate in p follows.

**Section 6.** The checker uses the stated inverse convention,
enumerates the core by matching halves, and counts each BFS
edge twice. The short mask is 5, full 31. The 16 restoration
cases are two old times two new orientations times four labels.
The recorded distance 5 lifts at zero labels and projection
gives the reverse inequality. The finite check is not a separate
verification of a mixing rate or of every entry of (H2); those
follow from the preceding product calculation.
