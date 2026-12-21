# Product and frame closure: independent review

21 December 2026 on 146675c with direct drafts.
[Q222](../product-closure.md), [implementation](../product_closure.py),
[Q223](../frame-closure.md), [tuple routine](../frame_orbits.py).
**No blocking error found in the inductive witness, oriented
production or comparison claims at their stated scopes.** This
is a proof and source reading, not a run of the finite checks.
Use n-wire positive gates with distinct wires, rightmost acts
first; the conclusions concern exact selection under the caps,
not any mixing claim.

## 1. Product closure

At a node the upward object is the relation of (old action,
new action, new production) realizable using a represented
old subtree. After fixing one old production the child
relations are independent; their actual choices give full
old and new witnesses. At a *marked* pair of actions one
can replace the old and new witnesses **together** without
changing the accepted context. Thus forgetting which old
production yielded a new production is harmless provided
every compatible old-production join is revisited on descent,
as in ProductGrammar.step. The two scans use frozen tables.
Only after marking are the new records unioned in. New
mixed parses are legitimate recombinations, not necessarily
single legal edits. Inclusion of every reverse-path seed
and least fixed point monotonicity do give identical tables.

The Q222 edit list keeps the mirrored bits equal via each
ternary record and both indices synchronized via support
sizes. A dormant flip must enforce the specified center
token (a partial identity there suffices) already in the
upward scan. For an increment the residual double swaps
are adjacent after factoring out the old block products
on the two extremes; equality of the two residuals is
necessary and sufficient. The child count per changed
action before root filtering is bounded by the double-swap
class size. The shorter-mask path pays twice the lighter
weight plus the Hamming distance and 2r, hence <=2m+2r.
The dirty cascade changes the carried last bit by exactly
the product of the y bits; both conjugate low actions
really differ on 2. At the stack prefix the displayed
product C S_A yields S_A C T C S_A, as required.

Minor size convention for both notes: use O(l) nodes (e.g.
no unary internal nodes), or replace l in the record counts
by the number of nodes. Bounded maximum arity alone does
not exclude arbitrary unary chains. The indicated stacks
have linear size. The mathematical polynomial bound does
not require recursive traversal on a fixed Python call stack.

## 2. Frame closure

For (223.1) the graph pair action sends (x,y) to (h_R x,
h_L y); evaluation at the inverse pair uses the very same
mask because each cut group is elementary abelian. A point
stabilizer in the current subspace fixes the entire original
cell by commutativity with the full group. Traversal
relations generate that stabilizer by summing along return
walks. The minimizing strings therefore retain the full
coset given by the span of the stabilizer and differences
of tied representatives. Omitting empty cells is invariant.
Dependencies and loop edges cause no change. Source and
target transporters to the common canonical image add to
a transporter, with the computed stabilizer as directions.

The induction uses **expanded physical tables**. Every
representative of a production orbit is supported: extend
the exterior changes on each required child by identities on
its own interior, transforming the entire child witness.
At a shared cut the actions actually fed into the parent
are already specified. Child derivations made in separate
steps have no shared *latent* value of that cut to agree
on. Within one production or old/new edit the shared cut
is a single variable. These two statements are compatible.

In the forward pass orient the old tuple once; this fixes
all the old actions and carries the new actions along.
A row change beneath one child multiplies its old action
by a conjugate of one double swap; the estimate does not
rely on the centers themselves being sparse. Bounded arity
therefore suffices. For a mirror command test the prescribed
joint orbit and **copy** the actual middle subtree, including
all leaves. Equality of its action alone would not prove
two independently drawn middles identical; copying works
because the old middle is supported and unchanged. No
fresh production in it is needed. The exterior changes
of the joint tuple preserve equality above it. For the
row command use exactly the stated independent center-pair
tests even if adjoining. A stronger cross-pair guard would
need to be carried at the join.

In the downward pass any witness in a marked **pair orbit**
can be oriented to an already accepted exact pair by the
same exterior changes on both copies. Ancestor guards see
the same physical data. Marking all its children is valid.
This also justifies recursive selection by transporting a
production's product and applying that transporter to the
tuple with trivial interior changes. Selection is deterministic
with fixed ties, not necessarily global lexicographic
minimization. The path survives in identity frames. In
the shear example the paired shear segments have net identity;
their prefix shear frames transport all letters to blanks
while leaving the exterior unchanged. This proves equality
at initialization only, not a bound for unrestricted closure.
