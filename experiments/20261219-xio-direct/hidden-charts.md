# Q6. Learning certain hidden quadratic charts of a permutation graph

19 December 2026. **Author proof, restricted, unconditional.** The point
is to apply [Q5](quadratic-images.md) without being told an affine
projection to the hidden parameters. Both endpoint maps may have large
degree. All bounds are for fixed constants; canonical choices refer only
to the labeled endpoint table. No statement about recovering the given
NCT spelling is needed.

## 1. Semantic hypothesis

Let G be the graph of a permutation on n bits. Compute its affine hull
and its translation space D={v:G+v=G}. This is a linear space in the
direction space of the hull. Determine it by testing all 2^(2n)
translations. In canonical affine coordinates on the hull modulo D,
write E for the ambient space of dimension m+rho, where m=n-dim D.
The quotient set B has 2^m points. This includes the case D=0.

Form the space Q of polynomials of degree <=2 vanishing on B, using
squarefree binary representatives. For q in Q write

    B_q(v,w)=q(v+w)+q(v)+q(w)+q(0).

This is bilinear and does not depend on the choice of affine origin.
Fix C>=1, 0<delta<1 and an integer c>=0. Require:

1. dim Q <= C n.
2. In some affine coordinates on E the points B are (t,F(t)) with
   t in F_2^m and F a vector of rho quadratic-or-lower polynomials.
3. For that chart the directions a for which

       rank [ t -> F(t+a)+F(t)+F(a)+F(0) ] < delta n

   span a space of dimension at most c.

Neither a basis of Q with the last rho graph equations marked, nor the
hidden chart, is supplied. Under these conditions the same conclusions
as Q5 hold. Condition 3 can be phrased without any field extension. It
requires enough independent linear parts in derivatives of the chart,
not high degree in the given coordinates. When m=0 the quotient is a
point; choose its trivial chart directly.

## 2. Discovery algorithm

Compute Q by elimination on the table. For a subspace S of Q and v in
E define the linear map

    A_v(S): S -> E*,    q |-> B_q(v,-).

Enumerate ordered tuples of between zero and floor(C/delta) vectors
of E. For each tuple take S to be the intersection inside Q of the
kernels of the displayed maps for the tuple. Compute

    H=span {v in E : rank A_v(S) < delta n}.

If rho <= dim H <= rho+c, try every rho-dimensional subspace U' of H.
Enumerate up to c linear forms on H and take their common kernel, testing
the dimension. Check whether projection E -> E/U' is bijective on B.
If so, choose canonical complementary coordinates and test whether the
remaining coordinates are quadratic on the m projected bits. All
checks are finite and polynomial in N: dim E<=2n and tuple lengths
and codimensions are fixed. Use the first passing assignment. A pass
can be used regardless of whether all the hypotheses were known.

To prove success let U be the unknown vertical subspace (0,b) in the
chart. Its dimension is rho. Each of the rho equations y_j+F_j(t)
belongs to Q and has U in its polar radical. Start with Q and while
there is v in U with rank A_v(S) >= delta n, intersect S with the
corresponding kernel. This costs >=delta n dimensions at every such
step. None of the rho equations is removed. Thus a tuple tried by the
algorithm attains a final S for which H contains U. If v=(a,b)
contributes to H, evaluating on just the retained rho equations shows
that the rank in condition 3 is <delta n. Consequently H/U has
dimension <=c. The algorithm tries U. Any change of complementary
coordinates for this U is affine on t and changes the other coordinates
by an invertible linear transformation plus affine functions of t.
It preserves the degree bound.

Lift a successful chart to the original hull by an affine section,
then add an arbitrary vector of D expressed by dim D new bits. Every
graph point is produced exactly once, since all its translates by D
are present. The resulting 2n coordinates are quadratic in n bits.
This is one automatic chart for Q5. All choices, including early exits,
are determined by the common graph. The additional work is polynomial in
N,s with no extra printed representation required.

A more general sufficient criterion is that after any fixed number
of vertical restrictions the remaining space S have dimension <=C n.
Enumerate that many extra tuple entries first. The proof cannot simply
assume an arbitrary quadratic equation space has linear dimension;
the dimension of the ambient polynomial space is quadratic.

## 3. A family with high degree in both directions

For odd r>=5, let K be the binary field of size 2^r in fixed binary
coordinates and let f(z)=z^3. This is quadratic because squaring is
binary linear. It permutes K: 3 does not divide 2^r-1. Let n=3r.
Consider the permutation on three registers

    (a,b,d) -> (f(a), f^(-1)(b), d).

The inverse power is e=(2^(r+1)-1)/3 with ones in the even positions
0,2,...,r-1. Its binary algebraic degree is (r+1)/2. Indeed the product
of those Frobenius powers gives the upper bound. For the lower bound,
each binary linear form is a K-linear combination of the r Frobenius
monomials z^(2^i): these maps are independent by the univariate root
bound and span all binary linear maps K -> K over K. A product of fewer
than (r+1)/2 such forms has only exponents of smaller binary weight
after cyclic carrying modulo 2^r-1 on nonzero inputs. Each carry reduces
the number of terms in a sum of powers of two. Distinct reduced
exponents give independent functions there by the same root bound.
Hence the vector function z^e cannot have all coordinates of lower
degree. Both orientations of this permutation have that high degree.

Reorder its graph as (u,u^3,v,v^3,d,d). After removing the translations
in d, it is the product of two identical graphs. There are no additional
translations: the linear part of the derivative in any nonzero direction
h of one cube is z -> h z^2 + h^2 z, whose kernel is exactly {0,h}.
Thus each nonzero direction in the two parameters has rank at least
r-1, and condition 3 holds with delta=1/5,c=0.

To check dimension, extend the binary evaluation matrix to K; its rank
does not change. On one graph the 2r coordinate forms can be replaced
by monomials with exponent a singleton or an adjacent pair of positions
on the cycle of r binary digits. These are the Frobenius powers of
u and of u^3. The change of basis is invertible by the linear-map
argument above. All 2r monomials and the constant are independent,
so the quotient hull is full-dimensional on the two graphs. Products
of two coordinate forms from different graphs give distinct mixed
monomials and are independent of all one-graph terms. For two factors
from one graph, retain just pairs of digit packets disjoint and
separated by at least one unused position on both sides. Their exponents
have exactly two runs and uniquely specify the unordered pair. They are
all distinct from the original monomials and from one another. There
are at most 10 excluded partners per packet, since overlapping or
touching packets have starting positions within cyclic distance two,
with two possible lengths. Therefore at most 20r pairs per graph are
lost, an overcount. Products after the invertible change of linear
forms are in the extended degree-two evaluation space, since squares
of individual binary coordinates reduce to linear terms. Independence
of these retained functions gives dim Q <=40r, hence C=14 suffices.
Bivariate independence follows by applying the univariate root bound
twice. This is a proof of the promise and requires no search over
the choice of field basis by the compiler.

## 4. Polynomial NCT realizability of the example

Here the spare register d is part of the permutation domain, arbitrary
on input and restored, not clean workspace. This section verifies that
the example occurs within a fixed polynomial source bound. It is not
needed by the Q6 recognition algorithm.

For a fixed nonnegative power k with O(r) bits, each bit of z^k can
be evaluated by a polynomial-size depth O(log r) Boolean formula with
hardwired constants. First form up to O(r) Frobenius factors by fixed
binary linear maps. To multiply their polynomial representatives before
reduction, the formal product degree is O(r^2). Evaluate at more points
than this degree in an auxiliary binary field of size poly(r), multiply
the values and interpolate by a fixed linear map, then reduce by the
defining polynomial of K. Evaluation, interpolation and reduction are
binary linear. The small auxiliary field has cyclic multiplicative
group, so a product uses polynomial-size hardwired tables for a generator
index and its inverse, a separate zero test and summation of O(r)
O(log r)-bit integers by carry-save and carry lookahead. Reduce the
resulting O(log r)-bit total by a table. These tables use depth
O(log r) by parallel matching. All constants here concern the explicitly
chosen finite fields for the example. Unfolding bounded fan-in gates
at this depth has polynomial size.

Consequently on control register a one can scale b by any prescribed
power of a (use factor one at zero), scaling d inversely. Write the
nonzero factor as s. On (b,d) the product

    U(s) L(s^(-1)) U(s) Swap = diag(s,s^(-1))

uses upper and lower unit triangular shears in characteristic two.
A shear is a sequence of coordinate toggles controlled by a bit of the
product of the factor with the unchanged other register. The inverse
factor is another fixed power with the same zero convention. These
controls have depth O(log r), including the last field product. Use
P7 section 3 on three bits of the target register to implement a
controlled toggle as an even permutation on those bits, leaving the
two borrowed bits unchanged. The controls need none of the target
register. This costs polynomially many NCT symbols.

Conjugate that scaling by squaring b alone, then compose with the
inverse scaling. Squaring is a fixed invertible binary linear map.
The result scales b by s^2/s=s and fixes d. The same applies with
a,b exchanged. Each such controlled scaling is the identity when
either participating register is zero.

On K* x K*, scaling one register by a power of the other induces an
elementary shear on the exponent pair over Z/(2^r-1). With U,L now
acting on exponents,

    J(u)=U(u)L(-1/u)U(u),      J(u)J(-1)=diag(u,1/u).

Use u=3, a unit, reducing exponents to nonnegative residues. This
gives P acting as desired on pairs with both entries nonzero and fixing
both axes pointwise. It fixes d. To correct the axes let V be P
conjugated by adding one to b. It acts by f on the a-axis (the power
of one is one), fixes the b-axis, and preserves their complement.
Let T exchange (a,0) and (0,a) for all a and fix all other points.
Then V T V^(-1) T acts by f on the a-axis and f^(-1) on the b-axis,
and fixes the complement. Together with P this is the claimed word.

For T first use coordinates (a+b,b)=(z,b). At z nonzero swap b=0
with b=z. Condition on the first nonzero position j of z, and add
z_i b_j to b_i for i != j. This takes z to the unit vector e_j and
fixes zero. Toggle b_j if all other b positions are zero, then undo
the additions. All tests are controlled on the same first-position
condition. Repeat for all j and return to the original coordinates.
These are polynomially many generalized toggles with d available to
borrow, implemented as in P7. The zero case requires no switch.

This family witnesses that the orientation-only quadratic test is
not the full scope of Q6. It is not asserted to require this method
rather than some other restricted compiler. It does not show that the
chart or derivative conditions follow from a polynomial-length NCT
description.
