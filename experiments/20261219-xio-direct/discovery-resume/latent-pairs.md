# Finding nonlinear middle signals without their names

21 December 2026 on 146675c with the experiment delta.
[Implicit pairs](implicit-pairs.md), [checkpoint](implicit-checkpoint.md).
**Constructive closure theorem. Conditional application to B.
Not a guarantee on every short endpoint.**

Use the December B contract, parameters alpha,l,b,L,h,m and
two projected sides of the implicit-pairs note, throughout.
In orientation X call r=(x,y0) the available part of the pair
and d the proposed missing l-bit block; interchange sides
for orientation Y. The training set consists of N **edges**
(x,P(x)), equivalently (P^(-1)(y),y). Everything here is over
F2. The point is to have two genuinely different representations
of a function on those edges. The second need not be printable.

## 1. A chain learned by intersections

Choose a polynomial-in-n list of available primitive bits A(r)
as in (I), with their total word price <=L. Also choose a
binary vector space B on the N training edges, given by a
polynomial-in-n list of public **tables**, not necessarily
expressions evaluable at an unknown address. For example take
the bits of the full y, and the forward and backward shifted
tables

    P(x+e_j),   P^(-1)(y+e_j),

their products on selected coordinates, or fixed public
compositions. One can restrict to some of these, or try
polynomially many choices of B. The table columns are used
only in elimination. No physical gate for P, P^(-1), or a
teacher is assumed. The dimension bounds on B below are
budgets for hidden signals, not ranks of P or of the law
on its spellings.

Start with S_0=0. At step i let D_i consist of one, the
primitive bits and a basis of S_(i-1), and all pairwise
products of those bits. Compute, on the true edges,

    S_i = B intersect span D_i.                                 (L1)

Preserve the previous basis and append a complement. Learn
each new basis element as a linear combination of D_i, with
public ties. Learn **all zero combinations** of D_i as
checks, evaluated before moving on. For this it suffices to
take a kernel basis. At run time S_i refers to the learned
values, not the table columns. Stop on equality, which is a
fixed point, or at a public stage bound. There are at most
dim B strict steps. Everything so far is polynomial work
in N,s with explicitly represented arrays.

At the last step use the available primitive and recovered
bits and their quadratic monomials as the coefficients in
(I), including a copy of each times each d_j. Fit all
vanishing combinations on the true graph by the kernel
algorithm of the implicit-pairs note. Include the earlier
checks, which involve no d. Count the resulting false pairs.

**Completeness in this model.** Consider any unreported
sequence of signals on true edges that lie in B, each given
by an arbitrary quadratic update of the primitives and
earlier signals. Any polynomial number of updates can be
grouped in a stage if they only use previous stages. For
the specified number of stages, (L1) contains every such
signal by induction. More strongly, at every candidate r
passing all intermediate checks, *every such way of computing
the signal* equals the learned evaluation extended by linearity
from its basis coordinates. Indeed substitute the induction
expressions into its quadratic update. The difference from
the learned expression vanishes on the graph, so is among
the tested kernel consequences at that stage. The same
proof applies to the zero signal. At a fixed point all
further quadratic updates in B are covered by the same
checks: substitution into the fixed basis is the identical
inductive step. This argument would not be justified by
recovering a vector space of training values and ignoring
how nonedges extend them.

In particular every candidate surviving the printed tests
satisfies every final equation of the above form in **any**
such hidden computation. If one computation gives at most
the allowed number of false pairs, so does the public fit.
No prior identification of the wires, gate positions, gates,
or linear combinations in B is needed. It also suffices
that different computations remove different false pairs.
This last assertion concerns exclusion of pairs, not
preservation of the parity of an arbitrary superset.

**Where a spelling would help.** If the true forward
calculation can be grouped into quadratic layers over
available bits whose nonprimitive boundary values lie in
B, then tests equating its final bits with y have no false
pairs. Apply the reverse statement to the reversed circuit.
It suffices instead to compute any family of equations
separating the graph. The original source indeed admits
quadratic updates, using the product of the two live controls
for a Toffoli. It does **not** follow that the live values
belong to any small public B. Taking all N-bit columns as
the space loses the implementation budget. No inference
from the number of hidden gates to membership is made.

## 2. Two literal implementations

For polylog(n) stages, all ordinary fan-in-two Boolean
calculations have polylog(n) depth over the primitive
probes, since each D_i has polynomial size. Use Q134 and
the conditional triple rules in [implicit pairs](implicit-pairs.md)
Section 5. This includes the final rank solve after computing
the coefficients.

For arbitrary stage count with dim B<=b-10 there is a
different implementation, avoiding exponential expansion
in the depth of the discovered formulas. A separate call
reads one desired coefficient or the AND of the intermediate
checks. All decisions taking a context and returning a
triple are on at least b local bits as in that note. On
a subset of at most 2^(dim B+1) local labels represent a
register of the basis bits and one output bit. Choose
the label of its all-zero state as o. The following
**permutation** U simulates the register from o, fixing
all labels outside the register:

1. Process each new basis bit once, toggling its label bit
   by its learned expression. It depends only on earlier
   basis bits and the context probes. For each old setting
   the operation is a disjoint list of swaps conditioned
   on the same shallow bit of the primitive probes, repeated
   over the untouched output bit. Hence the number of
   swaps for a fixed old setting is even. Split paired
   swaps into a constant number of triples with that control.
   One never calls a probe on the simulated label.
2. With the register filled, evaluate all needed earlier
   checks from their recorded old bits and primitives, or
   the requested last coefficient, into the output bit.
   To make each operation even, use an additional untouched
   register bit throughout, duplicating the register space.
   This also works for zero or one basis bit. Thus the
   actual register uses <=2^(dim B+2) labels. Each loop
   over all labels costs this many copies times
   poly(n) L 2^o(n). All actions are reversible on **all**
   initial states.

Here is explicit removal of the nominal zero input. Use
two spare labels a,b' and form U(o,a,b')U^(-1), a triple
on s=U(o),a,b'. On the labels encoding result one, take
the product of disjoint triples (j,t_j,u_j) with distinct
fresh auxiliary labels outside the register and a,b'.
There is room by the ten-bit margin. Commute the first
triple with that product using [A,B]=A B A^(-1) B^(-1).
If s is not selected they are disjoint. Otherwise the
result is (s,a,t_s). Conjugate back by U^(-1) on the
left, obtaining (o,a,t_s). Its inverse commuted with
(a,c',d') on two more fresh labels gives (a,o,c'),
independent of s. In the zero case both commutators are
identity. Affine relabeling gives any prescribed triple.
This uses only a constant number of copies of U and
its inverse, not a call tree on the previous stages.
Unconditional local triples use the same polynomial
implementation as Q134. No state was actually initialized.

This second variant multiplies the price of an (I) test
by at most 2^(b+o(n)), on top of L. The new savings in
the dominant joint completion term of implicit pairs
Section 6 is at least (3/4-7/32) alpha n-o(n), still
enough for the unchanged length and all the same public
verification, startup, fallback and comparison conventions.

The two surface tests (low depth or few stored labels)
are sufficient; the actual small signal bound may also
be checked on the produced expressions. In particular
unrestricted success does not follow from the formal
fixed point alone.
