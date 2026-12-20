# Q108 exact probes: independent implementation review

20 December 2026. **Keep, proved at the stated implementation scope.**
[Q108](../exact-probes.md), Sections 1-5. A literal positive same-wire
NCT conversion, rightmost acts first, no initialized state. I find no
blocking issue in (108.1). Two wording details and a smaller cluster
bound follow. No experiments.

## 1. Pinning, incidences and support

* Lines 25-43: extend the linear part of the affine injection by a
  complementary basis and adjust its bias at the pinned pattern.
  Relabel the *completed* conditional action by conjugating on the
  pin wires; this does not change the external predicate. For r<l
  use a separate triple of l-bit labels at each extra setting, with
  the required three r-patterns and the same extra bits. For r>l
  the first conditional action preserves the extra pins. A fixed
  second triple confined to their required setting shares just one
  moved label there when the predicate is true. The commutator
  below gives a known r-triple, then conjugate. Fixed triples on
  any >=4-bit subregister use [Q24](../orbit-copies.md) Section 1
  with borrowed bits restored; these work identically in all outer
  contexts. For n=3 a Toffoli with NOT conjugations swaps an edge
  of the cube, so even this startup case admits all triples.
* Lines 47-62: take s to be the **least** power of two above the
  threshold (or any fixed eta-dependent choice). The shear uses
  <=n-1 CNOTs, since t_j=0. For a moved point the N/2-1 choices
  of t biject to possible partners. The expected same-row count
  is <=(N/2)(s-1)/(N/2-1). Thus O_eta(1) rows suffice for exclusion.
  Excluding them from V itself would not be justified.
* Lines 64-101: a possible defect has at most 2(1+s^2)sJ possible
  neighbors, since another edge needs an endpoint within distance
  two. The connected B-set count follows by a depth-first tour.
  Per trial every <=2B evaluations are independent by the isolating
  monomials (products of literals). The sum of the graphic ranks
  satisfies B<=r(r+1)/2<=r^2, so the probability is at most
  2^sqrt(B) N^(-4), including the floor in p. Conditional expectation
  is exact: each event after a partial assignment has probability
  zero or two to minus the remaining rank, with polynomial bit
  lengths. Thus the original component and trial counts hold.

**Line 121 (resolved during review):** the revised "a participating
row" is the needed qualification. A nonparticipant, in particular an excluded
row, can contain a partner without having a defect. For distinct
participating rows R,S, the only possible intersections between
R union V(R) and S union V(S) come from cross-pairing, by bijectivity
and involutivity. Such an intersection is precisely a defect.

For triples P,Q meeting only at a, [P,Q]=(a P(a) Q(a)), since
P Q P^-1 replaces a by P(a) in Q. In an isolated participant the
moved images are outside the row, while fixed b,c are not in L0.
Thus a moved gives disjoint first supports and no Y; a fixed gives
(a V(b) u), then (u a v). The net product cancels in the latter
case, with no remaining external action. A defective participant
can affect only its six labels and V(a),V(b),V(c) in the **net**
color word. Consequently every cluster is invariant even when
partners lie in excluded rows. The union of supports across all
trials misses a common anchor per row: <=6+3*2(B-1)=6B<s positions
can occur there. This uses endpoint rows of defects, not the
number of all neighbors. A cycle of length d<=sH becomes cycles
of length d/gcd(d,4^v0), odd. The power is 1 mod 3. Restrictions
to any invariant subset are even because it is a union of cycles.

**Shorter literal proof at lines 112-119.** Use triples directly
on five local labels. For a desired (a b u) on AND, commute the
two child predicates implemented on (a b c) and (a u v), with
fresh distinct c,v off the desired triple. For NOT multiply an
unconditional triple by the inverse child. At a literal append
the tested bit with its required value to the three patterns and
use Q24 on that subregister. The same five labels can be reused
at every node, since the *entire* child action is prescribed.
At binary depth D this costs O(4^D) times the leaf cost, polynomial
here. This dispenses with the 5-cycle conversion entirely.

## 2. Smaller clusters, constructively

The following replacement of Section 2 reduces B to ceil(2/eta)
and permits H=8B. Keep p, J=2B+1, the original defect edges,
and choose s as before with the new B. Mark for an edge only
the two endpoint rows plus the rows containing the three V images
of a,b,c from each endpoint. Include excluded destination rows.
This is a fixed subset of the old marks, so the degree bound
above survives. The Section 3 support proof uses no other marks.

Forbid just connected B-sets of proposed defects whose edges
**in each trial separately are a forest**. Each such event has
rank B and probability 2^(-pB)<=2^B N^(-2); the expected total
is o(1). Use the same polynomial colors and conditional fixing.

In the realized graph replace each trial's defective edges by a
spanning forest of each nontrivial connected component in that
trial. This is a proof device, not a change to the trial word.
Every endpoint is retained. The edge marks within each such tree
form a connected family and their union is unchanged, since the
mark of an edge is the union of two fixed endpoint marks. Hence
also after taking intersections across trials the connected
clusters of marked rows are unchanged. Any cluster with >=B
retained edges would contain a connected B-set of retained
edges, forbidden above. So there are <=B-1 retained edges,
<=2(B-1) endpoint occurrences and <=B-1 faulty trial indices per
cluster, even if the original edge count is larger. Each retained
mark covers <=8 rows, proving H=8B. This preserves the anchor,
majority and powering arguments. It improves constants, not the
asymptotic exponent in (108.1).

## 3. Finite word and global selection

Lines 155-193 work. In the simplicity argument, for a permutation
g moving a and fixing b,c the second commutator is
(g(a) b c)(a c b)=(a g(a) b). There are two fixed points after
the first support reduction since m>=8.

One can omit the small-product induction. For the selected
surjection phi onto A, **each** other kernel K after removing
duplicates has phi(K)=A: otherwise simplicity gives K contained
in ker phi, impossible by index for a small image, or forcing
equality for another surjection. If two normal subgroups map
onto A, the subgroup generated by their commutators lies in
their intersection and maps onto the perfect group A. Induct
over the finite list, small images included. This gives exactly
the word interpolation used, independently of the coordinates
chosen on each component.

Lines 197-274: a projection injective on the component supplies
the independent row alternating groups. The image of each row
under each current permutation meets that row at an anchor.
The overlap argument then joins every edge, giving the whole
alternating group; powering was needed for containment in it.
After each stage every updated permutation is either unchanged
or G on each former component. Thus the partition only refines,
new singletons are already correct, and evenness on all subsequent
invariant subsets persists. All corrections at a stage use the
same pre-stage tuple. Generation, left preference and equality
majority are automorphism invariant tests, and the prescribed
outputs are equivariant. On smaller components the finite word
returns identity regardless of their local generator relations.
The balanced tree avoids repeated sequential substitution. Even
the preliminary leaf filtering may be omitted: feed raw tuples
to the first merges, which already check generation, or directly
to the root in the one-leaf case.

Finally, with H fixed, there are O_eta((n+1)^(H-1)) projections.
A constant maximum word length per node raised to O_eta(log(n+1))
is polynomial, and H successive stages retain a polynomial factor.
The initial 2^p colors, constant powers, literal inverse by reversal,
and individually appended excluded triples therefore fit (108.1).
No cluster-membership circuit or clean wire is implicit in this cost.
