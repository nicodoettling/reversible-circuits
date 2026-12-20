# Q65. A sparse linear code for a random-address reader

20 December 2026. **Author proof.** [December B](plan.md), N=2^n,
rightmost acts first. This note gives an explicit code and correction
procedure for [Q66](average-issuer.md). They use no security assumption.
The application will require a new initial short publication algorithm,
not a new assumption. The code need only correct a single requested
bit per decoding call. We account for the whole Boolean computation
above the addressed readings, not just the number of probes.

## 1. Statement

Let M=2^m, m=Theta(n). Let delta in (0,1] be an explicit inverse
polynomial or larger, e.g. a fixed positive rational. All rates
used by the algorithm can be taken rational with polynomial bit
length. For ease of the depth bounds round delta down to a power
of two, changing it by at most a factor two. Fix 0<alpha<=1/8
rational, e.g. 1/16. We construct a fixed binary linear code A
on M bits, in packets of equal length. It has:

* At most M^(1+alpha+o(1)) bits in all (a power of two), and
  each bit uses at most M^(2 alpha) message bits, at predetermined
  public positions. Coefficients and positions are obtainable in
  bounded poly(N) total time.
* Let any collection of at least delta/4 of the packets be declared
  available. From this collection alone one can publicly assign each
  original bit to one available packet containing it, except for at
  most M^(1-alpha+o(1)) exceptional bits. Encode any exceptions
  directly. Both the assignment and the ordered exceptional list
  are source-independent given the collection.
* Within a packet with true message bits x and alleged encoded
  bits w, let corr be the mean sign of agreement between w and
  the true encoding, over **all bits of that packet**. Allow w
  completely arbitrary. Fix a requested bit before drawing a
  random point in this packet. Supply just the exact field value
  of the true message polynomial there (an O(log^2 n)-bit anchor).
  If corr>=rho, for any specified inverse polynomial rho<=1,
  the decoder gives a correct vote with probability >=rho/8.
  For **every** w it gives a wrong vote with probability <=rho/32.
  Its third possible response is abstention. The code dimensions
  use rho; we take rho=delta/16 in the application.
* The decoder uses 2^o(n) probes and bounded fan-in depth
  polylog(n) above the probes and the anchor. Its query indices
  depend only on public parameters, requested address, assignment
  and anchor **location**, not on the message, anchor value or
  received word. The same location can be used simultaneously
  in all packets. The field value is common to all requests
  in a given packet, hence only M^(1-alpha+o(1)) bits are
  needed to supply one anchor for every packet.

There is no claim of efficient decoding without the anchor. The
vote guarantee is over the fresh location **after** w is fixed.

## 2. Sparse packets

Set b=floor(alpha m), d=2^b, T=M/d. Partition the M message
bits into T groups of d consecutive bits. On the binary space
of size T use a multiset S of d shifts with every nonconstant
character average at most lambda in absolute value, with

    lambda <= 8 sqrt((m+1)/d)

eventually. Packet t contains all bits of groups t+u for u in S
with multiplicity, in public order. Thus its message has D=d^2
bits. Use the same inner code for all T packets.

For an explicit construction take lambda a dyadic number between
4 and 8 times sqrt((m+1)/d) using squared comparisons, and
z=1+lambda. For independent uniform shifts, the expectation of

    sum_{a!=0} ( z^(sum_u chi_a(u)) + z^(-sum_u chi_a(u)) )

is 2(T-1)((z+1/z)/2)^d < z^(lambda d), since log z >=
3 lambda/4 eventually and (z+1/z)/2 <=1+lambda^2/2. Fix
each shift minimizing the conditional expectation, with fixed
ties. These comparisons use only rational powers with integer
exponents and polynomially many bits in N. The final bound implies
the character claim. This is the elementary shift construction used
in [the translation pool note](review-q9-q11/menu-directions.md)
with a different degree.

If G is the set of available packets of density g, the fraction
of a group's incidences going to G has mean g and variance at most
lambda^2 g(1-g): expand the centered indicator in the orthonormal
binary characters, on which the average over S acts diagonally.
The fraction with no such incidence is at most lambda^2/g. Assign
the first available incidence at each covered group. With g>=delta/4
this leaves at most 4 M lambda^2/delta exceptional bits as claimed.
Cap the direct list at the ceiling of this bound and use a dummy
output if the public density test fails.

## 3. Inner encoding

Use the field F of size q=2^s. With rho as in Section 1 define

    L=ceil(16/rho^2),                 B=ceil(512 L/rho),

    r=ceil(log2(n+2))^2,            k=2^r,
    t=ceil(log2(D)/r),                D<=k^t<D k.

Take q the least power of two >= 1024 B t k/rho. Then the
per-line work polynomial in q would not necessarily have small
enough depth if q were exponential in n. Here log q=O(log^2 n),
so all such work has size 2^o(n) and polylog(n) depth when done
as below.

Choose a fixed binary field basis and k different elements as
nodes. Interpolate the D bits (zero padded) on their t-fold grid
to the polynomial F_x of individual degrees <k. Tensor products
of the univariate Lagrange basis give this map and show it
is binary linear. Its total degree is at most H=t(k-1). For
each point v in F^t and each s-bit word a, put the bit

    a dot bits(F_x(v))

in the packet. Its length q^(t+1) is D 2^o(n): indeed
log2 q = r + O(log n), and t=O(n/log^2 n). Thus across
all packets the length is M d 2^o(n). All fields and linear
coefficients can be computed in poly(N) time; for example
construct the binary field by the first irreducible polynomial
of degree s, using exhaustive polynomial division for this small
degree. All controlling data can be tabulated publicly.

## 4. Correct, wrong, or abstain

The requested bit is a value at a node x0 of the interpolation
grid. Draw the anchor y uniformly from F^t. Abstain if y=x0.
Otherwise consider the line through the two points. Put parameter
zero at x0 and normalize the direction by making its first nonzero
coordinate 1. Thus conditional on this line the parameter a0
of y is uniform **nonzero** in F. All computations producing
the next polynomial Q use just the line in this canonical order
and w. In particular do not put y at parameter 1.

Read the q^2 bits on the line. At each parameter z, include
in the list each field value whose binary linear encoding there
has sign correlation at least rho/4 with the received q bits.
Distinct linear characters are orthogonal; by the squared norm
of the received sign function there are <=L entries per list.
Set

    A0=floor(rho q/128),        b0=A0+B H <=rho q/64.

Choose a nonzero bivariate polynomial Q of degrees <=A0 in
its first variable and <=B in its second, vanishing on all
listed pairs (z,value). There are (A0+1)(B+1)>q L coefficients
and at most q L homogeneous conditions. Choose deterministically
by linear equations. Write f(z) for the true line restriction,
of degree <=H. It is not given.

If the mean correlation on this line is >=rho/2, at least
rho/4 of its q positions list f(z) (average the correlations,
each at most one). Hence Q(z,f(z)) is identically zero by the
degree bound b0. In general require the test Q(a0,f(a0))=0,
using the supplied anchor. If it fails, abstain.

* When Q(z,f(z)) is not identically zero, this test passes
  with probability <=b0/(q-1) given the line.
* Otherwise factor **in the proof only**
  Q(z,Y)=(Y-f(z))^j R(z,Y), taking j>=1 maximal.
  Then R(z,f(z)) is not identically zero. Its degree is
  at most b0: dividing by the monic Y-f(z) does not increase
  weighted degree for weights (1,H), as is seen by successively
  cancelling leading Y terms. Except with probability <=b0/(q-1)
  the specialization of Q at a0 therefore has the root f(a0)
  with multiplicity exactly j. Section 5 recovers f(0) in that
  case. Output the corresponding bit when it is a binary value;
  otherwise abstain.

The wrong-vote probability is <=rho/32, on every line in either
case. For corr>=rho, conditional on y!=x0 the mean correlation
of a uniform such line is at least rho-2/q: give x0 weight
1/q and spread the rest equally over all other points. Hence
at least rho/4 of lines have mean >=rho/2. Using the latter
bound, the probability of y=x0 and b0/(q-1), the unconditional
correct vote probability is >=rho/8. All constants hold at the
chosen q for sufficiently large n.

## 5. Short reconstruction from a single anchor

Here is a linear procedure even for a repeated root in
characteristic two. Let c=f(a0) be given and compute the
multiplicity j of c in Q(a0,Y). If the specialization is
zero or j=0, abstain. Work in a truncated bivariate ring

    L0=B H+1,             L1=L0+B,
    D0=F[u,w]/(u^L0, w^L1),     Q0=Q(a0+u,c+w).

Use ordinary linear equations over F to find any multiple
of Q0 in D0 of the form

    w^j + sum_{i<j} A_i(u) w^i.                                    (65.1)

That is, solve for the coefficient arrays of the A_i and of
an unconstrained multiplier, equating all L0 L1 coefficients.
Abstain on inconsistency. Let e be the largest power of two
dividing j. Take the coefficients of A_(j-e) at powers e k'
for 0<=k'<=H and apply inverse e-th powering in F. Use these
as coefficients of a polynomial g in u. Return c+g(-a0).

For verification suppose the good multiplicity case of Section 4
holds and let g0(u)=f(a0+u)-c. Now Q0 is (w-g0)^j times a unit:
the other factor has nonzero constant coefficient, and (u,w)
is nilpotent. Thus (w-g0)^j is a solution. It is **unique** in
the form (65.1). Indeed over E=F[u]/(u^L0) the extra relation
w^L1=0 is already implied modulo (w-g0)^j: expand
w^L1=((w-g0)+g0)^L1, using g0 divisible by u. Each term either
has at least j factors w-g0 or at least L0 factors g0.
In E[w] division by a monic polynomial works over this ring,
so a multiple of degree <j must vanish. This proves uniqueness
by subtraction. Since j/e is odd, the coefficient of w^(j-e)
in (w-g0)^j=((w^e+g0^e))^(j/e) is g0^e. Its degree is at
most e H<L0. The coefficient selection and inverse Frobenius
therefore give exactly g0, with no division by a vanishing
derivative. This includes constant f and pure powers of two j.
The algorithm computes neither a factorization nor a list of
global polynomials.

All field equations, including selection of a nonzero Q, use
binary linear systems of dimension poly(q,n). To choose Q, try
fixing each binary coefficient bit to one in parallel and use
the first consistent system. To solve any of the systems, take
the columns increasing rank in successive prefixes. Feasibility
is a rank test with the right side appended. In a feasible system
the coefficient on a selected column is zero exactly when
removing that column from the selected basis still spans the
right side. Fill all nonbasis positions with zero. These parallel
rank tests have bounded fan-in depth O(log^2(q n)) by the
[internal determinant calculation](binary-route/project.md)
Section 2. Try all j in parallel if necessary. Field operations,
expansions by the binomial theorem, shifts of coordinates, list
counting and tie choices use only polynomially many operations
in q,n at polylogarithmic depth in q n, by binary field tables
and balanced arithmetic. Vanishing conditions can simply be
zero rows for unlisted pairs. The probe schedule is fixed by
the geometric line. For q as chosen this gives depth polylog(n)
and 2^o(n) physical copies after whole-product conversion.

**Scope.** The data used to choose Q may be globally dependent
and wrong almost everywhere on some lines. They must be fixed
before the anchor location is chosen. Access to the true
anchor value, paid for separately, is essential. The lemma
does not reconstruct any secret representation or use a
cryptographic hypothesis. The [publication application](average-issuer.md)
only requests bits of the compiler's own intended table.
