# Q132. Recovering a sum of many hidden quotient tables

20 December 2026. **Author proof of a restricted unconditional
construction.** [December B](plan.md), [translated votes](
review-q9-q11/open-audit.md), [fixed live spaces, Q32](
fixed-subcubes.md). The input here is a public Boolean table.
All ranks, sums of bits, projections and function spaces in this
note are over F2; counts and differences of ranks are integers.
The result is a forward description compiler. No private parameters
or security assumptions.

## 1. Scalar statement

Use m input bits, and d between alpha m and (1-alpha)m for any
fixed rational 0<alpha<1/2. Put L=2^d and M=2^(m-d). Consider a
known table of the form

    f(x) = p(x) + sum_(i=1)^t g_i(A_i x),                         (132.1)

where p is affine, A_i maps onto d bits, K_i=ker A_i, and the
g_i are arbitrary tables except for the following one condition:

    either sum_y g_i(y) = 1, or sum_y g_i(y) y is nonzero.        (132.2)

The second test is vector valued; only when the first test fails
do we need it. This includes every quotient function of Boolean
degree at least d-1: the top coefficient is its truth parity,
and each component of the vector is the sum of that coefficient
and the coefficient omitting the corresponding bit. Affine biases
in the arguments can be absorbed into the tables.

Fix integer h>=alpha' m with alpha'>0 fixed. Assume for i!=j that

    dim A_i(K_j) >= h,        equivalently |K_i intersect K_j|
                                            <= M 2^(-h).

**Theorem.** If t<=h/8, one can produce a deterministic formula
for f in poly(2^m) time from the table alone, of literal cost
poly(m) L. Neither projections, truth tables, affine term nor
their decomposition are given. One may try all relevant d. Each
successful output is verified. For the bit as a whole product,
including affine substitutions, the same price holds up to
polynomial factors in the external bit count. The algorithm need
not recover the particular hidden summands.

A second version permits any fixed polynomial t bound if the
deficiency E defined below is <=L/128 and the same separation
holds. In the odd-only case a simple sufficient extra condition
is rank T_f >= t L - L/256. Section 5 discusses when the rank
alone suffices. No such tight rank assumption is needed in the
first version. The claim is not for arbitrary sums of arbitrary
functions; (132.2) and the large period spaces are substantive.

## 2. Why simultaneous quotient columns have nearly full rank

Let V_i be the space of all functions on A_i x. Form the matrix
U with one column for each indicator [A_i x=a] for each i and
each quotient value a. Set

    E = t L - rank U = sum_i dim V_i - dim(sum_i V_i).

For each i consider all products of shift differences

    P = product_(j!=i) (I + T_(v_j)),     v_j in K_j,

where here T_v shifts arguments by v. These kill every V_j with
j!=i. We prove that the intersection of their kernels on V_i
has dimension at most (t-1) L 2^(-h/4) for all large m under
t<=h/8. For t=1 use the identity. Applying all these products
to a tuple with sum zero then gives

    E <= t(t-1) L 2^(-h/4).                                      (132.3)

Indeed every component of that tuple must lie in the corresponding
intersection. The case t=0 needs only the affine test.

To see the kernel bound, identify quotient tables with the group
algebra of the d-bit additive group by mapping each point mass
to its basis element [a]. Translation by a is multiplication by
[a]. With u_l=1+[e_l], the algebra is the square-zero variable
ring F2[u_1,...,u_d]/(u_1^2,...,u_d^2). The squarefree monomials
form a basis by triangular expansion. The linear part of
1+[a] is sum_l a_l u_l. For each j!=i choose h distinct echelon
pivots among the linear parts for a in A_i(K_j); keep one
corresponding direction per pivot. The pivot sets may overlap.

Consider any subset S of the d variables containing at least t
of the h pivots from **each** set. For the t-1 factors choose
distinct pivots in S greedily. Multiply their difference product
by the monomial of S excluding these chosen pivots. The first
nonzero monomial is precisely S in degree-first order breaking
ties by a common lexicographic order (first variable preferred).
Indeed the chosen linear pivots have nonzero product with the
remaining variables, and any different surviving selection at
the same degree is lexicographically later. Higher-degree terms
cannot lower degree in the square-zero ring. Thus the sum of
images of these difference products contains independent elements
for all such S. For a uniform S the probability of missing the
threshold at one pivot set is at most 2^(-h/4) eventually, by
the binomial tail sum through h/8 (binary entropy H2(1/8)<3/4).
Take a union bound. Shifts are self-adjoint on tables and commute,
so the orthogonal complement of this sum of images is the desired
common kernel. This argument needs only existence and never
enumerates all tuples of directions in the algorithm.

## 3. A signal in the public table

For a Boolean function a write T_a for the matrix [a(x+y)]
on its domain, distinguishing a function subscript from a
vector shift. Let Delta_v a(x)=a(x+v)+a(x). Compute from f

    D(v) = rank T_f - 2 rank T_(Delta_v f)                         (132.4)

for all v. Convolution on the quotient is multiplication by
G_i=sum_y g_i(y)[y] in the same square-zero ring. Call its
rank r_i and write D_i(v) for the corresponding rank difference
on the quotient with shift A_i v. It is always nonnegative:
the difference operator squares to zero and preserves the image
of multiplication by G_i, so its rank there is at most half
the image dimension.

* If the quotient parity is odd, G_i is a unit (constant one
  and nilpotent remainder). Then r_i=L and D_i(v) is L on
  K_i and zero elsewhere, since a nonzero shift consists of
  disjoint pairs. Put H_i=K_i.
* If the parity is even but the first moment a_i is nonzero,
  G_i has nonzero linear part a_i. Then r_i=L/2. Put
  H_i=A_i^(-1)(span(a_i)), an enlargement of index two over
  K_i. On K_i we have D_i(v)=L/2; outside H_i it is zero.
  To verify these ranks, an element with nonzero linear part
  can replace one square-zero variable, and two such elements
  with independent linear parts can replace two. Complete the
  linear parts to a basis. This substitution defines an
  automorphism because every zero-constant element squares
  to zero and the maps on successive homogeneous quotients are
  invertible (induced by the linear substitution and its inverse).
  Multiplication by one variable has rank L/2 and by two
  distinct variables L/4. Use this for G_i and 1+[A_i v].
  We need no estimate at the additional coset inside H_i.

For the sum without p the matrix factors as

    U diag(T_(g_1),...,T_(g_t)) U^T,

and the same holds with the appropriate differences. Multiplying
on either side loses at most E in rank, regardless of the middle
matrix. The affine p contributes rank <=2 since p(x+y) splits
into a column term and a row term. Therefore

    |D(v) - sum_i D_i(v)| <= 6E+6.

In particular, for E<=L/128 and large m, the computable set

    B = {v: D(v)>=L/4}

satisfies union K_i contained in B contained in union H_i.
This is a simultaneous deterministic bound, not an independence
heuristic. We do not assume that B itself is a union of spaces.

## 4. A short list despite the ambiguous extra cosets

For each v in B form W_v=B intersect (B+v), and set

    J_v = span {w: |W_v intersect (W_v+w)| >= M/2}.

Discard dimensions outside [m-d,m-d+1]. Keep only distinct
spaces J occurring at least M/4 times among the remaining
v, always counting the original v rather than representations.
There are at most 8t such spaces since |B|<=2t M.

For each i, at least M-o(M) vectors of K_i belong to none
of the other H_j: any intersection H_i intersect H_j has
size <=4 M 2^(-h) by splitting into at most four pairs of
cosets. For such a unique v in K_i,

    K_i contained in W_v,
    |W_v outside H_i| <= 4 t^2 M 2^(-h).

Indeed intersections H_j intersect (v+H_j) for j!=i are
empty, and off-diagonal pairs have the same intersection
bound as before, even when translated. Thus every w in K_i
passes the M/2 test. No w outside H_i passes because the
two H_i cosets are disjoint and the two outlier counts sum
to less than M/2. Consequently K_i is contained in J_v and
J_v in H_i. There are at most two such intermediate spaces.
At least one occurs >=M/4 times, even though arbitrary other
v can give spurious spaces. This proves coverage without
choosing among exponentially many hyperplanes of H_i.

For each retained J include all coset indicators of J and
each such indicator times any one raw input bit. Add the
constant and all affine basis functions. If K_i is contained
in J with index at most two then on any coset of J the
i-th summand is affine: it factors through zero or one
remaining bit. These columns therefore span f. Solve for
coefficients by elimination with fixed ordering, and verify
on every argument. Each J contributes at most (m+1)L columns.
A coset indicator is a conjunction of at most m affine tests,
so the resulting XOR has the announced literal price by the
linear-price XOR and balanced conjunction rules in [the row
note Section 5](binary-route/row-route.md). The construction
uses only scans of tables, linear algebra of dimension
poly(2^m), and rank tests for at most 2^m directions.

## 5. Alternative rank certificate

If (132.1) is promised with odd quotient tables and t polynomial,
then rank T_f >=tL-L/256 implies E<=L/256+2 by the same U
factorization. Also, for each pair the intersection dimension
of V_i and V_j is M-independent and equals

    2^dim(row A_i intersect row A_j)
        = L |K_i intersect K_j|/M.

This follows because a function in both spaces is invariant
under K_i+K_j. The intersection dimension is <=E by using
tuples supported on that pair. Thus if instead

    rank T_f >= t L - L/(1024(t+1)^2),

then (for large m) E/L<=1/(512(t+1)^2). The pairwise
intersection ratio is at most that value and the estimates in
Section 4 still give success, even without a prescribed h.
This last variant requires the representation promise as well
as the measured rank; large rank by itself does not imply
the representation. The same proof allows non-odd pieces
when E and the pairwise intersections are separately bounded
as in Sections 1-4.
