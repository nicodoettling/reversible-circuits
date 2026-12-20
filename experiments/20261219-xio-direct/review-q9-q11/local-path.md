# One adjacent contraction suffices for comparison on the Q21 layout

20 December 2026. **Keep, partial; author proof.** [December B](../plan.md),
N=2^n, any fixed polynomial bound s(n) on positive n-wire NOT, CNOT,
Toffoli words. Rightmost acts first. This is not a uniform word law.
There is **no** depth, locality, gate-count discount, or communication
hypothesis on the source beyond the original polynomial bound.

**Proved:** after the auxiliary lift already allowed in [Q21](../balanced-pool.md),
all required equivalent pairs are connected in one polynomial-width
layout by poly(N,s) moves of **one fixed local type**. The moves hold
on the full register, with no initialized bits. Even the intermediate
descriptions are ordinary short reversible circuits. Neither a semantic
branch between two programs nor a replacement rule that compares
arbitrary equal tables is needed. **Not proved:** a useful short
publication with small statistical change at that move. This is a
reduction of the remaining construction task, not a new assumption.
Section 7 gives a direct graph version without the Q21 reader task.

## 1. Fixed layout and statement

Take Q21's h=floor(n/3), fixed rational 0<xi<=1/4 and
a=h+ceil(xi h/4). Use the same auxiliary 6a-bit registers as (21.3).
For each coordinate j of either orientation let W be the word for that
orientation, acting on x of length n. Use the auxiliary toggle

    z* += [W(x)]_j product_i d_i,                                (L1)

where d has a-u selector bits as there. Everything else is restored.
Bits not designated as inputs to a particular subroutine can be used
dirty; in particular 6a-2n tends to infinity linearly. This auxiliary
layout is only for the issuer. The output of December B still uses n
wires, not 6a.

Use, for example, (n+s(n)+2)^10 slots eventually. A slot is a
permutation supported on <=32 **wires** (not points), represented
canonically by its moved/dependent wires and local permutation
table. This is semantic support: drop irrelevant wires. Each slot
can be given a fixed-length positive NCT realization: use string
swaps on that support with one fixed outside borrowed wire (so
even a locally odd table is allowed, as in Q24 Section 1), then padding
with NOT pairs and the five-letter identity with >=6 slack, using
global wires if necessary. Finiteness of the bounded groups suffices;
one never enumerates long words on a growing register. Identity slots
are permitted. All initial layouts, wires and ordering choices are
fixed by public parameters and one input word.

The sole reversible move, in displayed product order, is

    (..., A, g, ...)   <-->   (..., A g, I, ...),                  (L2)

where g is one ordinary positive NCT letter and A and g together use
<=32 wires. Products here are canonical slot values. The rest of
the list, positions included, is unchanged. The support qualification
can simply be checked on the current two slots. In particular use
A=I for sliding a blank past an ordinary letter.

**Path theorem.** For any W,V of lengths <=s(n) with
[W(x)]_j=[V(x)]_j everywhere, the two layout words for (L1) below
are joined by <=2^O(n) poly(n,s) moves (L2). One can produce the
path within poly(N,s) work. Only the single output bit needs to
agree. For equal whole permutations one can also use any common
output subcube indicator instead of the bit. The construction uses
a pointwise proof tree, with only one branch being rewritten at a time.

**Convention in the proof.** We can use replacement of any constant
length fragment by an equal one on <=32 wires. Expand mixed controls
by NOT conjugations. Slide blanks next to the fragment and contract
its letters from the left by (L2), sliding each next letter over
blanks as necessary. Expand the other fragment in reverse. Both
contractions reach the same slot by canonicity. Only ordinary letters
and blanks are needed outside the contraction. Thus adjacent commuting
letters, insertions/deletions of inverse pairs, and conjugation of
one small gate by another are allowed. A long inverse pair is
inserted inside out, one letter pair at a time. Commuting a letter
through a long word below means adjacent commutations, or the
inductive proof given explicitly, never a new rule on that word.
Inverses of proof paths can also be taken at the fragment level:
invert each bounded equality before simulating it by (L2).

## 2. A short point marker

Use m+1 dirty bits b_0,...,b_m, a target t and read-only input bits.
Let A toggle b_0 by a predicate beta consisting of at most two
literals (possibly constant). For j=1,...,m let L_j add
b_(j-1) alpha_j into b_j, where each alpha_j is one input literal
or 1. Let D add b_m gamma into t, with gamma another literal or 1.
Set

    U=L_m ... L_1,     B=U^(-1) D U,
    H=[A,B]=A B A^(-1) B^(-1).

The two contributions of the original propagated b_m cancel. Toggling
b_0 changes that propagated value by beta times all the alpha_j.
Hence H adds beta gamma product_j alpha_j into t, restoring every
dirty bit. H has length O(m+1). The ordinary marker uses m=n, beta
and gamma both 1, each slot alpha_j testing one literal or unused.

We need actual local paths for this marker, not merely the resulting
identity as functions. A useful one-step unfolding for m>=1 is

    V=L_m ... L_2,   B'=V^(-1) D V,   K=[L_1,B'],
    H  <-->  [A,K].                                               (L3)

Indeed K=B (B')^(-1) and A commutes letter by letter with B'.
The new K is itself a short marker on b_1,...,b_m, with injection
L_1 and b_0 now read-only. This identity is just inverse-pair
insertion and commuting. The two occurrences of K can be processed
one at a time and refolded. Unfolding every level simultaneously
would not give the polynomial live length used here.

## 3. Moving through the dirty bits

Here is the detail needed to justify changing the order of the
controls. There is a local proof commuting H with either of:

1. A toggle of b_j, 1<=j<=m, controlled by at most two literals
   on external read-only bits and optionally b_(j-1) (at most
   two controls altogether).
2. A toggle of t by b_m times an external literal or 1.

Reserve a constant number of spare dirty bits outside the current
support. Induct on m, with m<=1 direct bounded equalities by the
marker formula. In case 2 and in case 1 with j>=2, the toggle
commutes with A. Unfold (L3) and apply induction on K and its
inverse separately. Formally conjugate the displayed commutator
by the toggle and insert cancelling toggle pairs at the factor
boundaries. This uses precisely the smaller claims.

For j=1 and m>=2 first show we can replace b_1 by a spare c.
Write p=b_0, q=b_1, r=b_2, u=alpha_1, v=alpha_2. The two-link
segment L_2 L_1 equals

    L (segment using c instead of q) R,
    R: r += v(q+c),        L: q += up, c += up.

Both sides add vq+uvp to r and up to q and preserve c. The two
outer factors each use two ordinary controlled flips, allowing
literal signs. L commutes through the suffix and D, so cancels out
of B. R commutes with A, giving H=R^(-1) H_c R by local moves.
To cancel this **remaining conjugation**, each letter of R targets
b_2, controlled by c or the now unused q and by v. The j>=2
case already proved for this m commutes it through H_c by (L3)
and the strictly smaller induction. This is why replacement of
scratch does not assume the very j=1 claim under proof.

The original j=1 toggle g now targets the unused q and commutes
with the whole B_c, since b_0 is only read there. Conjugation by g
sends A to A times an extra toggle on q controlled by beta times
the remaining external control if g reads b_0, or to A alone if
it does not. This follows by the binary difference in b_0 and
holds also for a negative literal. The extra toggle has <=3 controls
and can use a fresh spare for the ordinary two-control commutator
expansion. Its letters commute through A and B_c (only common
read-only controls, with signed gates treated as bounded fragments).
Thus the extra factor cancels from the commutator. Restore q by
the reverse replacement path. This completes the induction. In
recursive calls a spare need avoid only the current chain, controls,
and active toggle, not wires mentioned solely in the outside context.

## 4. Splitting and transporting markers

**Exchange adjacent alpha slots.** For p,q,r the three consecutive
dirty bits and u,v the two controls as above, the segment equals

    L (segment with v,u) R,
    R: r += (u+v)q,       L: q += (u+v)p.

Check by substitution. L commutes with the suffix and D. R
commutes with the prefix and A. This again leaves R^(-1) H_new R,
which Section 3 cancels since R targets r with predecessor q.
This proof does not silently identify two circuits just because
both restore their borrowed bits.

**Exchange alpha_m and gamma.** At the end L_m^(-1) D L_m adds
gamma b_m + gamma alpha_m b_(m-1) into t. Swapping the two literals
differs only by E adding (gamma+alpha_m)b_m into t. Factor this
out by a bounded equality. E commutes with the swapped three-gate
fragment as a whole (another bounded equality), with the preceding
links and with A. It therefore cancels in H.

**Split one unused literal.** Move an unused 1 to gamma. Replace D
there by D_0 D_1 where D_e tests the new input bit equal to e as
well as b_m. Writing B_e=U^(-1) D_e U gives B=B_0 B_1, so

    [A,B] = [A,B_0] B_0 [A,B_1] B_0^(-1)
           <--> [A,B_0] [A,B_1].                                 (L4)

The displayed equality uses only free cancellations and insertions.
For the arrow, each letter of B_0 commutes with the second marker
by Section 3: its links are case 1 and D_0 is case 2. Return both
sets of controls to the prescribed order, with gamma again 1.
Thus one subcube marker becomes the product of its two children.

**Transport a full point.** If g is one NCT letter on the n data
wires, move its at most three data positions to the last alpha
slots of the point marker H_y. Commute g through the injections
using (L3) until only those last slots remain. The base equality
g H_y g^(-1)=H_(g y) on that tail is a bounded fragment: it just
renames one fully specified assignment of the touched bits; beta
and all earlier constraints are unchanged. Refold after treating
each smaller occurrence separately, and undo the slot swaps.
This proves transport without a long controlled test as a primitive.

**Bounds.** Each induction above uses at most a fixed number of
recursive calls at the next smaller length, and at most polynomial
work outside them. In Section 3 the j=1 step uses a constant number
of j>=2 cases which each immediately decrease m. At most O(m+1)
letters per level are left around a child. Thus the time is
2^O(n) and the peak length O((n+1)^2) before fixed-slot padding,
also for a polynomial number of sequential exchanges. All bounded
identities used here fit 32 wires: even the terminal three-link
marker uses four chain bits, one target, up to three data controls,
two injection controls and one final literal. Other local identities
use at most two links, a spare replacement, or a three-control
expansion. Moving blanks in the fixed layout multiplies time by
at most a polynomial. No assertion about a rapid random walk is used.

## 5. Traversal between the two layouts

For the unselected toggle use the root word

    W^(-1) H_[y_j=1] W,

where H toggles an otherwise spare bit q. To rewrite the word for
an output subcube D, split its marker by (L4) on the first remaining
free coordinate. Insert W W^(-1) between the children. Recurse on
the two words one after another, replacing W by V throughout each
finished child, then cancel V V^(-1) and fold the V markers back.
At a leaf y use the transport moves to get H_(W^(-1)y).
If W and V compute the same **permutation**, this is exactly
H_(V^(-1)y); reverse the transport proof for V. Each step is local.

For just equality of the one bit, the corresponding output leaves
need not have the same preimage. Use the following layout from the
start. On n+1 data wires (x,r) put

    W' = W^(-1) CNOT_(j to r) W.

Then W' and V' agree as permutations on **all** data, since r changes
by the common bit F(x). Use the preceding root construction for W'
with the subcube r=1, on n+1 data bits and n+2 chain bits. Multiply
by CNOT from r to q. The resulting word T toggles q by
(r+F(x))+r=F(x). No clean value of r or q was used.

Finally let D be the fixed toggle of z* controlled by q and every
selector bit d. It too has a linear-length ladder using temporarily
available data bits, or use Q21's borrowed-bit recursion. Use
[T,D] for (L1), replacing the two occurrences of T or its inverse
one at a time. This gives one layout even on the just-bit promise.
The chain inside T may use the selectors as dirty bits, since they
are restored before D; n+1 data bits, n+2 chain bits, q, z* and
constantly many extra spares fit 6a eventually. The longest path has
O(2^(n+1)) tree nodes, each costing <=2^O(n) poly(n,s) moves. At
most one pending sibling and O(n+s) letters per level of the tree
surround the current marker proof. The total live length fits the
stated layout with room for blank manipulation. Blank positions
and all padding of a finished layout are canonical. This proves
the path theorem.

## 6. The one-move statistical task and the remaining gap

Here is a precise sufficient task for a bounded poly(2^a,s) issuer,
with no external premise. Use Q21's uniform affine injection J from
2a into 6a bits, ideal last-bit parity (21.1), literal five-state
length <=2^((1-xi)a) and whole-product check. Use the above fixed
layout as the description input.

* **Utility only at roots.** For the initial layouts (L1) give
  Q21's success >=2^(-c a) on >=1/100 of J with error <=2^-200
  and the required whole products, for all needed u and both
  orientations. The same candidate rule may fail on intermediate
  layouts. Include failure as an ordinary output symbol.
* **One contraction.** On any layouts related by (L2) on the same
  toggle table, require TV <=beta, negligible in 2^a uniformly, on
  (J, entire candidate including failure and any other public fields).
  It suffices to do this on the reachable layouts. Use the same rule
  on a layout regardless of which rewrite is being considered.
  There is no conditioning on success or on J. This is an open
  construction task, **not** a postulate.

Joining by the path bounds the full single-call TV on equivalent roots
by 2^O(n) poly(n,s) beta, negligible in N. The descriptions can be
given as fixed additional data. In fact one only needs the expected
conditional TV over J, which equals that joint TV because the J law
is common. In Q21 the change to conditioned injections costs at most
1/Pr(E), and the fixed preallocation has only poly(N,s) addresses.
Equivalently couple the root candidates at each potential address
given the common J there, using fresh couplings across repetitions.
Union bound on mismatches before any adaptive choices. Then use Q21
Sections 2-6 on the actual root issuers. Its utility and bounded
sampling estimates are unchanged, including the taped exact fallback.
Thus this would give comparison B with Q21's same-wire length and
finite exceptions. No hybrid candidate or intermediate spelling needs
to be printed as the final word.

**Tensor interpretation and limitation.** In transition matrices the
move is just contracting an adjacent pair on <=32 wires, with identity
outside. One can literally hide a *designated* move by contracting the
pair first, then using any routine on the resulting list. This does
not give one issuer law for all moves: choosing which pair to contract
can change the published list, and a uniformly chosen location covers
only one of many possible positions. Nor is the rank of the surrounding
product bounded by the local rank. Unlike [chunks](chunks.md), the
path does not require such a bound. What remains is to construct a
useful common short law approximately invariant under the single
adjacent contraction, not to find a decomposition of a general word
into low-communication pieces. Another sufficient formulation
is two routines first contracting all disjoint even, respectively
odd, neighboring pairs to their exact local tables, with a negligible
TV bridge between the two layouts on **the same input**. Each pair
is within one alignment, so the triangle inequality gives (L2).
For this formulation use exact tables on the union of two slot
supports (<=64 wires), in canonical form discarding irrelevant wires,
with fixed end padding; the uncontracted slots must not also be
passed to the routines. No such general bridge is claimed here.

## 7. Direct version with a graph toggle instead of a reader

There is an alternative sufficient task which avoids even Q21's
approximation and five-state requirements. Use registers x,y of n
bits and, say, 16 extra dirty bits. The initial layout for W is just

    G(W) = W^(-1) (product_j CNOT_(x_j to y_j)) W,
    (x,y,b) |-> (x,y+W(x),b).

Use the same slots, padded deterministically, recording each input
letter as one slot. The single occurrence of W on the right can
be read directly using the public length bound and padding convention.
For example allocate the rightmost s(n) slots to W with any extra
blanks on its right, and the leftmost s(n) for its inverse.

For equal W,V as permutations the graph layouts are connected by (L2).
Insert cancelling W W^(-1) pairs to separate the n conjugates.
Each central CNOT is locally convertible to the corresponding
one-literal H marker: unfold (L3), reduce each smaller K to its
elementary toggle in succession, and finish the bounded commutator.
Indeed in a suffix the injected predicate times the remaining
controls involves at most the preceding dirty bit and the one
actual input literal; all other slots are 1. Its toggle is at most
a Toffoli. Reverse this proof to expand. For target y_j the other
n-1 output bits and two of the extra bits supply the n+1 chain bits.
Apply the whole-permutation traversal from Section 5 separately to
each conjugate and reverse the expansion at its end. Rejoin using
V. The n copies during this traversal still fit the fixed polynomial
layout. This proves the claimed path with no condition on W,V except
the source bound and equivalence.

**Reduced task.** On this layout give a single bounded poly(N,s)
randomized rule outputting a positive n-wire word of the desired
public length or failure. At initial G(W) require, say, success
>=2^(-c n) for some fixed c, after checking the exact endpoint
and format. On a single (L2) step require negligible-in-N TV on
the complete answer including failure, uniformly on the required
contexts. Verification itself can be applied on every layout from
the common graph table by setting y and b to zero. At a root,
utility alone is trivial by reading W and padding it. The rule must
simultaneously have the one-step statistical property. No utility
or syntactic extraction at nonroots is necessary.

On the original input use at most ceil(n^2 2^(c n)) independent
attempts and keep the first verified word. With no success pad the
original word. Each single-attempt TV on equivalent roots is at
most path length times the one-step bound. Coupling all attempts
and charging exhaustion gives at most

    ceil(n^2 2^(c n)) 2^O(n) poly(n,s) beta + 2 exp(-n^2)

per actual publication. Multiply by the number of independent
calls. This is negligible in N, with exactness on every tape,
including on exhaustion. As in Q24 take the public length to be
the maximum of s(n)+6 and the target exponential for n>=2, using
fixed finite exceptions, empty at n=0 and the shortest spelling
at n=1. The auxiliary wires never occur in the output.

This last route isolates a statistical stability question on one
local gate transfer with a particularly simple root utility target.
It is **not** a proof of stability or a path among the original
unlifted n-wire words.
