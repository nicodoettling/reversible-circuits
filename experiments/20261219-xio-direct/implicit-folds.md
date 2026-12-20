# Q115. Read a polynomial equation, not its selected root

20 December 2026. **Author proof of a restricted unconditional
construction.** [December B](plan.md), [binary folds](folded-lists.md),
[row profile compiler](profile-folds.md). This permits a separate
implicit equation at each fold. Its selected root need not be a
low-degree function. Even large repeated factors and factors with
no base-field roots are allowed. There is no assumption about
the distribution of the chosen root.

## 1. Checkable criterion

Use the n-wire positive NOT/CNOT/Toffoli convention, rightmost gate
first and distinct wires. Let N=2^n, h=floor(3n/4), D>=1 bounded
by a fixed polynomial in n. Identify n-bit words with K=GF(2^n)
in a common polynomial basis. Every fold matrix is now multiplication
by one element of K. Choose by enumerating the N scalars, minimizing
the Q113 Section 2 collision count with first ties. The bound Q^4
is unchanged with Q the actual list size: a collision between pairs
different on the right determines the multiplier uniquely. For the
field one can take the first irreducible monic polynomial of degree n,
checking possible factors through degree floor(n/2) in poly(N) work.
For existence, in a splitting field the roots of X^N-X are distinct
and form a field by Frobenius. The squaring orbit of an element
there has length dividing n, and its orbit polynomial has binary
coefficients. The roots fixed by some proper divisor iterate number
at most sum_(j<=n/2) 2^j<N for n>=2, so an orbit of length n exists;
any binary polynomial vanishing there vanishes on the whole orbit.
Degree one is immediate.

At every cut in both orientations let G(v) in K be the actual
folded answer on the n-l live bits as in Q114. Form the K-linear
space of all polynomials

    f(v,Y)=sum_(j=0)^D c_j(v) Y^j,     deg c_j <= floor(n/16),
    f(v,G(v))=0 for every live v.                                 (115.1)

Use multilinear monomials in v. Solve by linear equations on the
given table in poly(N,s) work. Call v *exposed* if some member
specializes at v to a **nonzero polynomial**. This concerns
coefficients, not the value of f on the table, which is always zero.
Require that at most a fraction N^(-.02) of v are unexposed at
each cut of the actual adaptive procedure. This check is by testing
a basis. A deterministic search through poly(N) predeclared orders
or dictionary choices is also possible, as in Q114.

**Conclusion.** On passing tables the same unconditional exact
identical-word conclusion as Q114 holds, including its length,
generation bound, all tapes and unequal input lengths, for every
fixed polynomial input bound s. The test only uses the tables.
More generally replace monomials by any common poly(N)-constructible
family with a deterministic poly(N,s) algorithm printing every
field linear combination at literal bit price <=poly(n) N^.34
under affine substitutions. The structural
examples below use the displayed degree condition.

## 2. At each v get one equation

For any basis of (115.1), a uniform binary sum of basis members
is nonzero as a polynomial at each exposed v with probability at
least half. Indeed one coefficient has one binary bit inducing a
nonzero linear functional. Select one such witnessing bit per v
by table inspection. Fix the binary sum coefficients greedily to
hit at least half the remaining points on their designated bits.
Repeat at most n+1 times to cover every exposed point. Compute
the coefficients of these n+1 equations at a queried v, taking
the first equation specializing to a nonzero polynomial. Its
degree m lies between 1 and D since it vanishes at G(v). Default
to the polynomial Y on unexposed rows.

Each coefficient bit costs poly(n) N^.34 from Q114 Section 2.
Above those bits we can use **any fixed polylogarithmic Boolean
depth** with polynomial size arithmetic, since the 4^depth literal
factor is 2^o(n). All field operations here are explicit: addition
is XOR, multiplication uses bilinear products with fixed binary
structure constants, and squaring is linear. Division by a nonzero
leading coefficient uses its power N-2, a balanced product of
<=n fixed iterated squarings applied in parallel. Thus all have
polylogarithmic depth over fan-in-two Boolean gates. Choose the
degree by parallel first-nonzero tests. One can try all m in
parallel, using harmless monic defaults for inactive branches.

## 3. List the possible roots with shallow operations

For a fixed monic specialization f(Y) of degree m, work in the
m-dimensional algebra A=K[Y]/(f). It need not be a field. We
describe the bit tests in full, since enumerating all of K in the
*printed* reader would lose the saving.

Take the separating binary maps L of Q114 Section 2 with d=D.
For a map, tag a, and bit position j we want to know whether
there exists a root y in K with L y=a and y_j=1. Pack the k+1
binary differences from those requirements into one field element
B(y), padding the other bits with zero. Eventually k+1<=n.
On K, B is the sum of a constant and a binary linear map.
It is represented by a polynomial

    B(Y)=b + sum_(i=0)^(n-1) b_i Y^(2^i).

Indeed the n Frobenius powers are linearly independent over K
as functions, by the root bound since 2^(n-1)<N. Counting binary
linear maps gives spanning. The coefficients can be found on a
binary basis by linear equations during compilation.

Let R(Y)=Y^N-Y. For each of m+1 fixed distinct scalars t in K
test whether multiplication by

    R(Y) + t B(Y)   in A

has determinant zero. Accept iff **all** m+1 tests say zero.
Multiplication by a polynomial is invertible modulo f exactly
when it is coprime to f: use the Bezout identity, or apply a
putative inverse to 1. Noncoprimality is equivalent to having
a common root in a splitting field, regardless of multiplicity.
A root satisfying the required conditions gives all zeros. In
the other direction, unless some root of f makes both R and B
zero, each of at most m distinct roots makes R+tB zero for at
most one t. They cannot cover m+1 tests. A simultaneous root
belongs to K because R vanishes precisely on K. This second
equation is needed: evaluating B at an extension-field root
need not test its binary coordinates.

For each (L,a) return the vector of n such test bits. Its
coordinates may witness different roots if the tag is not
isolating, which is harmless. There are at most D distinct roots
in K. For a separating map and the correct tag the vector is
exactly G(v), at every exposed v. Thus a polynomial-size list
covers all required addresses.

## 4. Explicit depth bound for the tests

All the following matrices have polynomial dimension. The matrix
T for multiplication by Y modulo the monic f is the shift with
last column supplied by the coefficients of f. Obtain the
representations of Y^i through i=2m by balanced powers of T
applied to the vector of 1. Squaring on A is a **binary linear
map**: square each coefficient and multiply by the corresponding
Y^(2i) representation. This supplies its full mn by mn binary
matrix. Power that matrix to exponents 0,...,n by balanced products
to get all the required Frobenius powers of Y. This avoids a
chain of n dependent evaluations. Obtain B,R and each multiplication
matrix by the formulas above and linear combination of the T^i.
Matrix products and sums have polylogarithmic Boolean depth.

For completeness a division-free determinant procedure suffices.
For a square matrix H partition off its first row and column as
(a,b;c,W). In formal series in z,

    det(I-zH) = det(I-zW) (1-za-z^2 b (I-zW)^(-1) c).

Block elimination proves the equality since I-zW has inverse
sum_(i>=0) z^i W^i. For every successive principal tail compute
the parenthesized series through order m **independently**, by
balanced matrix powers. Multiply all these series modulo z^(m+1)
by balanced convolution. The coefficient at m is (-1)^m det H.
All matrix products, field operations and convolutions above
have polynomial size and polylogarithmic depth, even in
characteristic two. This includes non-squarefree f. No division
by an integer or large-field random evaluation is involved.

Consequently the folded proposal bits have price N^(.34+o(1)).
Apply Q114 Section 4 with these lists. All orientation, collision,
error and routing estimates there hold, including the N^.36
eventual price *after* the balanced relation product. This
proves Section 1.

## 5. Examples and gap

Here are two sufficient structural conditions, each at every cut
and orientation. Conditions on profiles precede the choice of
fold multipliers.

* Suppose for each live v the entire profile is among D possible
  profiles. For profile i, each entry has the form a_(i,w)(v)/b_i(v)
  over K with denominator common to that profile and nonzero on
  the live domain. Numerators and denominators have binary-variable
  degree <=floor(n/(24D)), with K coefficients. After scalar folds
  the i-th answer is A_i(v)/b_i(v) with the same bound, by linearity.
  The product of b_i(v)Y-A_i(v) witnesses (115.1). As in Q114
  allow <=N^.05 exceptional v: multiply this equation by the
  degree-floor(n/64) separator there at every point outside its
  exceptional span. Products fit the degree limit and remain
  nonzero as polynomials there. This includes the polynomial
  profiles of Q114.
* More generally suppose every entry of the profile at v is
  a_(w)(v)+b_(w)(v) z(v), with z(v) any selected root in K of
  a common monic polynomial g(v,Z) of degree D in Z. Suppose
  the degrees in v of its coefficients are <=r, and those of
  the a,b are <=p with r+D p<=floor(n/16). No division or choice
  of z is supplied. Then G=A+B z after folding, and the formal
  expansion B^D g(v,(Y-A)/B) is a monic polynomial in Y, with
  coefficients of degrees <=r+D p. Even at B=0 its specialization
  is (Y-A)^D. Thus all rows are exposed. This condition permits
  an implicit algebraic choice instead of D explicit maps.

One can also check exposure without either description. Conversely,
if all relations through the observed points specialize to the zero
polynomial on too many rows, this method has no list guarantee
there. There is no proof of adequate exposure for general short
circuits, nor a bound on the complexity of the selected root as
a function of v without using the later folds.
