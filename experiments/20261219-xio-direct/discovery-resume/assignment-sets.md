# Exact synthesis by composing sets of coupled assignments

21 December 2026 on 146675c with direct drafts.
[Q212](../coupled-blocks.md), [audit](q212-audit.md),
[checkpoint](assignment-sets-checkpoint.md),
[Q211](../binary-transport.md), [contract](../plan.md).
**Keep: exact constructive solver with different resource
charges. No universal polynomial bound.**

There is a use of the surviving coset that does not split it
into candidate words or enumerate its interfaces. Work in a
single copy of the group of still allowed assignments. Compute
the set of assignments separately for each entry of the
physical permutation matrix. Carry every dependence between
different blocks even through nonlinear products. Two large
continuation sets which are translates can share one node.
In particular one whole coset costs just one node per level,
even for a coupling that has no cheap processing order in
Q212. At the end descend to **one** actual group element.

## 1. Where the sets come from

Keep Q212's n>=4, N=2^n, any fixed polynomial source bound
h>=1, positive n-wire NOT, CNOT and two-control Toffoli with
distinct wires and unordered controls. Execution order below,
rightmost first in products. The inputs are the public table P
and a public coset rL as in (212.2), not the true assignment.
Use any Q212 block schedule with the corresponding printing
bound. The initial full product works as input too; a failed
interface test does not disqualify the current coset here.

One variable l ranges over L acting faithfully on m disjoint
copies of the N points. For a block i store

    E_i[y,x] = {l in L : l_i x = r_i^(-1) y}.                 (S1)

Each entry is empty or a single left coset in L. Use the
point transporter on copy i, e.g. Q211's color test with
one specially colored point on each side. In particular
we do not list the allowed elements of H_i or of L.
Compose adjacent runs U then V by

    E_(VU)[y,x] = union_z ( E_V[y,z] intersect E_U[z,x] ).   (S2)

Use the **same l** in the two factors, with no change of
variables. For fixed l there is one intermediate z, so even
the union is disjoint for that entry. This proves correctness
by induction, for any bracketing in physical order. Finally
take

    F = intersection_x E_full[P(x),x].                      (S3)

If F is nonempty, read any element from its representation.
The component tables of r l give literal blocks as in Q212.
There is no need to identify the original word, to sample a
path from a formal module element, or to hope the coset
representative works. The affine relaxation is never used as
a permission to accept. One may form E on ordered tuples
but a single point suffices for exactness of (S3).

## 2. A small representation with an effective equality test

Use Q211's bounded 2-group operations, on degree mN, including
coset intersection and membership. Make any chain

    L=L_0 > L_1 > ... > L_D=1,   [L_i:L_(i+1)]=2.

For example repeatedly choose a nontrivial orbit and use the
kernel on its two blocks, as in Q212 Section 7. No composition
series for a larger ambient group is needed. D=log2 |L|
is at most m log2(N!), possibly much larger than n but
polynomial in the input table size here. Fix representatives
of the two child cosets at each level.

A nonempty node at level i denotes a subset A of L_i.
Its children give a disjoint union

    A = union_e a_e A_e,                                    (S4)

with a_e in L_i, A_e a node in L_(i+1), one edge at
most in each coset of L_(i+1). The only nonempty terminal
is {1}. Use a separate empty symbol. An incoming edge or
an external handle may include any left shift. The product
of edge labels along a path in written order, preceded by
the external shift, is an actual member. Cardinalities
use addition and at most D+1 bits. The variables in (S1)
are group elements, not necessarily independent bits; no
commutation of these edge labels is required.

Identify nodes at the same level up to left translation.
Here are the exact operations to do so. For nonempty A,B
let

    Iso(A,B) = {s in L_i : s A = B}.

This is empty or a left coset of the left stabilizer K_A
of A. To compute it bottom up, try the at most two
bijections of the nonempty children, rejecting different
arities. For matched children e,f impose

    b_f^(-1) s a_e in Iso(A_e,B_f).

Indeed any translation must permute the two ambient left
cosets as units, and these conditions are also sufficient
by (S4). For each matching intersect the resulting cosets;
their union if nonempty is exactly Iso(A,B). Given one
representative s0 of the union, use the right subgroups
of the nonempty pieces and the differences s0^(-1) s_j
of their representatives to generate K_A. This is the
same elementary coset argument as in Q211, now on the
assignment group itself. The base case at L_D is trivial.
Compare each new node against previously retained nodes
of that level. When B=s A is retained instead, replace
any handle p A by p s^(-1) B. Cache pair results, including
the self-stabilizers.

For clarity, **a single coset vH in L never requires a
branching enumeration**. At a prefix p L_i the residual
set is L_i intersect p^(-1) v H, nonempty precisely when
it is a coset of L_i intersect H. Thus for each i use
one node denoting L_i intersect H. Construct its at most
two edges by intersecting with the child cosets; choose
any point in each nonempty intersection as edge label.
At the root use shift v. This gives (S1) directly. It
works also for H not normal in L. In general (S4) has
one node per translation class of nonempty residual
sets, since sharing a node necessarily gives that relation,
and the equality test implements every such sharing.

## 3. Boolean operations: avoid enumerating the shifts

For union or intersection of p A with q B factor off p.
The remaining operation is

    W(t) = A op t B,      t = p^(-1) q in L_i.

For fixed nodes A,B it suffices to do **one** recursion per
encountered double coset K_A t K_B. In fact for
t'=u t v with u in K_A, v in K_B,

    W(t') = u W(t).                                         (S5)

Test a hit on an earlier t by looking for

    u in K_A intersect t' K_B t^(-1).

The second set is a left coset of t K_B t^(-1).
The returned u is exactly the required shift. Do not
enumerate double cosets in advance.

On a miss, match the edges a_e and t b_f which occupy
the same coset of L_(i+1), by membership of
a_e^(-1) t b_f. For each match recurse on the two child
nodes with that relative multiplier, factoring out a_e.
For unpaired children keep the edge for union and drop
it for intersection. Empty handles are handled directly.
Compute a single (S4) result and apply Section 2's sharing
test. Remember its handle, including the shift, for (S5).
The computation terminates at the singleton group. One
can also do intersection of two known coset operands
directly by Q211.

For a fixed polynomial cap on the number of retained nodes
and distinct encountered subcalls (node pair, operation,
double coset), this is bounded polynomial time in N,m.
There are O(m N^3) external Boolean operations in (S2),
and O(N) in (S3). Every new subcall makes at most two child
calls. Scanning prior representatives, coset operations
and caching all node pair tests cost only polynomial extra
work. The depth D is not a branching exponent. On overflow
abandon the trial, not the mathematical coset. A bound on
nodes alone would **not** justify the time estimate: a pair
of nodes can meet in many inequivalent alignments.

One useful unconditional shortcut for this charge is

    number of alignments of A,B
       <= min([L_i:K_A],[L_i:K_B]).

In particular if one operand reads only k specified binary
coordinates of an elementary abelian group, every residual
of that operand has stabilizer index at most 2^k. This
also holds after a left shift. One can thus impose many
such local constraints on a compact running set, even when
the running set itself has few translation symmetries.

## 4. A nonlinear surviving system with large cuts in every order

This is a separation of the internal representations, not
evidence that a generic source yields this particular
coset, or that its permutation needs this synthesis method.

For sufficiently large n let s=ceil(n/4), J=2^s. Treat
s wires as a read-only address i in Z/J, and three other
wires as u,v,c. Use binary variables a_i,z_i for every
address. Consider these block actions:

    A: u += 1+a_i,     B: v += 1+a_(i+1),
    Q: c += u v,       Z: c += z_i.

Here i+1 is a cyclic reindexing of a table, not a change
to the input wires. In execution order take

    Q A Q B Q A Q B Z.                                      (S6)

This is a coset of the prescribed type. A,B,Z use table
shears in (212.1). For Q take a block whose read set
contains u,v but not c. The fixed representative enables
the four Q's, both pairs of constant-one masks and no Z.
The subgroup on 2J independent generators ties all four
A,B positions by the common a array with its specified
shift, and independently permits z. In particular for
each i the generator for a_i toggles both copies of A
at i and both copies of B at i-1. These are commuting
involutions on the **disjoint block copies**. There is
no assertion that the physical Q,A,B commute.

The two dirty read wires u,v are restored. With
alpha=1+a_i, beta=1+a_(i+1), the four Q contributions
add to

    uv + (u+alpha)v + (u+alpha)(v+beta) + u(v+beta)
      = alpha beta.

Take as target c += p_i for any public bit table p, with
no other change. One may take p nonconstant and of very
short description, e.g. one address bit. The exact
surviving system is

    z_i = p_i + (1+a_i)(1+a_(i+1))       for all i.          (S7)

There are 2^J realizations. No proper affine restriction
of these 2J variables contains all of them. Indeed in an
affine identity substitute (S7). For J>=3 the squarefree
quadratic monomials a_i a_(i+1) are distinct. Their
coefficients vanish separately (take the four-term
difference on the corresponding pair at zero), and then
so do all remaining coefficients. Thus Q212's filter
cannot force even one genuine tag constraint in this
independent presentation for any precision or tuple
order. For p not identically one the supplied representative
is not a solution.

In **every** processing order of the nine intact blocks,
just after the first occurrence of an A or B block there
is at least one such occurrence still unprocessed. Each
side determines the entire a array. Hence the cut in
(212.3) has width at least 2^J, regardless of the interval
budget. Splitting a large block into independently scheduled
bits would be a different interface; this is not a claim
about all refinements of the physical schedule.

For (S1)-(S3) use the chain fixing in turn

    a_0, z_0, a_1, z_1, ..., a_(J-1), z_(J-1).

Every nonempty entry of every partial composition for
one address i depends only on a_i,a_(i+1),z_i. Indeed
no block changes the address. Any intermediate point
with a different address contributes the empty set.
All partial unions in computing that entry have the
same three-bit bound. Thus these entries have constant
ordinary width (retain the values already read) and the
alignment bound of Section 3 is at most eight.

For (S3) add the constraints in address order. All rows
with the same address impose the same equation. Every
partial conjunction has constant ordinary width: keep
a_0 for wraparound, the most recently read a_i and z_i
until the next a bit arrives, and a failure flag. Test
only the equations included so far. The last condition
uses the saved a_0. Thus the normalized width is also
constant, by the residual description in Section 2.
At each AND one operand is still a three-bit predicate,
so no hidden enumeration of alignments is necessary.
Path descent returns an actual solution of (S7) in
polynomial time. The algorithm uses the block tables,
generators and P; the expansion (S7) is for the proof
of its size, not an extra relation supplied to it.

## 5. Use and remaining gap

The endpoint system need not be materialized on all N^2
entries simultaneously. One can try different bracketing,
rows, subgroup chains and orders of AND, always under the
two caps. For the direct Q212 block schedule, if a trial
returns a member, read each block from its table, verify
the complete P and use the exact n-wire printing and
padding of Q212 Section 7, with public length

    max(floor(N^(3/4)), 1000 m n^3 2^s + h + 6),
    s=max(2,ceil(n/4)).

Use the finite conventions there. A successful deterministic
trial selected by public ties gives identical output for
equivalent spellings including unequal lengths, given both
spellings and polynomially many fresh calls. On overflow
of all trials use the padded input only for every-tape
correctness, not a comparison conclusion.

**First gap.** For arbitrary promised tables I do not have
a choice of chains and evaluation orders controlling both
the number of residual translation classes and the number
of relative alignments. In particular long physical runs
can make a single row predicate depend on many coupled
variables. The example proves that the two costs need not
follow the Q212 cut widths, not that they are universally
polynomial. Unrestricted B remains open.
