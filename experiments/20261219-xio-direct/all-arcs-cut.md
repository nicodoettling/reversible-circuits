# Q226. Short paths and a thin cut even with every pair of slots

21 December 2026 on 146675c with direct drafts. [Contract](plan.md),
[marker](marker-bath.md) Section 1, [arc model](arc-balls.md) Section 1,
[previous cut for a smaller set of moves](narrow-transfer.md).
**Author proof**, unconditional. A family of optional templates, not
the template listing every ordinary gate at every source position.
The result is for the intermediate line, before any subsequent map.
No claim about escaping this example by a different compiler.

## 1. Statement

Let 1 <= p <= d, n >= 2p+2d+3, N=2^n, D=d^2. Two distinct
ordinary identity circuits, of lengths 2 and p^2+4p, have wrapped
starts in the SAME component at distance <= p^2+4p under legal
two-bit edits, with no restriction on the distance between the bits.
Nevertheless consider any 2 <= r <= p+1 and the random scan which
chooses a uniform r-subset of all L slots, resampling its bits
uniformly subject only to preserving the product. For the two laws
at time t, in total variation,

    TV >= 1 - 2 ( 8/(D-r+1) + t rho 2^(-(D-r)) ),             (226.1)
    rho = r(r-1)/(L(L-1)).

Use (226.1) for d>=2. For r=2 this is exactly the lazy all-arcs
walk: any legal simultaneous flip has conditional probability 1/2.
With fixed r, p=r-1 and d=floor((n-2p-3)/2), even the inputs
are of **constant size**. With p=d=floor((n-3)/4), the same
two inputs work up through refresh size d+1. In either case,
for all t <= 2^floor(D/2), TV >= 1-O(1/n^2).
In addition a cut separating the starts has stationary boundary
flow divided by its mass <= rho 2^(-(D-r)). This latter estimate
does not by itself imply the bound from the given starts.

## 2. Alphabet and two words

Rightmost gate first. On n wires use high p-bit registers a,b,
high d-bit registers x,y and three low bits of weights 1,2,4.
Any remaining wires are unused. The allowed payload gates are

    A_i : bit 1 ^= a_i,            B_j : bit 2 ^= b_j * bit 1,
    C_ij: bit 2 ^= a_i * b_j,      E_kl: bit 2 ^= x_k * y_l.

These are positive CNOT and two-control Toffoli with distinct wires.
Let A,B,C,E list the indicated families once each in index order.
Use the binary optional template

    J = A B A B C E,       m = 4p+p^2+D,       L = 4m+2.

The first input selects only the two A_1 slots; the second selects
every slot except E. Both give identity: the commutator A B A B
adds (sum a_i)(sum b_j) to bit 2, exactly canceled by C.
Even if the common permutation is required to be nonidentity, one
may append the same fixed ordinary suffix outside the walk.

Precisely, let J_i denote a separately masked copy of J and let
T=(0 1)(3 4) on the low bits in every row. Use the Q220 line

    J_1^(-1) T^e J_2 J_3^(-1) T^f J_4                           (226.2)

with held final T outside; the line must equal T. All four masks
are independent slots, not required to stay mirrored. The two
centers are bits as well. Initially e=0,f=1, first two masks empty,
last two equal to the corresponding input mask. Transfer the centers
to e=1,f=0 (both inputs give identity), change the two now dormant
masks 3,4 together at each differing position, transfer back.
This gives 2+(4p+p^2-2) legal pair flips. Every r-subset heat
bath can perform every such flip with positive probability.
No step of the random scan depends on the other input.

## 3. Two facts pin the active half

First, setting all high bits to zero disables every payload gate,
so the centers must always have opposite values. On each row the
payload lies in G, the same permutation of four points repeated
on each half of the low register. Then

    G intersect T G T = {id}.

Indeed T g T preserving the halves requires g to preserve the set
{0,1,2,4}, forcing it to fix 3 and 4, hence also 0 and 7 by
repetition. The only other possibility (1 2)(5 6) conjugates
to (0 2)(5 6), which is not repeated. Canceling T in (226.2)
now gives exactly

    right active (e=0): J_4 = id,     J_1^(-1) J_2 J_3^(-1) = id;
    left active  (f=0): J_1 = id,     J_2 J_3^(-1) J_4 = id.

Second, determine all masks on a single J representing identity.
The coefficients of a_i on bit 1 and of b_j times input bit 1
on bit 2 force the A slots to be paired and the B slots to be
paired. For selected pairs indexed by I and H respectively, the
C slots must be exactly I times H by comparing each a_i b_j,
and every E slot must be off by comparing x_k y_l. Conversely
these conditions suffice. Thus changing the second input's mask
to *any other* identity mask deletes at least one pair and at
least p entries of C, costing at least p+2 bits. In right
orientation an r-bit update cannot leave this J_4, or enter it
from the first start. A transfer of centers is necessary.

## 4. A cut with small stationary flow

While right active the three E bits in copies 1,2,3 at each
index have even parity, independently of all other constraints.
This follows either by coefficient comparison or because these
gates commute with the entire payload and their monomials use
separate variables. Every even triple can be reached by two-bit
edits on the triple itself. Thus within the component, conditional
on the other bits, these triples are uniform independent even
triples at stationarity. Here the stationary law is uniform:
each subset refresh is symmetric on the fiber.

Take the right-active set with J_4 equal to the second input mask.
Its mass is at most 1/2: reverse the entire line, interchanging
1 with 4 and 2 with 3. This preserves the fiber and the component,
since the reverse of the second start is reachable by mirror
edits and one transfer. In fact fill masks 1,2 with the same
input mask, transfer, erase 3,4. The reversal exchanges the
orientations. To leave the set the chosen subset must contain
both centers (probability rho); each unselected E bit of J_1
must already be zero. There are at least D-r of these independent
fair bits. This proves the claimed flow bound and, by the
indicator variational bound, gap <= 2 rho 2^(-(D-r)).

## 5. From a blank dormant block

Couple to a right-only scan which draws the same independent
subsets and resamples uniformly within the right orientation.
At each step first decide whether the actual update transfers,
then if not use the right-only draw. This is possible because
conditional on remaining right the refresh is uniform there.
Up to the first transfer the states agree. In bounding its
probability use the unconditional right-only scan, NOT its law
conditioned on having had no transfer.

Conditional on the subset schedule, an E bit of J_1 is fair
once an update selected both that bit and its partner in J_2.
Indeed the even triple then gives a fair bit regardless of the
other values; a later refresh either leaves it alone or again
makes it fair. Distinct indices evolve independently conditional
on the schedule, since the right-only constraints factor and the
start is deterministic.

At step u condition on its subset containing both centers. Take
any D-r indices whose J_1 bits are not in it. The probability
all those bits are zero is at most the expectation of 2^(-K),
where K counts how many of the indicated J_1,J_2 pairs have
been selected together at least once in the preceding u-1
steps. Independently mark each of the D-r indices with probability
1/2. Then this expectation equals the probability of no marked
pair ever being selected together in those preceding steps.
For k marked pairs the one-step hit probability is at least

    k rho - binom(k,2) rho^2 >= k rho / 2.

Indeed two disjoint pairs have joint inclusion probability at
most rho^2, and D rho <= 1 by r<=d+1 and L>=4d^2+2.
For k>0 sum the resulting geometric upper bound over u; for
k=0 charge all t steps. Multiplying by the probability rho of
both centers in the current subset gives

    Pr(first transfer by t)
       <= t rho 2^(-(D-r)) + E[2/k ; k>0]
       <= t rho 2^(-(D-r)) + 8/(D-r+1).

Here k is binomial(D-r,1/2); use 1/k<=2/(k+1) for k>0 and
E[1/(k+1)]<=2/(D-r+1) by the binomial sum. This estimate holds
from either start. Without transfer the cut indicator separates
them. The union bound proves (226.1).

## 6. Scope

This handles all subsets, not just mirror pairs, on the indicated
binary template. It does NOT handle replacing a slot by arbitrary
other elementary gates, the universal optional template, the Q217
larger alphabet, or the transposition walk. A different sampler
can bypass this cut. In particular this rules out a generic
argument from short paths for arbitrary templates, not a
construction using specially designed ones or direct sampling.

## 7. A one-sweep exact sampler using p+2 targeted slots

The same example separates a bottleneck of a walk from a difficulty
of sampling. The following **positive** result is for the full fiber
of (226.2), not just the previously reached component.

Keep right orientation for now. Choose as pivots one occurrence
of each distinct gate A_i, B_j, C_ij, E_kl in each of copies 1,4.
Every other bit in the four payloads is free. There are exactly

    f0 = 4m - 2(2p+p^2+D)

free bits. In each of the two identity equations in Section 3:

* Each linear coefficient a_i on bit 1 and b_j times input bit 1
  on bit 2 is the parity of all corresponding A or B slots.
  Solve for the unique A,B pivots and also the E pivots by parity.
* Each a_i b_j coefficient on bit 2 is the parity of its C slots
  plus the number mod two of selected pairs B_j to the **left**
  of A_i in the displayed product (expand inverses by reversal).
  Solve independently for the unique C pivots.

These are all coefficients, so every free assignment extends
uniquely. The two orientations match by reversing the line.
The full fiber has exactly 2^(1+f0) elements; a fair orientation
and f0 fair bits followed by deterministic completion give its
exact uniform law with no conditioning or rejection.

Alternatively, on a right-active line, refresh free bits one by
one and adjust only the affected pivots. For an A_i slot choose
the fixed subset consisting of this slot, its A_i pivot and
the p C pivots of row i in the same equation. Similarly for B_j
use column j. For C and E take only their own pivot with the free
slot. Every such update changes at most p+2 positions. It is
precisely a same-product heat bath on those positions (centers
excluded): the one free bit admits both values and the other
selected slots have a unique completion. Other coefficients
cannot change by the formula above. A deterministic sweep of
f0 such updates now gives independent uniform free coordinates
from ANY right-active start. A final fair reversal randomizes
orientation. For a left-active input reverse it first.

Thus even before reversal the two starts agree exactly after one
sweep. No change of centers was needed for that comparison. For
r=p+1 not even *adaptive* right-only edits connect the two,
and for r=p+2 the targeted sweep succeeds. This is not a claim
that uniformly random (p+2)-subsets enjoy the same guarantee.
Nor does the paired linear and quadratic calculation extend
automatically to unrestricted Toffoli words.

## 8. Checks, scope of review

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_all_arcs_cut.py

[Results](all-arcs-cut-results.json). Enumerated all J masks on
(p,d)=(1,1),(1,2),(2,2) by bit-parallel truth tables; minimum
distances out of the full rectangle were 3,3,4. The displayed
paths with 5,5,12 moves used the actual involutions. For (1,1)
a direct meet of the two literal halves classified all binary lines:
65,536 per orientation, none with equal centers. Every assignment
of the 16 free bits occurred once in right orientation, and all
1,048,576 targeted toggles from that orientation changed only the
claimed subset. This small case checks the algebra, not the
asymptotic probability estimate, which uses d>=2.
[Independent internal review](discovery-resume/q226-audit.md)
checks Sections 1-5 and gives a separate exact direct method even
for a specified conjugate of T by a payload. Section 7's local
sweep is the coordinator's calculation.
