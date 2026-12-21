# Binary arc issuer: one edit for the whole frontier

21 December 2026 on 146675c with direct drafts.
[Q218 audit](q218-audit.md), [Q217](../marker-bath.md),
[spatial estimate](spatial-issuer.md), [flat frontier and
moving bound](moving-bridge.md), [contract](../plan.md).

**New move set and positive algorithm on all supplied words.
Unconditional linear path and local interaction calculation.
Polynomial comparison has not been proved.** Use the Q217
positive n-wire NOT/CNOT/Toffoli convention, distinct wires,
unordered controls, rightmost acts first, N=2^n, any fixed
polynomial bound on the original words. No new physical
gates. The expanded conjugating marker T of Q217 is a fixed
permutation on three bits, implemented on the same wires.

## 1. Replace two letters, holding their intervening product

A public template lists involutions g_1,...,g_m. Its states
are binary words b, representing the displayed product of
g_i^b_i (left to right in increasing i). Ordinary words up
to a prescribed elementary length m0 fit the same template
by allocating one ordered list of all ordinary gates per
original slot, using blanks for any unused slots. Subsequent
templates will not require this expansion. No constraint
that exactly one gate per initial slot is on is imposed.

On an arc e=(i,j), i<j, propose to flip BOTH bits. With
G the intervening product strictly between i and j, accept
the flip as legal exactly when

    g_i G = G g_j.                                            (B1)

This equality is independent of the two bits themselves and
is equivalent to preserving the whole action. Let S_e make
the change when legal and hold otherwise. This is a fixed
involutive permutation on states. Use P_e=(I+S_e)/2; it is
the full conditional heat bath on the two bits because
neither single flip can preserve the action. Here every
g_i is nonidentity, including T. Choose public arcs with
positive rational weights, e.g. all pairs uniformly. For
now keep any additional moves separate.

This is **not** Q218's adjacent heat bath. It also differs
from choosing an arbitrary product in the middle; the two
toggles must satisfy (B1) for the actual middle. Computing
G on all points suffices. All probabilities use the bounded
rational drawing convention of Q217, with a hold in case of
exhaustion. The whole update uses poly(N,m) work with the
stated choices, no extra physical wires and no appeal to a
second spelling.

## 2. Repeatable comparison path with no sparse symbols

For template J=(g_1,...,g_m) put

    D(J) = reverse(J), T, J

in displayed order. A line consists of two consecutive D(J).
Start with all bits on the left block off and the right block
holding W^(-1) T W, with W the supplied J-word for C of
Q217. Append T outside the walk. Output action is C by
(217.1). For the next round the new template is exactly
the line followed by T, initially setting that last bit to
one. A walk need not preserve the symmetric form of any
block. All that matters is preservation of the action.

Here is a path to the root for **any** Z implementing the
same C, also using J.

1. In the empty left block fill Z^(-1) I Z, by turning
   on corresponding letters in mirror positions. Each
   intervening product is identity: the inner positions
   either are empty or already mirror one another. At most
   m moves.
2. Flip both centers. Between them the product is
   Z W^(-1)=I, so (B1) holds. This is a **single** legal
   move even if the two lifted letters in the Q218 device
   would disagree at N points.
3. Erase the now idle W^(-1) I W by reversing step 1.
   The Z spelling is active on the left. Fill the right
   block with Z^(-1) I Z, transfer the center and erase
   the left block in exactly the same way.

This uses <=4m+2 moves and 4m+2 slots, with only 2m+1
distinct arcs required. In particular it uses neither the
prefix tree nor the interval alphabet of the previous path.
It is a comparison path, not advice to the sampler. Using
all arcs makes every path step have probability at least
1/(2 binom(4m+2,2)) in the ideal kernel. It does not imply
an inverse-polynomial probability of following a whole path.
The subsequent [Q220 Section 1](../arc-balls.md) shortens
this to <=2m+2 edits: use the lighter of W,Z on the left,
and while the right is dormant flip only their differences.
This only needs equality of the conjugates.

For h=floor(n/16) rounds, m_(j+1)=4m_j+3. The starting
m_0 after the optional-gate expansion of Q134 is 2^o(n).
Thus the last cost including all literal T expansions is
2^(n/8+o(n)). The proof of [moving-bridge Section 2](
moving-bridge.md) applies unchanged to this new template:
a uniform o(1) bound on the TV distance between the line
laws at one common poly(N) time suffices for complete B,
by the product of those bounds over rounds and Q185 at
alpha=1/64. Every tape preserves the action regardless
of the comparison bound. All padding, verification and
small-size conditions are as there.

## 3. Exact spatial rule for every trajectory

At state b let H_j be the product strictly to the left of
position j, and give the position a name

    t_j = H_j g_j H_j^(-1).

An arc is legal exactly when its two names agree; this
follows by cancellation, including when its left bit is on.
A legal flip of name t conjugates every **strictly interior**
name by t, fixing all other names, including both endpoints.
Indeed the relevant prefixes have been left multiplied by
t; the name of the right endpoint is t and is unchanged.

As a consequence all disjoint, nested, and shared-endpoint
arcs commute as state permutations. In the shared-endpoint
case a legal arc might conjugate the other end of the second
one, but equality to t is invariant under that conjugation.
For strict crossings i<k<j<l the only interference between
two currently legal flips is whether their two names commute.
If they do, both orders give the same four-state square.
If not, either flip prevents the other. In the subspace
spanned by the two bit differences there are four points.
In this last case exactly three have the current product:
the fourth differs by the nontrivial commutator. Conversely
any connected three-state case has just this form at its
corner. Isolated vertices and lone edges are harmless.
This analysis includes flips illegal at the initial state:
every two-generator orbit is a connected part of such a
four-point square with the common product.

Thus the projections D_e=I-P_e have a particularly simple
local angle. On a square they commute, and on a lone edge
one projection is zero. On a three-state component with
center x they are the rank-one projections onto

    (delta_x-delta_(S_e x))/sqrt(2),
    (delta_x-delta_(S_f x))/sqrt(2).

Their inner product is EXACTLY 1/2. This removes the need
for an estimate of an arbitrary incidence matrix for a pair
of updates. It does **not** say there are only two relevant
neighbors of an update, as there were on a line.

## 4. A quantitative budget using actual conflicts

For a public arc set with rates c_e>0 use
H=sum c_e D_e and K=I-H/sum c_e. Work on one connected
component, with counting measure. For each b define a graph
on its legal arcs by joining strictly crossing pairs with
noncommuting names. Write A_b for the adjacency matrix.
For each oriented occurrence of a legal edge define

    d_(b,e)=F(b)-F(S_e b),         z_(b,e)=c_e d_(b,e).

Use the signs, not absolute values. Give each occurrence
a nonnegative budget r_(b,e) such that

    r_(b,e)+r_(S_e b,e)=1.                                    (B2)

The budgets are only for the proof, and may use either end
of the actual edge. The calculation of Section 3 gives

    ||H F||^2 >= (1/2) sum_b z_b^tr
                      (diag(r_b)+A_b/2) z_b.                  (B3)

Indeed the diagonal is exactly sum c_e^2 ||D_e F||^2
by (B2). For each unordered pair of arcs, drop all square
contributions, which are nonnegative by commutation. On
a three-state component only the center contributes to
2 c_e c_f <D_e F,D_f F>, and it contributes z_e z_f/2.
This gives precisely the off-diagonal part of (B3).

For example if these matrices dominate
g diag(1/c_e) for g>0 on the indicated components, then
H^2>=2g H since <F,H F>=(1/4) sum_(b,e) z_(b,e)^2/c_e.
The Markov gap there is at least 2g/sum c_e. An inverse
polynomial in N suffices: log of the component size is
<= (4m+2) ln 2. One may keep the positive square terms,
or restrict the forms to actual gradients, in trying to
deduce a rate. These inequalities are analytical tools,
not part of the sampling procedure.

An alternative, with **no whole-component bound**, is to
apply [moving-bridge (M4) or (M7)](moving-bridge.md) to
the actual operator. For instance under uniform arc choice
on a set of size d, each trajectory has hold probability
at least 1/2 and each legal neighbor probability >=1/(2d).
Taking the individual steps of Section 2 as initial paths
therefore gives pools of size <=4m+3 and initial unit-flow
cost <=4d(4m+2). The bound requires evolved flows, not
just these initial estimates.

## 5. Stronger moves, including all three-letter replacements

The local angle calculation has an extension that does not
depend on permutations at all. For a finite set of binary
sites take any common-action fiber X, with a value at every
legal state, and any fixed nonzero binary mask e. The update
S_e toggles the mask exactly when the result is in X. For
two distinct masks the component of a point in its four
translates by 0,e,f,e+f is an induced subgraph of a square.
In particular there is no four-vertex path missing its fourth
edge. Its only noncommuting case is a three-vertex corner.
Thus (B3) remains true, with an edge between e,f at b iff
b+e,b+f are valid and b+e+f is not. A putative overlap of
physical supports alone is not charged. Components may be
analyzed without enumerating the fiber.

Here is an explicit strengthened emitter. Code every
letter of the full Q217 alphabet by ceil(log2 |A|) bits
with unused codes forbidden. Include all masks supported
on at most three consecutive letters. Also include all
masks on any two sites, not necessarily consecutive.
This is a fixed polynomial-in-N dictionary at the stated
line lengths. Use a uniform mask and a fair activation
coin, verifying the complete product on a tentative edit.
One may retain repeated masks with the corresponding
rates. This realizes every adjacent three-letter replacement,
including the exact Q218 shortcut, and every two-position
replacement preserving the product with the actual intervening
word held fixed. In particular it realizes all of Section 2
with W,Z written directly over the alphabet, erasing or
setting a mirrored pair of equal letters by its two
code differences. The same template works again without
any growth in coding width. The public feasibility check
never queries a second spelling.

For comparison with using the full three-letter heat bath,
one may choose first a triple, then a uniform mask on its
3w code bits including zero, w=ceil(log2 |A|), then apply
the above lazy rule. Within a triple class of size h the
transition is

    (1-h/2^(3w+1)) I + (h/2^(3w+1)) E_class.

This follows by counting one mask per distinct destination.
Off-diagonal entries and therefore Dirichlet forms compare
within a factor 2^(3w+1) with the uniform full triple heat
bath. For two positions use 2w. This is a comparison of
local generators and their **global gap** on common
components, not an ordering of worst-case TV at a particular
time. Site weights and the common integer powers are
polynomially bounded. Use the direct letter encoding for
this variant, so there is no need to test whether an
optional-gate subword is in one-hot format.

## 6. What simultaneous mirror resampling actually accomplishes

For the minimal 2m+1 arcs there is an exact compression of the
state dynamics, useful for locating where to put additional
moves. Stay with the binary template of Sections 1-3. Starting
from the prescribed line, both blocks have mirror letters and
exactly one center is on. Write B for the fixed action of the
line before the held T, and put

    S_B={b : J(b)^(-1) T J(b)=B}.

In the active block write H_0=T and
H_i=g_i^b_i H_(i-1) g_i^b_i. The sequence ends at H_m=B.
An active mirror pair i is legal exactly when g_i commutes
with H_(i-1), since its intervening product is H_(i-1).
Flipping such a pair preserves the **entire** sequence;
all commuting sites are free, independently. At every
noncommuting site the bit is forced to zero for a constant
transition and to one for a nonconstant transition. An
unchanged H alone does not establish a free site.
Therefore a simultaneous update of all active mirrors is
exactly uniform on this sequence class. The same argument
with H_0=I makes **all** dormant mirrors free. Both are
implementable in polynomial work and erase their respective
choices in one pass without any orientation or depth loss.

The center flip while these are the only arcs is legal
exactly when the dormant code also belongs to S_B, since
switching changes which conjugate gives the whole action.
This yields a precise comparison for the parallel version:
refresh both sets of mirror coordinates completely, then
attempt the center with probability 1/2, and repeat. The
probability of a transfer per sweep is

    u=|S_B| / 2^(m+1).

Conditional on transfer the new active code is uniform on
S_B independently of the preceding active code. Couple two
starts in the same orientation with identical dormant draws
and transfer coins; after transfer a further mirror refresh
forgets the old active record. With a last fresh mirror
refresh after t sweeps the TV distance is at most (1-u)^t.
In the special case of different initial H-sequences the
bound is exact: without transfer the two active sequence
laws are disjoint, and the remaining parts have identical
law. Neither |S_B| nor an enumeration of these codes is
used by the emitter. The calculation illustrates why the
O(m) path by itself is insufficient: free independent
refresh of every dormant bit has not paid for the meeting
event. There is no uniform inverse-polynomial bound supplied
on u.

For the strengthened walk of Section 5 the two mirror
sequences are not invariants of the steps within a block.
In particular they need not even describe the state after
the first edits. The preceding calculation is not a
restriction or rate estimate for that walk. There one
can keep positive square contributions from crossing
updates in (B3), or pay the moving-line cost instead.

## 7. A constructive use of extra moves: close the corners

It is not necessary to bound the maximum number of conflicts
by two. Here is a different quantitative inequality, now
specialized to a dictionary M of distinct nonzero XOR edits
sampled uniformly, |M|=d. Use H=sum_(e in M) D_e. For every
actual undirected edge E={x,x+e} count the following
**incidences**, not all possible overlaps of supports:

* o(E): three-vertex corners containing this edge as one
  of the two legs, with missing chord (the sum of the
  directions is not in M). Count both endpoints as possible
  centers.
* q(E): three-vertex triangles containing this edge with
  all three directions in M and the fourth point of their
  affine plane **not valid**. Count once per triangle, not
  once per center.

The following lower bound holds on a component, using counting
measure:

    ||H F||^2 >= (1/4) sum_E [2+q(E)-o(E)] (F(x)-F(x+e))^2.  (B4)

To prove it, group the cross terms in (B3) by the underlying
affine two-plane, retaining the positive terms from the
diagonal. A full valid square contributes no negative cross
term, even when all three directions are present. On a
three-point plane with only two directions in M, use
ab>=-(a^2+b^2)/2 in the one corner product ab/2, charging
1/4 to each leg. With all three directions, each point is
the center for one pair of directions. For values a,b,c
the sum of the three contributions is

    ((a-b)(a-c)+(b-a)(b-c)+(c-a)(c-b))/2
        = ((a-b)^2+(a-c)^2+(b-c)^2)/4.

There are no other cross terms to pay; an edge contributes
1/2 its square on the diagonal. This proves (B4). In
particular, writing u=min_E(2+q(E)-o(E)), a positive u
gives Markov gap at least u/(2d), since
<F,H F> is half the edge sum. This is a genuine polynomial
rate if the inequality holds, however many closed conflicts
are present. One may use the signed difference of the two
weighted edge sums instead of a uniform bound per edge.

For example include, in addition to the nonadjacent pairs
and consecutive triples, the sums of every two of those
masks. This still has polynomial-size dictionary and each
trial still uses only a literal product check. **Every**
three-state conflict between the original generators now
contributes inside a positive triangle instead of an open
corner. No assumption on the initial spelling, intervening
action, or number of possible inactive configurations is
needed for this assertion. The same holds for any two
edits supported in a common three-slot window of the full
triple dictionary even without augmentation. In particular
the elementary three-letter change of Q218 can be made
directly without a path through an invalid intermediate.

There is a way to use extra three-letter moves as **alternate
paths** without adding a new dictionary level. For every
open corner with legs E and E' meeting at x, leave the
cross term in the form

    (difference(E)^2 + difference(E')^2
        - (F(y)-F(z))^2)/4,

where y,z are its other two vertices. For this demand choose
any probability mixture of paths from y to z of existing
edits in the same component. Charge to each edge on a path
the number of edges on that path, times its probability,
with repetitions. Let l(E) be the total charge from all
open corners. By Cauchy-Schwarz on each path one can
**replace** the bracket in (B4) by

    2 + q(E) + o(E) - l(E).                                   (B5)

Using just the two legs as the path gives exactly (B4).
Thus an alternate two-step route can move a charge to
other edges without increasing its sum. Full three-letter
fibers or extra nonadjacent pairs may provide such routes;
their effect is a congestion question about actual edges.
The paths are only for analysis. Unlike adding an actual
chord, a virtual route creates no new generator conflicts.

**First gap.** The added chords can themselves take part
in new open corners. To use (B4) one must pay those too,
or retain enough of the square and gradient information
discarded in passing to (B4). Closure under *all* additions
is not a polynomial dictionary in general. I have not
proved positive net charge or the moving-flow estimate at
the required times on all initializations. An isolated
three-state angle of 1/2 is proved universally; adding
all such charges as if each update had only two neighbors
would be incorrect. No claim of unrestricted B follows.
