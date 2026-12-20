# Q128. Repeated directions with arbitrary affine interleaving

20 December 2026. **Restricted unconditional result.** [Timestamp
proof, Q127](timed-sweeps.md), [weighted join, Q126](weighted-sweeps.md).
The rank below refers to **constant vectors of the register**, not
the nonlinear functions controlling them.

## 1. Statement

Use the model of Q127 Section 1. Allow arbitrary invertible affine
gates anywhere in a computation containing m operations of the form

    z -> z + v_i Q_i(z),     v_i nonzero,
    deg Q_i <= 2,            Q_i(z+v_i)=Q_i(z) for every z.        (128.1)

These operations are involutions. In particular every ordinary
Toffoli qualifies. Conjugation by an affine map with linear part L
sends the direction to L v_i and precomposes the polynomial by
the inverse affine map. Thus pull all affine operations to the
outside, changing the directions and polynomials as indicated.
Measure r=rank(v_1,...,v_m) **in this common frame**, after the
change. External affine coordinates X,Y translate freely to the
raw input and output x,y. Put

    h=m-r,      b=floor(n/2^20),     g=floor(b/4).

If h<=g-2 eventually, Q127's conclusion holds without having to
know any of this structure. Namely, for every fixed polynomial
input bound s there is a deterministic bounded poly(N,s)
compiler on positive NOT/CNOT/Toffoli words (distinct wires,
rightmost acts first, N=2^n). It is exact on all inputs on
the original n wires, has eventual common length
2^floor((1-2^(-26))n), and produces identical complete words for
all equivalent spellings of every qualifying endpoint. Hence
comparison B has gap zero there, including unequal source lengths,
both sources and any number of fresh calls. On other endpoints
only length and correctness are promised.

Q127 is the case in which directions are coordinate vectors in
one fixed basis. In particular, h counts dependencies, *not*
just duplicate vectors. For example, r=n allows n+g-2 nonlinear
operations, with arbitrary interspersed affine changes. The rank
condition is not asserted automatically from this gate count.

## 2. Chronological mask equations

Call step i visible in forward order when v_i is outside the span
of the strictly later directions. There are exactly r such steps
by backwards rank increments. For each, choose a linear form a_i
annihilating the strictly later directions, with a_i(v_i)=1. Then
on the state z just before that step,

    a_i(Y) = a_i(z) + Q_i(z),
    z_after = z + v_i (a_i(Y) + a_i(z)).                          (128.2)

The first line is a quadratic rule. The second line is **affine**
in the preceding state and a single available new label. There
is no claim that computing the first line from raw x is shallow.

Let U be the span of all directions. Together with a basis of
the annihilator U^perp, the visible forms give a basis of the
dual: on the visible directions in chronological order the
evaluation matrix has diagonal one and zeros above it, and
U^perp vanishes there. Each common form c in U^perp satisfies
c(Y)=c(X). We may place any subset of the common forms first.
For a full list use all. Traverse the sequence, using (128.2)
on visible steps. At each of the h other steps introduce just
one scalar Q_i(z), with the new register affine in that scalar
and the previous register. Each such hidden scalar is quadratic
in X, earlier chosen labels and earlier hidden scalars. Thus the
substitution and frozen-label proof of Q127 Section 3 applies
literally: substitute the latest hidden scalar first, reducing
squares, for total degree <=2+h and suffix degrees <=2+t-t_i.
The clock counts hidden steps, not affine operations. No common
form left out of a short list is needed to update z. In reverse
use the same directions in reverse order, with exactly h hidden
steps although their indices can change.

## 3. Short lists and interface

Cut when the prefix direction span U_L first has dimension
p=floor(r/2), taking the empty prefix when p=0. Let U_R be the
suffix span of dimension q. Then

    delta = dim(U_L intersect U_R) = p+q-r <= m-r = h.

The inequality uses p and q at most the lengths of their
respective parts. There are r-q forward visible steps through
the prefix, and r-p reverse visible steps through the suffix.
Their forms belong respectively to U_R^perp and U_L^perp.
By the triangular rank argument each group spans the indicated
annihilator modulo U^perp.

Split a basis of U^perp into two disjoint parts of sizes
ceil((n-r)/2) and floor((n-r)/2), putting the first before the
forward prefix and the second before the reverse suffix. The
first short list has length <=floor(r/2)+ceil((n-r)/2); the
second has length ceil(r/2)+floor((n-r)/2). Both are at most
ceil(n/2). Giving the extra common bit to the reverse side
instead could cost a further bit when r and n-r are both odd.

At the true cut register z*, forward labels evaluate exactly
their forms on z*, since they annihilate the suffix. Reverse
labels do likewise since they annihilate the prefix. Their
joint span on z* has dimension

    dim(U_R^perp + U_L^perp) = n-delta.

In particular the joint fibers have size exactly 2^delta by
bijectivity. Each actual coordinate of z* is degree <=1+h on
each ambient list: use the state updates above and substitute
the at most h hidden scalars. Thus degree-g common functions
separate all records. This proves both interface requirements,
including the case of unobserved values at the cut.

## 4. Conclusion

Run the algorithm of Q127 unchanged. Following any shared initial
masks requires no hidden writes; timestamps, branching, literal
costs, joins and all deterministic conventions are as in that proof.
All statements apply to a representation of an
endpoint; neither its discovery nor a choice of rank witnesses
from the source syntax is a step of the compiler.

When r is small compared to m, (128.1) alone gives no such
conclusion. Indeed testing that the endpoint has many shared
affine labels does not itself produce a low-degree test for
the remaining register. No unrestricted xiO follows.

## 5. Many more steps when the unresolved dependence is simple

The following strengthens two observations from the internal
reviews. It does **not** charge every nonvisible step. Use
the same pulled directions and visible basis as above. At
step i set

    L_i = span(v_j : j<i),    R_i = span(v_j : j>=i),
    D_i = L_i intersect R_i.

Call a hidden step light if every difference
Q_i(z+d)+Q_i(z) for d in D_i is constant as a function of z.
This allows a nonzero constant depending on d. Charge the
remaining hidden steps only; let H denote their number.
Visible steps are not charged. In the reverse direction
recompute this classification from the reversed schedule.

**Claim.** The same conclusion holds if 4+3H<=g separately
in both directions and delta<=g at the cut of Section 3.
No bound on h is needed. A different cut with the same delta
bound and short-list lengths <=ceil(5n/8) also works.

**Proof.** Immediately before step i the current register z
is known modulo L_i from X, and modulo R_i from Y. The latter
projection uses only common masks and the previously consumed
visible masks: those forms annihilate R_i and have total rank
n-dim R_i including all common forms. Each common form is
already available from X. Combining these projections by linear
elimination gives z modulo D_i as an affine function of X
and previously consumed masks. This reasoning is on the
graph and only establishes existence of expressions on the
records, which suffices for the search.

For a light step, the constant differences define a linear
functional of d on D_i, by telescoping two translations.
Extend this functional linearly to a form l on the full
register. Then Q_i + l factors through the quotient by D_i
and has degree <=2 there, by restriction to a linear section.
Hence the increment is l(z) plus a quadratic directly in
visible variables. Keep a formal scalar for each charged
step. Inductively z has degree <=2 in X, consumed labels and
earlier charged scalars: light steps have precisely the form
just proved, visible steps use the second line of (128.2),
and charged steps just add the new scalar times a direction.
Consequently each charged scalar and each visible rule has
degree <=4 in these variables before substitution. Eliminating
one scalar increases squarefree degree by at most three.

Use Q127 with timestamp t equal to three times the number of
earlier charged scalar definitions, and suffix allowance
4+t-t_i. Earlier definitions cannot acquire later variables
because all representations are frozen when used. Total degree
is <=4+3H, and each true cut bit has degree <=2+3H on its side.
In Q127 Section 4 the exponent 90 becomes 180, and
32 times 2^180 still fits 2^(K/8)/2 for K=4096. Nothing else
in the bound changes. This proves the claim. The two searches
with allowances 2 and 4 can also be tried in fixed order.

## 6. One orientation when the directions have smaller rank

Suppose r<=0.9n. Then **either** of these hypotheses in just
one orientation suffices, without the cut condition:

* 4+3H<=g in that orientation;
* in the ordinary hidden-scalar construction of Section 2,
  write every hidden scalar directly as a quadratic in the
  starting bits, consumed visible masks and preceding hidden
  scalars. Suppose the maximum number of hidden scalars on
  any dependency path is J with 2^(J+1)<=g. Thus J counts
  vertices, not edges; when none are used put J=0.

In the second case, substitution doubles degree at most once
per hidden level, so all the visible rules have degree
<=2^(J+1). The first case uses Section 5 instead. Either
way all full-list equations in this direction have degree
<=g on the joint (x,y) cube. Common-mask equations together
with the triangular visible rules cut out the true graph
exactly by induction. We do not need to discover the hidden
structure to get these equations.

On the table, take the span of 1, x and y, and choose a basis
modulo constants. Its dimension modulo constants is <=n+r
by the n-r common equalities. In this basis the rows have
exact degree-g closure: the full-list equations have degree
<=g after substitution and force the genuine pair, and every
basis coordinate is itself a linear combination of the
endpoints and a constant. The latter identities hold exactly
on formal basis variables when reconstructed, by uniqueness
of the representation on the spanning rows. Find all vanishing
polynomials by elimination; for the membership test reduce to
at most 2n+1 equations by the conditional-expectation argument
of [the row note Section 2](binary-route/row-route.md).

Use this **single** ambient cube between x and y. Both end
addresses are affine on it. Change one address bit at a time
via an independent middle address as in Q124 Section 3, with
no internal joins. Both outside labels are full separating
frames. The extra dimension is <=0.9n, the polynomial price
exponent is at most n/10000 up to polynomial factors by
Q126 Section 3, and the routing overhead is 8201b. This gives
total length <=poly(n)(2^(0.91n)+N/sqrt(M)) for M=2^b,
within the same public length. Thus even a polynomial number
of hidden steps is possible with these extra hypotheses.
No low-degree closure is inferred from low rank alone.
