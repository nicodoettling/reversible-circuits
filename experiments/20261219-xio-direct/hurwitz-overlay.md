# A Hurwitz overlay on Q226, and what targeted exchanges change

21 December 2026 on 146675c with direct drafts. [Q226](all-arcs-cut.md)
and [its review](discovery-resume/q226-audit.md). **Author proof,
unconditional.** Answer to the narrow-bridge question, not a
claim about the unrestricted gate alphabet, the transposition
bridge walk, a full recursive compiler, or comparison B.

## 1. Precise statement

Use Q226's two fixed starts in the binary optional line
J1^(-1) T^e J2 J3^(-1) T^f J4, with fixed final T outside,
rightmost gate first. The ordinary inputs are the two A_1
gates versus A B A B C. The template contains optional gates,
each slot either identity or its prescribed nonidentity.
Let D=d^2, m=4p+p^2+D, L=4m+2, d>=2, 1<=p<=d,
n>=2p+2d+3, 2<=r<=p+1, rho=r(r-1)/(L(L-1)).
Count t independent uniform r-subset exact heat baths.
Before, after and between them allow any finite schedule of:

* Either generator of the adjacent Hurwitz action
  (a,b) -> (b,b^(-1) a b) or its inverse, rejecting if the
  result is not allowed at those two slots.
* In right orientation, independently for each index (k,l),
  any permutation of the three occurrences of the E_kl slot
  in copies 1,2,3. In left orientation use copies 2,3,4.
  This includes exchanges with identity entries. These
  are genuine nonlocal Hurwitz words on the line. Require
  legality at the end of each such permutation.

Here "independently for each index" means actions are separate
per triple. The permutations chosen for different triples and
times may be arbitrarily correlated. Preselect the schedule,
including its branch for either orientation, or draw it
independently of all subset choices and refresh coins. Then

    TV(law from start 0, law from start 1)
      >= 1 - 2 ( 8/(D-r+1) + t rho 2^(-(D-r)) ).              (H1)

The starts remain connected by the original path of length
p^2+4p in the graph allowing these moves. With p=1 the
ordinary gates are two versus five, there is a path of five
pair flips, and (H1) tends to one even at t=2^floor(d^2/2).
These are the starts **after wrapping**, not a claim that a
length-changing operation was performed by an ordinary braid.

## 2. Why these are Hurwitz moves

For a fixed neighboring pair of slots with different allowed
nonidentity gates, a nontrivial legal Hurwitz move is impossible:
a nonidentity crossing to the other slot violates its type, and
if the crossing entry is identity the other gate simply swaps
positions. The inverse has the same property. When both slot
types agree the update just swaps their two bits. Inspecting
the displayed template, the only consecutive equal types are
the last E of J2 and the first E of J3^(-1). In particular
this swap is also covered by the triple rule.

In right orientation T^e is identity and the three indicated
copies are consecutive up to that identity. Every E commutes
with every payload and with identity. To exchange two entries
of the same E type move one across the intervening factors,
exchange the pair and move the other back across the same
factors. All conjugations in these crossings are trivial,
so the intervening factors retain both their values and order.
This uses at most 2L adjacent generators, allowing temporarily
displaced slots. The left case is the reverse. The active T
is never crossed. A triple permutation is a composition of
at most two such exchanges.

The overlay steps preserve the Q226 separating set and are
bijections. In particular uniform measure on the component
is invariant. The triple changes stay in that component
because an exchange of unequal bits is already a legal pair
flip. For a homogeneous mixture using a heat bath with
probability alpha and otherwise such an overlay, the cut flow
divided by its stationary mass is at most
alpha rho 2^(-(D-r)). This latter claim does not require
reversibility of an individual permutation.

## 3. Moving the coordinates in the hitting bound

Use the unconditional right-only scan of Q226 Section 5 with
the very same scheduled permutations. Until the first center
transfer it couples to the real scan. The fourth mask cannot
exit or enter the full rectangle by right-only steps of size
r, so the two starts are still separated up to a transfer.

In this scan every E triple has even parity, initially zero.
Condition on the overlay schedule and the chosen subsets,
but not on absence of prior transfers. The refresh law
factorizes between triples and from all other constraints.
A selected bit is unchanged if it alone of its triple is
selected, and it has a fresh fair marginal if at least
one partner is selected too. Permutations only move bits.

At update u fix the current subset containing both centers.
Choose D-r indices whose J1 bit is outside it. Trace each
of these bits backwards through the preselected permutations,
keeping the current position through each heat bath. If at
any earlier time its position and a chosen partner in the
same triple were refreshed together, the final marginal is
fair. Indeed the last refresh with at least two members gives
a fair bit regardless of the older value; all subsequent
single-member refreshes on its path leave it alone. Choose
the partner deterministically at each time by position, not
using the refresh schedule. These D-r pairs may vary with
time but are disjoint at each time and fixed independently
of the preceding random subsets. Distinct indices remain
independent conditional on the schedule and subsets.

Mark each index by an independent fair coin. As in Q226, an
upper bound on the probability all required J1 bits vanish
is the probability no marked pair was ever selected in the
preceding u-1 subsets: for a given history with K indices
hit, both bounds use 2^(-K). For k marked indices each
earlier independent subset hits a marked pair with probability
at least k rho - binom(k,2) rho^2 >= k rho/2. This only uses
disjointness within that time, not fixed pairs across times.
The bound is uniform in the current subset. Sum over u with
the extra factor rho for both centers. With k binomial(D-r,1/2)
this gives at most

    t rho 2^(-(D-r)) + E[2/k ; k>0]
      <= t rho 2^(-(D-r)) + 8/(D-r+1).

Apply this to each start to get (H1). In particular, it would
not suffice to condition the scan on still being right after
its earlier attempts.

## 4. A precise limitation

Consider a right-active line where every non-E slot equals
its value at either original start. Independently choose any
even triple for every E index in the first three copies.
A pure center transfer is possible precisely if all first
bits are zero: the left orientation requires J1=id and the
non-E parts already satisfy both orientations. This event has
probability 2^(-D) under uniform even triples.

With access to the actual bits one can instead exchange
the first bit of each triple that starts with 1 with a zero
member. Such a member exists by parity. Now J1 is empty and
the two center bits can be flipped. At most D targeted
exchanges sufficed. This is a counterexample to extending
the rare-gate estimate to arbitrary state-dependent moves.
It does not assert a uniform stationary law for that greedy
operation. For a uniform sampler on the whole example see
the targeted full sweep in Q226 Section 7.

Pure Hurwitz moves, with no heat bath, have an additional
restriction: they preserve the generated subgroup. Even
these wrapped starts generate different subgroups. The first
uses only A_1 and T, so its permutation on a fixed low register
can depend only on a_1. The second includes B_1, which genuinely
depends on b_1. The example is thus connected by the specified
heat bath, not by braids alone. A direct sampler has no path
or conductance parameter unless one separately defines a kernel.

## 5. Targeted Hurwitz transport gives a fast reversible walk

In fact one can retain **the same uniform pair scan** and the
**same stationary law on the same component** as Q226 with r=2.
For fixed p the following change drops the mixing bound on that
component to O_p(L^2 (log(D+1)+log(1/eta))) steps for total
variation error eta in (0,1/2]. This is an upper bound, not a
claim that the two starts need that many steps to meet.

Delete all E slots and call the remaining line the core. It has
L0=4(4p+p^2)+2 slots. Let C0 be the connected component of the
two core starts under the uniform pair scan on the core line.
Q226's path persists. For each of the D indices record a label
in V={000,011,101,110}, in the order of copies

    (1,2,3) on the right,          (4,2,3) on the left.

The unlisted bit must be zero. By coefficient comparison in Q226
the full fiber is the product of the core fiber with V^D. The
original **pair-scan component** of the starts is exactly
C0 x V^D. Indeed, any move projects to a core pair move or a
hold (no single core slot can flip by itself, and the E
coefficients are separate). Conversely one can first set all
labels to zero by pair flips, execute any core path, then set
every label as desired by pair flips. This does not claim
connectivity of the core fiber.

Choose an unordered pair uniformly from the same L slots.
For every pair except the two centers together use the original
two-slot heat bath. For that one exceptional pair perform:

1. In each label with first bit 1 exchange it with the zero
   member of the other two. Remember which position that was.
   These are the nonlocal Hurwitz exchanges of Section 2.
   Afterward both outside copies 1,4 have all E bits zero.
2. Apply the ordinary conditional two-center heat bath. Its
   feasibility is now exactly the core's: in either orientation
   the E constraint is just equality of copies 2 and 3.
3. For each remembered exchange, swap back at the **new**
   first position and the remembered partner. This restores
   the previous label, even if the orientation changed.

Each transport uses at most D exchanges in each direction and
O(D L) adjacent Hurwitz generators if expanded. Intermediate
positions within an exchange need not be allowed slots. The
composite map, not the normalization alone, is the transition.
No additional random permutation is required. In particular
the algorithm neither needs to know the other input nor to
choose the next pair adaptively.

For a formal verification write rho=1/binom(L,2) and
alpha=binom(L0,2) rho. Let P0 be the uniform core pair heat
bath and let R_i resample a single label i uniformly in V,
leaving the other coordinates unchanged. On the displayed
product space the resulting transition is exactly

    P = alpha P0 + 2 rho sum_i R_i + (1-alpha-2 D rho) Id.     (H2)

Indeed a core pair acts only on the core, including the
modified center choice. Pairs in different E indices,
mixed pairs and pairs containing the forced zero member
and one other E bit cannot change any single E coefficient.
In each free triple there are three available pairs; from
each label each of the other three is reached by a unique
pair and a fair flip. Its probability rho/2 is exactly the
off-diagonal probability of 2 rho R_i. This proves (H2);
its hold coefficient is nonnegative by counting pairs.
Hence the walk is reversible for uniform measure on C0 x V^D.
The composite center move can also be viewed as an exact
heat bath on the two core bits with the **labels** held
fixed instead of the original physical E slots.

Here are two direct bounds. Write gamma_p>0 for the spectral
gap of P0 on C0. This is a fixed positive number for fixed p:
the finite graph is connected by definition, and each
conditional refresh is a positive semidefinite orthogonal
projection in uniform measure. In (H2) the component
operators commute and the product eigenbasis gives gap

    min(alpha gamma_p, 2 rho).

For the sharper mixing estimate draw the coordinate schedule
of (H2). Conditional on it, each updated label is independently
uniform, and the core has undergone a binomially distributed
number of P0 steps before conditioning. Thus from any state,

    TV <= D (1-2 rho)^t
          + (sqrt(|C0|)/2) (1-alpha gamma_p)^t.

The first term charges every label not refreshed. For the
second, average the usual uniform L2 contraction for each
fixed core step count via the binomial theorem. This proves
the stated polynomial estimate. With p=1, d proportional to n
and eta=2^(-n^2), even negligible-in-N accuracy costs only
O(n^6) composite updates. If fixed fair-bit bounds are desired,
sample a binary index up to the next power of two above
binom(L,2) and hold on excess. This simply slows (H2) by
a factor of less than two.

This does not contradict (H1). The exchanges use the actual
bits and the **current selected pair**. They never cross the
active T and they may enter and leave positions disallowed
during a braid. Identifying the obstruction and preserving
the free labels is what removes the small acceptance
probability. No polynomial estimate in p is inferred.

## 6. Reproduction

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_hurwitz_overlay.py

[Results](hurwitz-overlay-results.json), using the truth tables
from [the Q226 check](check_all_arcs_cut.py). At p=1,d=2 check
both braid directions in 296 adjacent cases and 160 commutations.
Of the 512 lines in Section 4, 32 admitted immediate transfer
and all 512 admitted it after targeting. The enumeration of
the p=1 core finds 32768 vertices, of which 16896 are in the
component of the two starts. This component has 173888
undirected edges, 1088 center edges, and distance 5 between
the starts. All 16 old-orientation, new-orientation and
even-label cases restore the same label. The proven product
description gives distance exactly 5 in the full pair graph
as well for p=1: project for the lower bound and lift the
zero-label path for the upper bound. These finite counts
are not used to extrapolate any spectral gap.
