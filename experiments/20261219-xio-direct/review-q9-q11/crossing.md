# Omit a private midpoint by common slice labels

20 December 2026. **Keep, partial; internal proof.** A new direct
join for [December B](../plan.md) and [balanced relays](relays.md).
The midpoint need not be a listed vertex, an affine function of
the two ends, or given to the compiler. We use no assumptions.
The numerical parameters are conservative.

## 1. A two-child theorem

Fix the polynomial input bound s, N=2^n, positive NOT, CNOT and
two-control Toffoli with the usual distinct wires, rightmost acts
first. Write y=P(x). Set

    q=floor(.16 n),     d=floor(.02 n),     b=floor(2^(-20) n),
    M=2^b,             m=n-b.

Suppose a witnessing split of the computation has midpoint z:

    z=F(x)=G(y).

Thus the executed halves are F and G^(-1), **not** F and G.
Here is one sufficient class:

* F and G are permutations of binary algebraic degree <=d.
* F is affine on every coset of some coordinate 2q-space K_x.
  G is affine on every coset of a possibly unrelated coordinate
  2q-space K_y. The linear part can be different on each coset.
  More generally the spaces may come from any deterministic
  poly(N,s) list on the endpoint alone. All coordinate subsets
  already fit. Neither choice need be supplied.

**Conclusion.** Deterministic bounded poly(N,s) generation gives
identical whole words on **all** spellings of every such endpoint,
with exact functionality, same wires and eventual public length

    2^floor((1-2^(-22))n).

The test uses the table P only. No degree bound on F^(-1), G^(-1),
P or P^(-1) is imposed. No bound on intermediate wire rank or
number of gates in a half is used. It is enough that each half
toward the cut have the stated property **after a common arbitrary
bijective relabeling of z**. Even the relabeling or split can be
different for the two requirements: for K_x one needs F slice
affine and G of degree <=d, both of degree <=d overall, and for
K_y the reverse. Only the two ends are fixed.

For example a half toward the cut can have coordinates

    c_i(v) + sum_j L_ij(v) u_j,                   |u|=2q,

where v denotes the other inputs, the degrees of c,L are <=d,d-1
respectively, and the map is bijective. The image flats can have
different directions, all wires can participate, and the two
halves need no matching partitions or coefficient tables. Another
sufficient condition for slice affinity is that the interaction
graph of each map **toward** the cut has an independent set of size 2q (join
two variables occurring together in a monomial of any coordinate).
The algorithm does not know these polynomials.

This differs from using the midpoint as a relay in a public
dictionary. Common functions need not span just n+1 dimensions,
and we never pick a basis giving n midpoint coordinates. Unlike
the early-bit interface of [Q23](../parallel-graph.md), neither
half must predict any specified linear masks of the opposite end.

## 2. Selecting the common labels

Use the square-free polynomial space R of degree <=d on n bits.
For K write R(K) for its subspace affine on each K-coset. In a
basis adapted to K this just removes monomials using two or more
live coordinates. Affine substitution cannot increase degree.
For each K_x try the space of pairs

    f in R(K_x),  g in R,   f(x)=g(P(x)) on all N records.      (C)

This is linear elimination on known tables. For K_y interchange
the restrictions on f and g. A witness from Section 1 implies that
the common evaluations separate the records, by the n coordinates
of the indicated midpoint. Conversely, for a separating space
the simultaneous equalities f(x)=g(y) on **independent arguments**
cut out precisely the graph of P. Select <=2n+1 actual pairs
with this property: at every still separated off-graph point a
uniform linear combination detects the mismatch with probability
1/2. Fix its coefficients by conditional expectations to eliminate
at least half the remaining detectable points, and repeat. All
tests, choices of spaces and ties use only P and public parameters.

One can admit a slightly larger class. Require at most N/M^2
off-graph pairs undetected by the full space in each orientation;
the same halving retains exactly that undetected set. In particular
almost-injective common labels suffice when this **pair** count
holds. We still require equality on every true record in (C).

The number of possible monomials in one selected polynomial is
at most 2^(n H_2(.02)) with H_2(.02)<.142 by the binomial bound.
We pay this per polynomial, not once per candidate midpoint.

**Stronger three-piece theorem.** In fact allow

    P = G^(-1) L F

with the same conditions on F,G and any middle permutation L
whose graph is the common zero set on (z,t) of equations affine
in each argument separately. In other words, allow constants,
linear terms and arbitrary sums of z_i t_j. Neither L nor any
of these equations need be given. For instance a sequence of
updates t_i=z_i+sum_(j<i) t_j l_ij(z), with the l_ij depending
affinely on earlier z bits, is triangular and qualifies, as do
arbitrary affine coordinate changes of its two sides.

For this version replace (C) by the full linear space of
polynomials on (x,y) of total degree <=2d, vanishing on every
actual pair, and affine along the selected live space on the
active side at every fixed value of the opposite argument.
Use **bidegree <=(d,d)** as well. In adapted coordinates just
delete the forbidden monomials. The graph equations of L after
substitution z=F(x), t=G(y) belong to this space and cut out the
graph of P because F,G are bijections. The same halving proof
applies. For the price in Section 4 the coefficient polynomials
in w now have degree <=2d, so for this stronger version use
**d=floor(.01 n)**. The final bound is unchanged. Alternatively
one can directly require degree <=floor(.02 n) on (x,y) and
the indicated slice affinity for a defining system in each
orientation, without any specified decomposition. The compiler
can try both this and (C) in deterministic order.

**Other signal families.** In (C) alone the spaces on either
side can instead be spans of public lists of bit tables, given
whole-product programs of total length <=poly(n) 2^(.142 n)
per list. Impose slice affinity on the active combinations by
linear constraints on the tables. The coefficient evaluation
in Section 4 simply evaluates a selected XOR at zero and the
unit choices after substituting affine arguments; a one-bit
instruction conditioned on an affine bit costs poly(n) by
the parity rule and a constant number of renamed cycles. This
variant permits high-degree functions, e.g. lists of arbitrary
affine flat indicators. All lists must come from the endpoint
and public parameters with the same bounded work as before.

## 3. Leave q live directions at every switch

Use the pile routing of [row-route](../binary-route/row-route.md)
Sections 3-5. We give the changes to the address distribution and
to its parity predicates. Put h=floor(m/2). At position i from 0
to m the bucket address consists of

    Y[1..i] followed by X[i+1..m].

The X rows are independent affine forms on x, and Y rows are
independently drawn on y. An unrestricted row is uniform; a
restricted X row is uniform subject to annihilating K_x in its
linear part, and similarly for Y. Use:

* All first h X rows unrestricted; of the last m-h, exactly q
  unrestricted and the others restricted.
* Of the first h Y rows exactly q unrestricted and the others
  restricted; all last m-h unrestricted.

Use any fixed positions for the q choices. At every address at
least 2q selected rows are unrestricted: the middle has exactly
2q, and moving away replaces rows by unrestricted ones. At each
internal position take 4b independent unrestricted affine tag bits
on x. The ends will use affine completions on their own side.

Here is the balance proof. For a pair of different records whose
differences belong to neither corresponding K, the collision
probability is 2^(-m). If both differences belong to their K's,
the unrestricted rows give <=2^(-2q). If only the x difference
does, then for i<=h there are q+h-i unrestricted X rows and i
effective Y rows, and for i>=h the i Y rows alone suffice, since
h>=2q. The other case is symmetric (use m-h). Each of the three
exceptional classes has <=N 2^(2q) ordered pairs by bijectivity.
Consequently, for the squared bucket deviations W from M and the
internal ordered address-and-tag collisions Z, per position

    E W <= 4N,     E Z <= (NM+3N) 2^(-4b) <= 4N/M^3.

Indeed add the diagonal for W, then subtract NM. Minimize the
sum of W+M^3 Z over positions by conditional expectations. As in
[Q44](../visible-rank.md) Section 4 the collision probabilities
are those of binary linear systems in unfixed coefficients. This
gives totals O(n N) and O(n N/M^3) respectively. A dependence
modulo constants among any address rows on the ambient **pair**
cube would empty half the buckets, contradicting the W bound
eventually. In particular both end addresses have full rank on
their own n bits. Complete them by b affine bits with fixed ties,
using these bits as the end tags padded by leading zeros. Each
end ordering is just an affine map and has no collisions.

Between i and i+1, the m-1 unchanged rows are Y[1..i] and
X[i+2..m]. If i<=h, at most q of the Y rows act on K_y; if
i>h, at most q of the X rows act on K_x. In the first case
choose any q-space H inside K_y killed by all unchanged Y rows;
in the second do this on the x side. This is the reason for
putting only half the live rank into unrestricted rows on each
side near the middle. Simply hiding both whole K's there would
not justify the collision bound.

## 4. A parity predicate for the whole join

Fix the switch and old and new names (one changing bit and the
respective tag). Write w for the unchanged address. The ambient
pair (x,y) has 2n coordinates. Subject to the m-1 independent
unchanged rows it is an affine function of w and n+b+1 free
bits. Use the q selected directions H, supported entirely on
the chosen side, as the first q free directions. Enumerate only
the other

    n+b+1-q

bits in the printed parity. For a fixed enumerated choice the
remaining variables v are q formal bits, not physical wires.
Use the equalities (C) selected **for that side**, together with
the two affine name tests. These are simultaneous linear equations
in v, with coefficients that are polynomials of degree <=d in w.
Indeed the opposite argument does not vary with v, while the
active one varies inside a coset of K. Read the coefficients
by substitution, or by evaluating at zero and the q units and
adding the value at zero. This argument needs only slice affinity,
not constant derivatives or an affine inverse to the slice map.

The parity of the number of v satisfying the equations is one
exactly when the coefficient and augmented matrices both have
rank q. Inconsistent systems give zero; a positive-dimensional
solution space has even size. Use the binary fan-in depth
O(log^2 n) rank calculation of
[project](../binary-route/project.md) Section 2 on these O(n)
rows and columns. Print coefficient polynomials by whole-product
five-state parity of balanced monomials. Each costs
poly(n) 2^(.142 n), also after affine substitution. The depth
overhead including all copies is 2^O(log^2 n). Linear-price XOR
over the enumerated choices therefore costs per predicate at most

    2^(n+b+1-q+.142 n+O(log^2 n)).

In the extension with extra pairs, correct each parity *once*
by XORing the direct equality tests on w for the extra constant
pairs having the specified names. Instead, to avoid charging
this correction through every sorting formula, one can simply
discard in the analysis every pile containing an extra pair,
keeping the original parity programs unmodified. Use this latter
option: the number of affected slots per step is <=2M N/M^2.
No detection at execution is required.

In particular there is no query to either child at execution,
no branching over choices of the hidden coordinate system, and
no multiplication of the two polynomial reader lengths.

## 5. Total price and exactness

Use exactly the canonical tag ordering, overflow assignment,
two reserved slots per pile and paired insertion sorts of
row-route Sections 3-5. On a pile without name repetitions or
extra pairs the preceding parities give the true partial matching.
On the other piles the sort still implements a permutation. The
4096 b + O(log n) depth above the predicates, five-state expansion
and O(M^3) conditional requests there give total printed exponent

    n-q+.142 n+8200 b+O(log^2 n) < .995 n

eventually, including repeated uses. This uses
8200/2^20<.00783. The endpoint affine changes are printed by
binary elimination. Repeated names lose O(M sum Z) slots,
extra pairs O(n N/M), and the reserves O(n N/M). Overflow at
all positions loses poly(n) N/sqrt(M) slots by Cauchy-Schwarz
on W. The ideal label maps telescope. Correct the resulting
disagreement with P exactly once by the sparse even construction
in [Q24](../orbit-copies.md) Section 1; both permutations are
even at n>=4. This costs poly(n) N 2^(-b/2), leaving slack for
the claimed length. Verification, table work and generation are
bounded poly(N,s), including on failed inputs. Use deterministic
padding by neutral pairs and the five-letter identity, the
verified original fallback, and Q44's finite conventions
(empty at zero wires and the parity exception at one). On success
the gap on entire words is zero even for repeated calls with both
descriptions known.

More generally one may take q=floor(lambda n) with 0<lambda<1/4,
degree fraction delta<1/2 with H_2(delta)<lambda, and b a small
positive linear fraction with 8200 b/n strictly inside that gap.
This includes sublinear degrees at every fixed positive lambda.

## 6. Use at a balanced join

This can also be an extra edge test in the weighted search of
[relays](relays.md) Section 6. Given two **public** numberings
L,R, run the construction on R L^(-1). If their transition
factors through a private midpoint as in Section 1, the search
can replace the two halves by this single edge without including
the midpoint in its dictionary. For an odd transition use the
word before final repair and retain the disagreement bound;
charge poly(n) 2^((1-2^(-22))n) for the edge and its eventual
repair. Disagreements add under composition, so a single sparse
even correction at the final even endpoint suffices. For example
up to 2^floor(2^(-24)n) such edges still leave a fixed saving,
with the analogous total cost cap on other edges. These prices
require adjusting the relay budgets, not the much smaller
numerical cap of that earlier example. At the top join the two
numberings can simply be id and P.

**Gap.** A successful child search does not itself ensure common
labels of the indicated degree and slice behavior at the parent.
There is no proof here of such labels for all short products.
The claim is an explicit midpoint-removal mechanism under those
conditions; it needs no successful reconstruction of either half.
