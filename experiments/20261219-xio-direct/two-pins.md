# Two pinned slots: a near-total exact redraw need not cross a cut

21 December 2026 on 146675c with direct drafts.
[Q226](all-arcs-cut.md), [Hurwitz overlay](hurwitz-overlay.md).
**Unconditional author proof, restricted template.** This is
a refinement for the narrow-bridge question, not a result about
unrestricted NOT/CNOT/Toffoli words or a lower bound for B.
In particular the project sampler on all transpositions is
not being identified with the conditional draws here.

## 1. Statement

Take p=1, d>=2, D=d^2, n>=2d+5, m=D+5, L=4m+2.
There are two identity circuits of lengths 2 and 5 whose
wrapped starts have a path of five legal pair flips. Let
the random operations be:

1. Pick two distinct slots uniformly from all L and resample
   the two bits uniformly among same-product assignments.
2. Redraw **all but two** slots from their exact conditional
   law, with the fixed positions below. This includes erasing
   the old values of every other slot before drawing.
3. Resample any single interval of at most D+2 slots of the
   original line, uniformly conditional on the outside and
   the product.
4. Insert legal adjacent Hurwitz moves (either direction,
   reject off-template) and permutations of the inactive
   E triples as in the overlay.

Preselect the schedule, including interval choices and the
permutations for each orientation, or draw it independently
of the coins of the updates. Count only operations of type 1,
say t of them. Take the random pairs independently. For the
two complete laws P0,P1 of the resulting binary line,

    TV(P0,P1) >= 1 - 2 [ 8/(D-1) + t 2^(-(D-2))/binom(L,2) ].   (TP1)

The same lower bound with a cap t holds for at most t such
operations in a random independent schedule. In particular
for d proportional to n, the separation tends to one even
with 2^floor(D/2) random pairs and arbitrarily many finite
interleaved redraws of types 2-4. A single conditional draw
fixing just the first of the two pins, instead of both,
makes the laws from the two original starts identical.
This last observation compares two starts; it does not
assert stationarity on the entire fiber.

## 2. Layout

Use the original positive gates from Q226 Section 2, calling
them A,B,C,E_kl. Let E denote the D distinct E gates in index
order. Move the commuting gates so that the optional pattern is

    J = C A B E A B.

There is one binary choice per position. Read rightmost first.
Each copy has an independent mask. As before use

    J1^(-1) T^e J2 J3^(-1) T^f J4,       product required T,

and hold the final T outside the L positions so the entire
product is identity. T is the prescribed fixed involution
on the three low wires. The two starts have e=0, f=1, empty
masks 1,2 and masks 3,4 identical, selecting A A or C A B A B.
Commuting C and E past any of the payload letters leaves
their products unchanged, even for partial masks. In
particular the second ordinary circuit is the same permutation
as A B A B C. The path of Q226 still works: flip the two
centers, flip the C and both B positions in copies 3,4
pairwise, and flip the centers back. These moves have
positive probability under operation 1.

The constraints of Q226 Section 3 apply unchanged. At high bits
zero the markers force e+f=1; the payload group on each row
intersects its T-conjugate trivially. In right orientation
(f=1) this gives exactly

    J4 = id,                J1^(-1) J2 J3^(-1) = id.            (TP2)

For J4=id, both A bits are the same u, both B bits the
same v, the C bit is uv, and every E bit is zero. Indeed
the linear changes force the two pairs; the cross term
from the pairs is precisely uv times the C monomial.
The remaining monomials have distinct x_k y_l. Thus the
C bit selects the full non-E mask **if and only if** C=1.
Use as separating set

    S = { f=1, C in copy 4 selected }.

It contains the second start but not the first.

## 3. What the large steps can and cannot change

Operation 2 holds f and the C bit of J4, two adjacent
positions. It cannot change S. Equivalently rotate the
whole identity word, including its fixed T, to begin at
T^f. Preserving identity is invariant under that rotation.
After the two pins the remainder is one interval containing
L-2 variable positions and the deterministic T. This does
not treat T as a free position. Nor does it assert that an
unwrapped variable-alphabet block has these constraints.

An explicit recursive conditional sampler in right orientation
chooses (u,v) uniformly among the pairs with uv equal to the
pinned C. It then completes J4 as above. Independently sample
the three-copy equation (TP2): choose one A,B,C and each E
position in J1 as pivots. Assign fair independent bits to
every nonpivot. Solve A,B by parity, E by parity and C by
the unique remaining cross term, as in Q226 Section 7.
Every assignment of the nonpivots has exactly one completion.
In left orientation J1=id and J2 J3^(-1) J4=id. Choose J1
uniformly among the four possibilities and put the pivots
in J2, keeping C in J4 fixed. Thus no extra weighting is
needed there either. Equivalently draw successive bits
according to their exact completion counts. Ideal uniform
choice among three may use rejection; with h independent
two-bit trials and any fallback its TV cost is at most
4^(-h) per use. The exact law in (TP1) is mathematical.

In operation 3 no interval contains both centers because
their distance is 2m+1. In right orientation it cannot
change u or v: the matching A slots in copy 4 are D+2
positions apart, and so are the matching B slots, requiring
at least D+3 consecutive positions to contain both. Thus it
preserves S. In operation 4 a nontrivial legal adjacent
Hurwitz move requires equal types and just swaps the bits.
The only adjacent equal types are the B's at the join of
J2 and J3^(-1). This differs from Q226's original ordering,
but touches neither the centers nor J4. E exchanges still
use only commuting letters, never crossing the active T.
Finally a right-only pair update cannot change membership
of S: any other valid J4 mask is at Hamming distance at
least three from the full one.

## 4. Hitting bound

Until the first transfer of centers, couple to the
unconditional right-only scan of the overlay Section 3.
Only an operation of type 1 can make a transfer. In the
right-only process every conditional redraw above factors
over the E triples in copies 1,2,3 and the remaining core:
each such triple has even parity, and different indices
are unconstrained relative to each other. For an interval
this is true with the unselected coordinates held fixed.
For the two-pin refresh the entire triples are renewed.
Thus, conditional on the preselected schedule and pair
choices, the triples are independent, starting at zero.
Along a coordinate traced backwards through the permutations
a refresh involving a partner makes its marginal fair, and
any single-bit refresh does nothing. Extra redraws can only
add occasions for fairness. This argument concerns the
right-only process, not its conditioning on past survival.

At any potential transfer both centers must be selected,
probability rho=1/binom(L,2). All D bits of copy 1 on E
must be zero for the new orientation. Retain any D-2 of
them. Trace their positions back as above. Independently
mark each retained index with probability 1/2. For each of
the k marked indices choose one partner at each earlier
pair step, depending only on the traced positions. The
pairs are distinct and only one random pair is drawn, so
the probability of hitting one is exactly k rho. Conditional
on previous pair choices, if K traced positions were ever
hit with their chosen partner, the probability of the
required zeros is at most 2^(-K), which equals the chance
that the marked set avoids all K. Consequently the chance
of first transfer by t is bounded by

    sum_(u=1)^t rho E[(1-k rho)^(u-1)]
       <= t rho 2^(-(D-2)) + E[1/k ; k>0]
       <= t rho 2^(-(D-2)) + 4/(D-1),

using k binomial(D-2,1/2) and 1/k<=2/(k+1) for k>=1.
The separating set gives (TP1), even with 4 replacing 8.
If a redraw at step j has TV error at most eta_j uniformly
on valid inputs, couple it to the prescribed exact step
until the first discrepancy. The two-start lower bound
loses at most 2 sum_j eta_j. A bound for the wrong
conditional distribution does not suffice.

## 5. Scope

If only f is pinned, both original starts have the very
same conditioning. In right orientation take (u,v) uniform
on all four choices and complete the other equation as in
Section 3. The two laws agree exactly. If even f is released,
a fair orientation followed by the corresponding completion
gives the full uniform law. More generally, if with probability
alpha each step draws from a single common law independently
of the starting representation, two copies can couple at
the first such draw and stay together. The distance is
at most (1-alpha)^t after t such opportunities. An approximate
common redraw within eta in TV for every eligible input
gives the bound (1-alpha(1-2 eta))^t when eta<1/2, by
maximal coupling at each opportunity while still unequal.

These conclusions depend on *which conditional law* a
recursive procedure draws. They are compatible with
[the fast targeted transport](hurwitz-overlay.md) for the
same original example. The cut is a property of the stated
updates on a specified representation. It is not a property
of functional equivalence by itself.

## 6. Sharper form after one initial two-pin refresh

Start with operation 2. On the right side write pi_c for uniform
on f=1, C4=c. The two starting distributions are now exactly
pi_0 and pi_1. Before, after and between t independent
random-pair steps allow **any kernels preserving each pi_c**.
This includes the indicated operations 2-4 and any internal
conditional sampler with this invariance. As above choose
the kernel schedule independently; choices depending on state
must preserve pi_c as a combined transition if used.

    TV(P0,P1) >= 1 - 2 t 2^(-D)/binom(L,2).                   (TP2a)

Indeed in an auxiliary chain constrain the random pair
heat bath to stay right. It preserves each pi_c: by the
three-bit distance no right pair can change C4. So each
unconditional auxiliary state at a random-pair opportunity
has law pi_c. Couple to the actual chain until the first
transfer as in Section 4. A transfer requires sampling the
two centers and finding the D E bits of J1 all zero before
the step. The latter event has probability exactly 2^(-D)
under either pi_c by the uniform independent triples. Union
bound in the *unconditional* auxiliary chain at all t steps,
then over the two starts. This argument needs no independence
of successive states and no conditional survival estimate.

The full uniform mass of S is 1/8: the two orientations are
equally numerous and exactly one of four right payloads has
C4=1. The uniform stationary outward flow divided by the mass
of S in a mixture with random pair probability alpha is at
most alpha 2^(-D)/binom(L,2) when all other moves preserve
the two right laws and full uniformity. This is a genuine
small-flow cut of positive mass, not just a rare starting
state. No assertion about a universal reversible compiler
or all possible choices of a recursive conditional is needed.

## 7. Reproduction

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_two_pins.py

[Results](two-pins-results.json). At the d=1 algebraic
boundary, joining the halves by their literal truth tables
gives 131072 full lines. The four (f,C4) counts in binary
order are 32768,32768,49152,16384. Each right mask occurs
16384 times. The even triples have equal multiplicities for
each fixed right C4. The independent enumeration of J masks
at d=1,2 finds four identity choices in both, with minimal
interval lengths out of the full mask 5 and 8. This does
not estimate any asymptotic mixing rate. The same check
counts the two transitions in Section 8 by exact fractions.

## 8. Exact threshold and a fast comparison

[Independent internal review](discovery-resume/two-pins-audit.md)
checks Sections 1-5 and gives a stronger bound and a sharp
version of operation 3. In the original ordering J4 has C
at 1, the A bits at 2,D+4 and the B bits at 3,D+5.
Changing membership of S while staying right requires
changing C and at least one matched pair. Hence intervals
through D+3 also satisfy the theorem; a length D+4 window
at the beginning of J4 leaves only its last B fixed there.

Alternate the two-pin refresh with this particular D+4
window in right orientation. The latter draws u fairly
at fixed v and sets C=uv. Starting with C=1 the probability
to end with C=1 is 1/2. Starting with C=0 the three initial
pairs are equiprobable, one with v=1, giving 1/6. Thus
the difference in the two probabilities multiplies by
1/3 per round. A final two-pin refresh gives TV exactly
3^(-s) after s rounds, because the two uniform conditional
laws at the two pin values have disjoint support.

For sampling the entire template from any initial line,
reverse first if left, and reverse finally with a fair coin.
Reversal matches the two orientations bijectively and
interchanges the copies in reverse order. The right uniform
law has Pr(C=1)=1/4, the fixed point of p -> 1/6+p/3.
Consequently this schedule is within (3/4) 3^(-s) of
uniform on the entire template, plus any finite draw
errors from Section 4. Direct exact draws in Section 5 are
already available. The comparison illustrates the difference
between a choice of windows and an intrinsic obstacle.
