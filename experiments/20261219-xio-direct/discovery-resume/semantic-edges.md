# Install common semantic columns and pay for one local operand at a time

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](semantic-edges-checkpoint.md), [Q180](
../span-certificate.md), [Q179](../private-spans.md),
[Q178](../span-noise.md), [paired streams](
../review-q9-q11/i1-histograms.md) Section 5.
**Unconditional forward construction and sufficient
local identities. The requisite structures on arbitrary
inputs are not established.** No computation on either
side needs the other description. No analysis of an
underlying computational problem.

## 1. A semantic space available on both sides

Keep the [December B](../plan.md) target for any fixed
polynomial bound on positive distinct-wire n-bit NCT
words, N=2^n, rightmost gate first. This note concerns
the scalar only. Take h>=n/4 (or floor(n/4) for the
specialization), M=2^h, q=2^ell and the parameters
of Q179 Section 4. In addition to the required bit f
allow a list S of Boolean functions of the address
which have the **same values** on the two descriptions
in the comparison. Include f in S. Their evaluations
must be by fixed public circuits on the encrypted
description bits and address as in Q178; their true
values need not be public. Use the actual common
evaluation depth d with d log n=o(n), and pay for
all the circuits and their printed bit columns.

Use the **first** gadget block. For track i, function
s in S and 0<=b<ell, let y_isb(z) be column b in
that block. On a populated track, for the key k_i,

    k_i y_isb = 2^b s + e_isb  mod q,
    ||e_isb||_infty <= E=2^(2 n^2).                           (A1)

The initial key coordinate is one. The integer e_isb
is obtained by the ordinary forward error recurrence,
not by anything on the other track.

Choose the list of b's starting at 0, with steps
floor(n^2/2) (at least one), shortening the final
step to end at ell-1. Thus there are O(n^2) positions.
For each i,s and such b include the canonical digits
of y_isb in the public Y. Allow also extra public
columns at the usual cost. Only the active side uses
the witnesses h_b that put the appropriate multiples
of the key coordinates on its digits, suppressing
the indices i,s. Use h_(ell-1) for the f reader.

Give Q179 the following **private** generators on
the selected side for every s:

    witness                        small lift
    h_0                            s + e_0
    2^(c-b) h_b - h_c              2^(c-b) e_b - e_c
    2 h_(ell-1)                    2 e_(ell-1).                (A2)

Use one middle line per consecutive b,c. These are
exact congruences from (A1), and the lift heights
are <=(2^floor(n^2/2)+1)E+1 < H=2^(3 n^2)
eventually. The larger signals in the middle cancel
before taking this bound. The last line has no signal
mod q. Working backwards **over the reals** gives
every e_b and then s. Conversely all the lifts are
in their span. Consequently with U=col_R(Y),

    P = U + span_R S,
    V_i = P + span_R { e_isb : s,b as above }.                 (A3)

P is the same on both sides in a genuine comparison.
This construction does not use matching intermediate
visit predicates or any hypothesis on how internal
errors propagate beyond their actual height.

### Public restriction and enlargement

One can carry out (A1)-(A3) independently on each
cell D of a common **public** address partition.
Use Y columns multiplied by 1_D, and the same
witness list with those gated digits. The final f
coefficient is the sum over its disjoint cells.
Every S column and error now also occurs separately
on each cell, extended by zero. The public partition
may use the public arrays and must be fixed without
the active position. For instance use any fixed first
a input bits. Different systems of public masks can
also be used: run (A2) separately on each, retaining
one actual partition to issue f. The span statement
then uses all corresponding masked columns. An
additional public Boolean mask p can thus supply p s
to **both** spaces for a cost of O(n^2 m0) extra
digit columns per s. Its own masked errors must
still be charged.

## 2. Operand-local comparison, with no global rank test

It suffices to prove e_isb in P separately for
each side and each retained operand. For a mask
use the following argument on the restricted
address set D. Select any real space P0 there
whose zero extension is contained in P, and
integer address rows l spanning its annihilator.
For this *single* y=y_isb require

    l y=0 mod q entrywise,      2^b l s=0 mod q,
    E ||l||_1 < q.                                              (A4)

Then l e_isb=0 by (A1) and integrality. Thus this
restricted error belongs to P0. In particular P0
can be the span of a chosen public label dictionary
and selected common semantic columns, without
including the digits of **any other** operand.
Even for the current one only the indicated
vector congruence is needed. A sufficient way
to arrange it is an actual public additive
formula mod q for y in the chosen public labels.
One can instead take the current digit columns
themselves in P0 to make this part immediate.
The relevant height is E rather than the larger
H in (A2). This proof need not give a single
set of rows killing all of V_i.

If these conditions hold for every retained
operand, (A3) gives V_0=V_1=P and both reader
errors belong to P. This uses Q179's common-space
step directly. In the two-genuine experiment
charge the probability of missing the sufficient
certificates in place of p_space in (179.10).
No new printing or acceptance check on the true
histories is part of the proof.

## 3. A constructive source of the address relations

Here is a local rule allowing jointly distinct
address rows, many public coordinates and arbitrary
orders of the semantic labels. Work on one D
and one operand at a time. Let lambda(z) be a
common semantic label, such that all its cell
indicators on D belong to P, and s is constant
within each cell. Write p(z) for a row of public
features whose columns on D also belong to P.
Take P0 to be exactly the combined span of the
cell indicators and p. Use this rule when y is
an integer linear combination mod q of the p
columns and cell indicators, with vector-valued
constant coefficients. More generally, just
verify the first congruence of (A4) for the
relations constructed below.

In each nonempty lambda-cell join the addresses
by any tree. Orient the edges arbitrarily and
write

    d_e = p(z') - p(z)              for e:z -> z'.

These are **differences within semantic cells**,
not differences of the two encrypted tracks.
Suppose there is a graph of types, allowing
parallel edges and loops, associating a type edge
i(e)->j(e) to each tree edge so that

    d_e = a_(j(e)) - a_(i(e))                                 (A5)

for real row vectors a_i. Require the map taking
the directed type incidences to the d_e to be
injective on their real span. A sufficient case
is affine independence of the a_i. Another is
independence of the translated differences on
a spanning forest of the type graph. Dense and
large a_i cause no norm charge.

For each non-forest edge take its fundamental
cycle in the type graph, with signs, using the
single-edge cycle for a loop. Lift the coefficients
on that cycle back to the corresponding address
tree edges, replacing each by the signed row
unit(z')-unit(z). These are the desired relations.
Their 1-norms are at most twice the number of
tree edges, hence <=2 M, independent of public
rank. They kill the semantic cell indicators,
and by (A5) also p. They span the annihilator:
tree incidences give a basis of all rows summing
to zero in each cell (remove one leaf at a time).
In those coordinates killing p is precisely zero
type incidence by injectivity. Subtract the
fundamental cycles to remove all non-forest edges;
a circulation supported on a forest vanishes
again by deleting leaves. This proves completeness,
including empty forests and repeated rows.
Eventually 2 M E < q, as required.

**Concrete tags.** Give a public label a one-hot
dictionary. If on each selected address edge
only one of several label fields changes, d_e
is a difference of two unit vectors in that
field; take one type vertex per (field,value)
and a loop for zero change. No assumption of
independence across labels is needed. Hence it
suffices that each semantic fiber be connected
by such legal coordinate changes. With just one
public label the rule always applies, but this
helps the price only when the label bank is
affordable. With many labels a Cartesian product
of the label domains inside a fiber is sufficient,
not necessary. For example, take all bit strings
of weight at most t within a fixed field cube.
They connect to zero by single-bit deletions;
the construction charges the individual bit
columns, not all strings. This is an incidence
example, not a claim about a populated array.

### Local rewrites in place of one-label moves

More generally choose independent move vectors
from the tree differences. Suppose the remaining
tree differences can be ordered so that each is
the sum of at most b signed earlier differences
(repetitions allowed, empty sum for zero), or
more generally has a cleared relation of 1-norm
<=b+1 with nonzero coefficient on itself.
Lift those relations to tree incidences as
above. They have 1-norm <=2(b+1) and span by
triangularity. No accumulated norm for expanding
a move all the way to the independent moves is
needed. Thus simultaneous changes in several
fields are allowed whenever other actual edges
realize the component moves. This is Q180's
local principle applied to *intra-cell differences*
of a **single operand** after (A2).

## 4. Specialize to the two edits

Use the W pairs of bit streams with the public pin
of [I1 Section 5](../review-q9-q11/i1-histograms.md).
Write y for the result of pinning x and define

    n_ab(x) = number of rows with (U(y),V(y))=(a,b),
    lambda(x) = (n_00,n_01,n_10,n_11).

One can use only n_11 instead. The true answer is
the parity of n_11. Use f and the one-hot predicates
of all labels lambda as S. The number of labels is
at most (W+1)^4=2^o(n). All are common across a
transposition of complete pairs at the explicit
leaf: on reachable queries there the multiset is
unchanged, elsewhere no values change. At cursor
advancement even the ordered pairs agree after
the pin. Nothing here requires agreement of
evaluations on unreachable raw inputs, equality
of generating seeds or equality of intermediate
states at adjacent cursor layouts.

Use a single fixed evaluator with the frontier
slots, cursor and explicit bits encrypted in a
common layout. Its track input is charged once
in the Q179 ordinary changes; all the queries
below are just public evaluations on these same
arrays. For each of the four possible values,
form the per-row conjunction and count by parallel
triples and final carries, followed by equality
to the prescribed bin sizes. This adds O(log(W+2))
depth to the stream evaluator, preserving
O(sqrt(n) log^2 n + log(W+2)) and d log n=o(n).
Use (A2) on every indicator, rather than assuming
that a polynomial of several elements in a real
span is in that span. All costs apply to each
fixed pair of inputs, not merely to a random
choice of stream roots.

One may also use a histogram profile at several
fixed public images of x, e.g. x and the result
of toggling some chosen single bits **before**
the common pin. The two edit invariances hold
at each such image. With t images including x,
the number of classes is <=(W+1)^(4t). For
t log2(W+1)=o(n) and polynomial t, all one-hot
indicators fit the same subexponential term budget;
the additional conjunction uses O(log(t+1))
depth. This is a way to change the grouping of
addresses without using a private cursor in a
public decision. Relations must still be proved
for every new operand of the enlarged list.

**Concrete local criterion.** On each fixed D
and for each individual i,s,b take p(z) to be
the m0 binary digits of y_isb(z), taking a
separate field for each bit. The necessary
mod-q representation in Section 3 is tautological
with the gadget weights. The local criterion now
concerns differences of that one public row
inside each common histogram fiber, not a row
containing the two whole tracks and all lifts.
For example, the single-bit-move rule, or the
rewrite rule with 2(budget+1) E<q, suffices.
There is **no claim** that the actual digit
tables have such a rule. The pin itself only
gives repetitions of identical rows and does
not certify the other relations.

## 5. Price, including separate public cells

With just one D and the stated subexponential
profile size, both tracks together have

    w_local <= 2 m0 |S| (2+ceil(ell/floor(n^2/2)))             (A6)

digits, before extra public labels. This and
the size of the private lists are 2^o(n).
The scalar reader needs the canonical low bits
of the modular products, integer totals and
the final interval test just as in Q178.
Unchanged, its total cost here is 2^o(n).

There is another regime with many disjoint cells.
Take all assignments of the first floor(alpha h)
address bits, 0<=alpha<1 fixed, giving B0 cells.
Use separate digit columns gated by the cells,
and optionally pad each cell to a common w_local.
Q179 Sections 1-3 use polynomial-size arrays;
the bound w<=2^floor(h/8) in its **application**
is sufficient for its dense printing estimate,
not needed by the finite sampler. Here the
public width B0 w_local is still poly(N) for
w_local=2^o(n), and r<=M, E,H,X,zeta are
unchanged. The upper bound (179.1) is <q/8 on
every tape and 4 M^2 H/X is negligible in N.
The cap on list lengths and fresh bits can be
fixed using B0, |S| and the public dimensions.

At x, just one cell can contribute to the
printed modular sum. Select each bit of the
corresponding coefficient by an XOR of the
disjoint cell predicates with constant bits;
cost <=B0 poly(n) as a five-state bit via
the same-involution implementation in Q167.
The operand bits are the original public
programs, omitting the now unnecessary cell
indicator. Even cell-specific operands of
uniform bit cost 2^o(n) can be selected in
B0 2^o(n) by disjoint gating. Thus the literal
cost for one issued scalar is

    B0 poly(n) w_local^(23/5) 2^o(n)
       = 2^(alpha h+o(n)).                                     (A7)

The w_local literal-price exponent is the
integer total of Q167 Section 4, not a power
of the *global* width. All summands are counted.
This changes no value or public comparison:
the program is deterministic postprocessing of
the same full issued coefficient vector and
public arrays. One can take any fixed saving
xi<1-alpha for large n. For overlapping masks
or many profiles charge their total active
local width or use the original dense cap;
the disjoint selector argument alone does
not apply to overlaps.

If the sufficient per-operand comparisons hold
jointly outside a uniform negligible exception
in the two-genuine experiment, use the whole
coefficient cost of Q179 (179.10), with that
exception as an upper bound on p_space. There
is no multiplication of the ordinary term by
the number of columns or cells: the whole
input track is changed before deterministic
reuses and the active side supplies every
private witness. The conditional implication
uses the stipulated ordinary comparison only
at its required enlarged sizes and retains
both source descriptions. The I1 handoff has
its own multipliers (H'), endpoint repairs
and dependencies. This is not a new verification
of those transfers.

## 6. First gap

The local identities need a structural source
for the actual operand tables. Smaller blocks,
an identical histogram, or a generating list
for the public rows alone need not supply it.
If the type vectors in (A5) have extra linear
dependencies, their graph cycles alone can
miss necessary annihilators; if a semantic
fiber is disconnected the tree proof cannot
ignore the missing edges. The true histogram
row is included by the ladder, not used to
choose any public layout. Neither a uniform
bound for the two edits nor unrestricted
comparison B has been obtained.
