# Q133. Projecting out one recovered family at a time

20 December 2026. **Restricted scalar lemma, author proof.** Two internal
reviews of the argument preceded this writeup. This extends [Q132](
translation-rank.md) to summands with unequal translation ranks. It
does not assume their top one or two degrees are nonzero. The price
is a stronger separation requirement as the number of summands grows.
This is one possible source of short table-only formulas, not a proof
of the general [comparison B objective](plan.md).

## 1. Statement

Use Q132's notation. We are given all values of a Boolean function
on m bits. For fixed positive alpha, alpha' suppose there exists a
representation over F2

    f(x) = p(x) + sum_(i=1)^b g_i(A_i x),      0 <= b <= t,

where p is affine, A_i maps onto d bits, K_i=ker A_i, k=m-d,
L=2^d and M=2^k. Write T_g=[g(x+y)] on the domain of g and take
all matrix ranks over F2. Use integers t,s>=1 and require

    min(k,d) >= alpha m,          alpha' m <= h <= min(k,d),
    dim A_i(K_j) >= h for i!=j,  r_i=rank T_(g_i) >= L 2^(-s),
    a=512 s t^2,                 64a <= h,       16(2a+1)t <= h.    (133.1)

The representation need not be supplied. A deterministic algorithm
using poly(2^m) time gives an exact formula of literal price

    poly(m) L 2^(k/2) = poly(m) 2^(m-k/2).                        (133.2)

One may try all integer parameters within the stated ranges, reject
failed scans, verify the resulting formulas on the table and keep
the cheapest with fixed ties. None of the m-bit masks or intermediate
component choices are supplied as advice.

One sufficient condition for the rank bound is degree(g_i)>=d-s.
In Q132's square-zero ring the coefficient at subset S of the table
element is the parity of the values at points containing S. If a
largest monomial of g_i has support B, the coefficient at its
complement is one and smaller support sizes give zero. Multiplying
a leading monomial of size <=s by all monomials on its complement
gives independent leading terms, as in Q132 Section 2. Thus the
rank is at least 2^(d-s). More generally the theorem needs rank,
not a degree certificate.

## 2. Exceptional directions for one table

On a d-bit table g of positive translation rank r define the integer

    D_g(v)=r-2 rank T_(Delta_v g),      Delta_v g(x)=g(x+v)+g(x).

As in Q132 Section 3, the difference squares to zero on the
translation span, so 0<=D_g(v)<=r. For eps=1/(16t) let E_g be
the span of directions with D_g(v)>=eps r. We claim

    dim E_g <= 2 ln(L/r) / eps^2 <= a                             (133.3)

under (133.1). Pick l independent qualifying directions and
complete them to a coordinate basis. In the corresponding
square-zero group algebra, the image of convolution by g is an
ideal of dimension r. Its nonzero elements have exactly r
different leading monomials by elimination; call their supports
F. Use lowest degree first, with multiplicative lexicographic
ties as in Q132. Multiplication by the j-th augmentation variable
has rank on this ideal at least the number of supports omitting
j: those leading terms survive multiplication and remain distinct.
Consequently the uniform mean on F of 2 [j in S]-1 is at least
D_g(e_j)/r, hence at least eps for each chosen axis.

Sum these l signs as Z. On the full uniform cube the exponential
moment of Z is cosh(u)^l <= exp(l u^2/2). The contribution from F
alone is at least (r/L) exp(u l eps) by convexity for u>=0.
Taking u=eps gives (133.3), using ln(L/r)<=s ln 2. This
normalization is important: the loss is proportional to the
logarithm of the rank ratio, not the ratio itself.

In the proof put H_i=A_i^(-1)(E_(g_i)). Thus K_i is contained in
H_i, dim H_i<=k+a, and for distinct indices

    |H_i intersect H_j| <= M 2^(-h+2a).

The same upper bound holds for intersections of arbitrary cosets.
Indeed adding at most a dimensions on each side splits the
intersection into at most 2^(2a) pairs of the original cosets.
These spaces are for analysis only.

## 3. What to discard

For a candidate subspace J of dimension k through k+a let C(J)
consist of all functions of degree <=2a on each coset of J,
in linear coordinates on J with independent coefficients per
coset. It is translation invariant. Use a basis made of coset
indicators times the corresponding coordinate monomials.
Start W with the affine functions. After each selection enlarge
W by C(J). Choose a linear projection Q with kernel W (for
example coordinates on the quotient of all m-bit tables by W).

The induction associates each selected J with a **different**
component i, with dim(J intersect K_i)>=k-a. No such association
is needed by the algorithm. On every coset of J that component
factors through at most 2a bits, so belongs to C(J), even if
J does not contain K_i. Its entire translate matrix and all
difference matrices then vanish after left projection by Q.
Call the unassociated components active. The affine term always
vanishes.

Here is the quantitative rank justification for the projection.
Let U contain the quotient indicator columns of just the active
components, as in Q132 Section 2. Both U and QU have column
deficiency at most

    e = m+1 + poly(m) L 2^(-h/8).                                  (133.4)

First omit the affine part of W. To bound relations modulo the
remaining space, fix an active i. Take a product of differences:
one in each other active kernel and 2a+1 along each previously
selected J. They kill all other active components and all the
previous spaces C(J), since each difference lowers polynomial
degree on a coset. For each such J associated to j, the dimension
of A_i(J) is at least h-a by restriction to J intersect K_j.
Hence each factor has at least ceil(h/2) available pivots in
the i-th quotient. There are at most (2a+1)t<=h/16 factors.
Apply the disjoint-pivot argument of Q132 Section 2, including
repeated pivot sets. On the i-th quotient the common kernel
has dimension at most (2a+1)t L 2^(-h/8) for large m, by the
binomial tail there. With zero factors the product is the
identity. Summing the component bounds proves the estimate
before the affine part; quotienting also by the affine span
can lose at most m+1 further dimensions. This proves (133.4)
without assuming that a single difference kills every affine
function. With at least one active term, e=o(L 2^(-s)/t)
uniformly by (133.1).

## 4. Finding a new subspace

Compute R=rank(Q T_f). If zero, stop: the column at zero shows
that f belongs to W. Otherwise form

    B={v : R - 2 rank(Q T_(Delta_v f)) >= R/(2t)}.

If S is the sum of active r_i, the factorization in Q132
Section 3 now has left factor QU, right factor U^T and only
active blocks. Thus R differs from S by at most 2e, and each
measured defect differs from the sum of the active D_(g_i)(A_i v)
by at most 6e. In particular with active terms R is positive.
A maximum-rank term contributes at least S/t on its kernel,
whereas outside the union of active H_i the sum is below
S/(16t). For all large m it follows that B contains that
maximum-rank kernel and is contained in the union of the
active H_i. No comparable-rank assumption was used.

For each v in B compute

    W_v=B intersect (B+v),
    J_v=span {w: |W_v intersect (W_v+w)| >= M/2}.

Keep v if k<=dim J_v<=k+a. Two retained labels are neighbors
when dim(J_v intersect J_w)>=k; count a label itself. Choose
the first v with at least M/2 neighbors and select J=J_v.
If no such v exists, fail this parameter trial.

Indeed all but o(M) points in the union of the active H_i
belong to only one H_i, since t^2 2^(-h+2a)=o(1). For a point
of B unique to H_i, W_v is contained in H_i except for at
most t^2 M 2^(-h+2a) outliers, by the translated intersection
bound. Hence J_v is contained in H_i: any shift outside H_i
would require one of the two points in each pair to be an
outlier. For a unique point in the maximum-rank kernel we
also have K_i contained in W_v and hence in J_v. These points
give M-o(M) pairwise neighbors, ensuring a choice exists.

Even if the **chosen** v is multiply covered, one neighbor w
is unique to some active H_j. Then J_w is contained in H_j,
so J_v intersects H_j in at least k dimensions. Its intersection
with K_j has dimension at least k-a. Associate the chosen space
to j in the proof and enlarge W as in Section 3. This closes
the induction. Test R again after at most t enlargements and
reject the trial if it is still positive. This covers the
empty sum and the last remaining component without knowing b.

## 5. Price, use and limitations

For dim J=k+j the number of columns supplied by C(J) is

    L 2^(-j) sum_(q<=2a) binom(k+j,q)
       <= L sum_(q<=2a) binom(k,q)
       <= L 2^(k H_2(1/32)) < L 2^(k/2).

The first inequality separates the j extra coordinates, and
the second uses 2a<=k/32 from (133.1). Express f in the
accumulated columns by elimination. All searches, evaluations,
ranks and elimination are polynomial in the given table size.
Each column is a product of polynomially many affine tests.
Linear-price XOR and balanced products give (133.2), also
under affine substitution of raw inputs. Thus this result
extends the *rank range* in Q132, not its allowed number of
summands for fixed separation: here the budget scales as s t^3.

For a concrete reversible application, take the live dimension
m=floor(n/3) of [Q32](fixed-subcubes.md). In each orientation
suppose some m-coordinate subcube direction works for every
coset and every scalar output, with (133.1) on those restricted
tables and fixed alpha, alpha'. Enumerate the live sets, use
verified readers and choose the least total price. Summing over
cosets costs poly(n) 2^(n-alpha m/2). This meets Q32 (32.1),
for example with eta=alpha/12. Its conclusion is identical
complete words, correct everywhere on the original n wires,
of eventual length 2^floor((1-eta/64)n) in bounded poly(2^n,s_input)
work for any fixed polynomial input bound s_input. This is the
positive NOT/CNOT/Toffoli model with distinct wires and the
rightmost gate acting first. It concerns equivalent descriptions,
including unequal lengths, not uniform words at an endpoint.
A whole-table rank promise does **not** automatically persist
on cosets. No proof covers every polynomial-size source.
