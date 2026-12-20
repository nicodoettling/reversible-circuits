# Exact local stability by algebraic changes of coordinates

20 December 2026. **Keep, partial; author proof.** [Q35](../local-matrix.md)
Section 4, not a path audit. This gives a different, deterministic
normalization and a restricted amplification rule. A cut may allow
transfers on **all h bits**, with unrelated rules at adjacent cuts.
Even the exclusive address sets at two successive cuts may together
fill the address space. The change for allowed transfers is zero.
This does **not** give negligible change for the unrestricted Q35
move schedule.

## 1. Statement

Use the Q35 scalar conventions for [December B](../plan.md), including
N=2^n, n/4<=h<=n-3 and fixed matrix dimension w=50. Write X for
the h-bit cube, G=GL(w,2), and M for the unital algebra of all binary
w by w matrix functions on X, with pointwise operations. A list has
s=2^o(n) slots and ordinary matrix product A_1 ... A_s in this order
(rightmost acts first). Allow each A_i to belong to a public menu of
invertible matrix tables of size poly(N) **in number of options**,
enumerable with their full tables in poly(N) work, with known short
whole-product bit readers. For Q35 simply take all two-position
slots including constants: the number is poly(h) at fixed w.

For each internal cut i prescribe a unital binary subalgebra C_i of M
with a basis obtainable in poly(N) work. Require a deterministic
poly(N) algorithm reading the **given full table** of any element
of C_i and producing whole-product programs for all its bits.
Suppose the lengths, also for the menu readers, are bounded by

    2^((1-xi)h+o(n))                                               (A)

for a fixed xi>0. The menus, algebras and choices of all algorithms
must agree on compared data, e.g. fixed in advance or computed from
the common total product only. Section 4 gives explicit examples,
not a postulated issuer.

**Claim.** There is a deterministic normalization of the whole list,
with price (A) including the final reading of the product. It is
identical across any two lists of the same total product whose
prefixes P_i and P'_i satisfy

    P_i^(-1) P'_i in C_i    for 1<=i<s.                             (B)

In particular (35.1) at cut i changes only P_i, to P_i g. It suffices
that g belong to C_i. Different transfers at that cut need not commute.
The result is exact at all addresses and on all five states; it uses
no assumptions and does not rely on a comparison only of separate
slots. This concerns the Q35 scalar step, not a new unconditional
outer composition theorem.

## 2. A lifting fact and canonical prefixes

For any unital binary subalgebra C of M, one can complete a partial
assignment of invertible **whole matrix values** on a subset of X
to an everywhere invertible element of C if and only if it extends
to an element of C by linear algebra. Indeed let a be any linear
extension. Take m>=w a common multiple of the orders of the
invertible groups in dimensions 1,...,w. Then e=a^m is pointwise
the projection onto the stable image along the stable kernel.
To see this, for an individual matrix the image dimensions stabilize
by power w, the action is invertible on this image, and its intersection
with the kernel of power w is zero. On the image the power m acts
as identity and on the kernel as zero. Consequently

    a e + I - e

lies in C, is invertible everywhere and agrees with a at every point
where a was invertible. Also every everywhere invertible member of
C has its inverse in C by taking a fixed power. This proof includes
zero and singular values outside the prescribed set. It matters that
the prescribed values are whole invertible matrices; a test on just
some entries of a matrix would not be justified by this argument.

Let C^* denote the everywhere invertible members. Form the linear
space P_i C_i. Greedily choose its lexicographically first pointwise
invertible table Q_i by visiting X in order, at each address trying
the elements of G in fixed order with a linear feasibility test on
the entire prefix of the table. This works by the lifting fact after
left multiplication by P_i^(-1). It does not enumerate C_i^*.
Use Q_0=I and Q_s=P_s. Then

    Q_i=P_i R_i,     R_i in C_i^*,       R_0=R_s=I .

Under (B) the spaces P_i C_i coincide on the two inputs: multiplication
by a unit maps the algebra onto itself. Thus every Q_i agrees. The
canonical transformed tables are

    T_i = Q_(i-1)^(-1) Q_i = R_(i-1)^(-1) A_i R_i .                 (C)

Full tables in this step are generator work only. Printing the
particular decomposition on the right would forfeit the comparison.

## 3. Printing without a union-of-support charge

For each T=T_i try the menu letters A in common order. Write C,D for
the left and right cut algebras respectively, taking the scalar
algebra {0,I} at the two ends. Solve for a pair

    U in C,    V in D,    U T = A V                                (D)

with invertible values everywhere. Use exactly the same greedy method,
now assigning pairs of matrices in G at each address subject to the
linear constraints (D); reject a menu choice if the process gets stuck.
Check the full result.

Here it is not immediate that the solution space is an algebra.
However, **if** an invertible solution U0,V0 exists, substitute
U=U0 W and V=V0 Z. Then (D) is equivalent to

    (W,Z) in C x D,       W T = T Z .

This last space is a unital subalgebra, by multiplication and
addition. The lifting fact applies in both coordinates simultaneously
(equivalently, to block diagonals). Every feasible partial invertible
assignment to (D) therefore extends in this case. This proof needs
no U0,V0 from the input spelling. Without such a solution the
attempt cannot finish successfully. At least the actual A_i has
a solution by (C). The first successful A,U,V are thus functions
only of T and the common data.

Print readers for U^(-1), A, V and take the indicated matrix product.
Use (A) for U^(-1) as well, or fixed-size inversion. Taking the
product over s slots uses binary depth O(log(s+2))=o(n) above
the readers, by fixed w. The whole-product commutator expansion and
entry tests have only 2^o(n) overhead. This proves (A) for the final
bit; any smaller fixed saving allows deterministic padding. Full
table elimination, trials and verification take poly(N) work.
In particular, no reader ever enumerates inputs to the **union**
of the two masks. Nor is the letter A supplied as auxiliary output.
The menu can also include products of O(h/log(h+2)) original slots:
there are only 2^O(h) such choices and the product reader has
polynomial overhead.

## 4. Explicit algebras for transfer schedules

At each cut list any allowed elementary transvections with constant
or literal coefficients in a fixed basis (the basis may vary by
cut). Draw a directed graph on w vertices, putting a -> b for an
allowed E_ab addition and labeling that edge by the permitted
address indices, possibly none for constants. Combine parallel
options. Let C be the unital algebra generated by these additions.
One can build a basis by starting with I and adjoining independent
right products by generators until there is no change; at most
w^2 2^h dimensions are possible. Closure under multiplying any
word and then its linear span proves correctness of the stopping
rule. All work is bounded poly(N).

For any directed path in the acyclic graph of strongly connected
components, including one-vertex paths, collect the indices on
edges **internal** to the components along this path. Suppose
each resulting set has size <=(1-xi)h. This suffices for (A).
Indeed subtract I from a generator, obtaining a literal times E_ab.
Nonzero products of these terms follow a directed walk by matrix
unit multiplication. Its component sequence follows one such path.
In addition to the internal labels it uses at most w-1 intercomponent
edges, hence at most w-1 further bits. In binary multilinear form
every monomial belongs to a subset of the collected bits plus
<=w-1 extra positions. The same holds for sums and for constants.
There are O_w(1) component paths and therefore at most

    O_w(1) 2^((1-xi)h) sum_(j=0..w-1) binom(h,j)

possible monomials per entry. Obtain the actual coefficients by
ordinary elimination or subset inversion on the table; print the
XOR of the corresponding balanced conjunctions at polynomial cost
per monomial. Fixed basis changes have constant overhead. This
proves the required generator and price bounds, including for
inverses and the new decompositions of Section 3.

Examples:

* With a strictly upper triangular edge schedule at each cut,
  **every bit** may occur on every allowed edge. All walks have
  length <=w-1. Thus even noncommuting transfers over all bits
  are handled at polynomial cost per slot. Each cut may use its
  own fixed ordering.
* With multiple diagonal blocks, allow every transfer inside each
  block on a large set of bits, and any forward cross-block
  transfers on arbitrary bits. For two blocks with all internal
  labels in S of size 0.9h, the other 0.1h need not be excluded
  from any forward transfer. Without a cross-block path, unrelated
  internal sets each of size 0.9h also work, even with union h.
  At neighboring cuts the bits, orders and blocks can all change.
* For just the usual masks on S take the full matrix algebra of
  functions of x_S. This recovers exact equality for such transfers
  with **no random gauges**, including when S differs at adjacent
  cuts. For a common layout the test (B) in fact permits arbitrary
  changes whose whole prefix ratios lie in the prescribed algebras.

## 5. Three unrelated supports, no middle menu

For ordinary subset masks one can eliminate the short menu condition
entirely when the slot itself omits a fraction of the variables.
Here C,D are full matrix algebras on sets S_-,S_+, respectively.
For any set B try as the middle letter

    A_B(x) = T(x_B, 0 outside B).

If a factorization T=U^(-1) A V exists with A supported on B and
the other two factors on their indicated sets, put U0,V0 for the
restrictions of U,V with all variables outside B set to zero.
They still belong to C^*,D^*, respectively. Then

    A_B=U0^(-1) A V0,
    T=(U0^(-1) U)^(-1) A_B (V0^(-1) V).

So the test (D) on this single canonical letter must succeed.
No pairwise disjointness and no commutativity are needed. Try all
B of size <=(1-xi)h by fixed order, using only T, not the original
support. This is poly(N) bounded work. Print three ordinary lookups
per matrix entry up to constant matrix-operation factors. The price
is governed by the **largest** of the three support sizes rather
than by any union. This also canonicalizes a bare product of three
invertible matrix tables, each missing xi h coordinates, given just
the product: try all three supports in that case.

For example, in Q35 Section 4 take a random common cut residue with
block length b=floor((1-xi)h/2), and at each cut use any public or
commonly drawn S_i of size <=floor((1-xi)h), without any compatibility
between successive S_i. Every block has support <=2b. Use the
deterministic prefix rule and the three-factor test on each block.
If there is no cut at the move the block tables are unchanged. If
there is a cut, inclusion of the moved bit in S_i suffices by (B).
For independent cyclic shifts of sets of size floor((1-xi)h) this
gives complete change at most

    (1/b)(1-floor((1-xi)h)/h)
        = (2 xi/(1-xi)+o(1))/h

before bounded-tape rounding, still at price (A). Use the Q35
integer-modulo draws for the residues at additional total cost
poly(N) 2^(-n^2) in variation. This is a tunable constant in the
weak bound only, not the desired order of decay.

## 6. When combining weak covers gives amplification

Suppose a common random schedule assigns generator lists at the
cuts, with a fixed allowed move covered with probability >=1-delta.
Draw t independent schedules and take at each cut the algebra
generated by their **union**. If the combined schedules satisfy
the price bound on every draw, use Sections 2-3 just once. The
complete local change is <=delta^t by coupling the common draws.
The same argument adds the probability of failing the price test
if using correct direct fallback on failure. In particular with
delta<1 fixed and t=n^2 this would be negligible in N. This
amplifies coverage, **not** by releasing independent copies of
partial answers. For explicit scheduling in Section 4 one may
just combine a whole family deterministically whenever the graph
test still passes and use zero error.

This does not amplify the unrestricted random-subset construction
of Q35 to the desired rate. If the union at a cut includes all
directions on all bits, the resulting algebra is M. Indeed it
contains constant matrix units and x_j E_ab for every j; multiplication
and addition give every monomial times every matrix unit. Even
without constant transfers, having both literals supplies constants.
In particular the short-reader argument no longer applies. There
are only poly(N) individual generator requests in a fixed layout,
so a common negligible omission bound on each request would even
allow a union bound over all of them. One cannot price the union
by pricing the individual schedules. For the random-block version
one must also keep a common set of slot boundaries for the above
union operation; changing segmentations are not automatically
cuts of one such layout.

The unrestricted task therefore remains open. What the argument
removes is the need for fresh uniform masks, a common address set
at neighboring cuts, or even an omitted address position for a
strictly triangular family of transfers. It supplies no assertion
that the root-to-root derivations of Q35 admit these restrictions.
