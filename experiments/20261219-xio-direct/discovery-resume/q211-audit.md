# Q211: binary recursion and punctured outside merge

21 December 2026 on 146675c with direct drafts.
[Q211](../binary-transport.md), [contract](../plan.md).
**Verdict: keep at stated scope.** Proof review only. No
blocking error found; no independent implementation. This
checks the displayed arguments directly, not the attribution
or an external version of the color algorithm.

## 1. Winners and bounded operations

Fix the schedule, X, and terminal 2-group first. The raw
quantifier at a slot precedes its reply, which precedes the
next raw choice. In the action on two disjoint copies let
w=(g,k), z=(a,I), a^2=I. Raw choices I and a require
respectively

    w in K union zK,     w z in K union zK.

These are invariant together under w -> z w. For w in K:
if z is in K both tests hold; otherwise w z is outside K
and the second test is precisely z w z in K. Thus in both
cases the K part is J=K intersect zKz. Conjugation by z
normalizes J, giving exactly J union zJ. This also covers
z=I. The new group doubles J at most, **not** necessarily
K. As a boundary check on the first factor take K generated
by (12), z=(23). Then J is trivial and the winners are
<z>, not the six-element join. A mandatory step conjugates
on the first factor only, in the stated direction.

For choices aH do the mandatory sweep first. W contains H,
is closed by composing replies, and sits in HK. Thus
W=H(K intersect W) as sets, and counting gives the stated
index since H is contained in W. For a fixed reply b to h,
the condition is w in b^(-1) K h, a left coset of
h^(-1) K h. The group generated from the nonempty
intersections is exactly W. The constant alphabet bound
is used here. The terminal-offset recursion is also valid:
in the unrestricted winning group the inverse image of
uG under the second projection is empty or a single coset
of the inverse image of G. It need not be a group itself.
A reversed hit uses the unrestricted game, not necessarily
that same terminal coset.

The two-color solution in sL is t0 times the source-color
stabilizer on B. In the two-half recursion the restricted
solutions in each successful half-coset branch have the
same final right subgroup (inside L0). When both succeed,
t1^(-1)t2 supplies the other coset in the stabilizer
inside L. A primitive transitive 2-group image of size
greater than one in its permutation degree has a fixed-point
free central involution, hence degree two. This justifies
the maximal block step. The four half-size calls contribute
at most |B|^2 leaves; the intransitive split contributes
at most the sum of the two squared sizes. Compression by
image pivots preserves generation, which is all that step
needs. The diagonal on the square forces equality of the
two actions even for arbitrary outside coset offsets. No
recursive increase of the underlying square is required.

## 2. Orientation, punctures and physical output

For T=B R A, the outside table C=A P^(-1) B satisfies

    dist(C,R^(-1)) = dist(B^(-1) P A^(-1),R) = dist(P,T).

Use invariance under inversion as well as both side actions.
The relabelings (g,k) carry the graph of R^(-1) by acting
on its source by g and its target by k. On every retained
source in the new partial graph the transported old full
edge is forced. The error is at most b, not 2b. Connected
components are safe: compose the relabelings in traversal
order. Each winning strategy supplies a legal raw word
for the next one, and every intermediate partial graph is
the **same** on both incident edges. The composed image
therefore agrees on all the final retained sources, with
one b debit even if different groups or offsets were used.
The previous discrepancy e is carried isometrically by
this product. If b=1, two full bijections agreeing off
one source actually agree everywhere. If b=0 this is
exact. Edge-dependent deletions would not give the same
chaining proof.

Expansion by the actual adjacent letter from a witnessing
outside word preserves the full product before merging.
The final outside word is just the inverse target, so the
sum of the layer budgets bounds the actual mismatch. Exact
completion filtering does not automatically survive a
positive budget. The frontier cap is an additional condition
for this algorithm to yield comparison, not a consequence
of polynomial group operations.

The correction has action P R^(-1), appended in execution
order. With rightmost first, (a c b)(a c d) interchanges
a,b and c,d, and D E D E has the claimed cyclic orientation.
The two unused directions for the planes exist even at n=4.
For k=3 controls the split gives two subproblems of size 2;
in general the positive measures k-1 split to floor and
ceiling halves, with four calls per level. The 4 n^2
toggle allowance and the larger 1000 n^2 per changed point
are sufficient. The stated direct schedule counts visits,
not the number of enabled bits. For the Q209 alternative
budget the actual normalized gate expansion (up to 3m plus
translations if m counts mandatory gates), restoring P(0)
when using the origin, or count the expanded visits in m.
The public length is eventually Theta(N^(3/4)); the finite
and fallback conventions are as in Q209. No printed inverse
target is used.

**Open:** a polynomial frontier or adequate success rate
uniformly over the promised endpoints. Neither follows
from the subgroup and puncture proofs.

## 3. Section 5 addition: filtered outside trees

**Keep.** I checked the added Section 5 and read
probe_tree and tree_coset in [the code](../binary_transport.py).
The following are checks on the proof as written, not a second
implementation.

* The subgroup of self-solutions permitting a childwise
  identity matching really has index at most two. This
  uses the quotient of two interchange witnesses, not a
  presumption that the induced matching is unique. The
  self-group argument applies to the source with terminal
  restriction G. For the cross-entry with terminal uG the
  order is first inverse times second. Right multiplication
  of a hit by that self-group stays in the cross-entry.
* At paired edges a,b the pulled-back coset has representative
  (b,I)^(-1) rep (a,I) and subgroup conjugated by (a,I),
  consistent with the code. Every nonempty component is
  contained in the overall coset, so all listed generators
  and representative differences are in the right subgroup.
  Conversely they recover every component. The product
  over pairs of states works on the **unfoldings**; merged
  states impose no global equality of witness bijections.
  The finite probe routine uses a single successful terminal
  tuple. A general layered test with many accepting terminals
  initializes every successful leaf pair, or first coalesces
  those terminals. The offset is common along each comparison.
* Chaining with slack uses the common language at each vertex
  as well as the common partial graph. A word with error e at
  the initial vertex enters its tree by hypothesis; replies
  are in subsequent trees by construction. The final estimate
  does not retest every intermediate word at radius e.
  Independent languages on different incident edges would
  need another reason for that retest. See [the extension](
  filtered-reset.md) for a location-based invariant allowing it.
* In the monomial example the second-pass differences are
  absorbed with k=I. On a current support, later distinct
  monomials of at least that degree vanish, including for
  constant degree zero at the empty support. XOR shifts
  never alter the controls. In the four-point example, after
  U the intersection requires k commuting with U; at T the
  two possible first components k,U k have opposite parities.
  The surviving first component before adjoining T must
  preserve both pairs of the U partition and the set {1,2},
  hence is the identity. At S only I in {I,T} has its
  S-conjugate in that set. Thus the four unfiltered pairs
  and the filtered (T,I) hit are as stated. No general
  width estimate follows.
