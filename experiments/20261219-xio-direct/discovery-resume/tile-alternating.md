# Coupled binary forms: one elimination for all cuts

21 December 2026 on 146675c with the experiment delta.
[Opposite flags](tile-morphisms.md), [problem](../constructive-resume/bilinear-bottom.md).
**Unconditional forward lemma for a different morphism.**
Use the supplied global dictionary H, supplied coefficients
and supplied W by R_t factor pairs of the companion note,
with the same call, price and comparison conventions.

## 1. Alternating morphism

In each component use ordered tiles 1,...,q and public
maps L_t:F_2^W -> A, with images C_1 subset ... subset
C_q=A. Define

    P(E) = sum_t L_t (E_t+E_t^tr) L_t^tr.                     (A1)

Require im H=ker P globally, taking the direct sum of
these outputs. Here each column pair contributes
u v^tr+v u^tr where u,v are the images of the two
supplied columns. This is alternating, even in
characteristic two: the diagonal is zero. It need
not vanish separately on the tiles of a difference.
One can also put different maps on the two factors
if their images are the same C_t and the summand
is defined as L_t E_t D_t^tr plus its transpose.

**Result.** One can publish the common law of the
companion note with the original R_t slots on every
tile. In fact there is an exact simultaneous test
of which other capacities suffice. Work in a fixed
basis with each C_t an initial coordinate space.
On the common alternating tensor Z=P(E), for each
cut after t put O=the coordinates outside C_t and

    r_t=rank Z[O,:],    s_t=rank Z[O,O],
    nu_t = r_t - s_t/2,       C_0=0.                           (A2)

For any proposed capacities k_t the test is

    nu_t <= sum_(j>t) k_j           for 0<=t<=q.              (A3)

No division by two in the field is involved.

## 2. Necessity

Suppose m pairs are used past t. Write their 2m
columns as B, and let J exchange the two coordinates
of each pair. The earlier contributions vanish on
the outside rows. Thus

    Z[O,:]=B_O J B^tr,       Z[O,O]=B_O J B_O^tr.

Let K be the span of the rows of B_O in the 2m-space,
k=dim K. Then r_t<=k, and s_t is the rank of the
alternating pairing J restricted to K, since taking
a spanning list of vectors rather than a basis merely
adds dependent rows and columns. Its radical has
dimension k-s_t and is contained in the orthogonal
space of dimension 2m-k by nondegeneracy of J.
Therefore r_t-s_t/2<=k-s_t/2<=m. This argument uses
the supplied factors as a witness, not a basis assumed
common to the two calls.

## 3. Sufficiency

Peel pairs off Z. In the current nonzero matrix A0
take the largest index i of a nonzero row, then the
largest j with A0[i,j]=1. We have j<i since A0 is
alternating and all rows past i are zero. Put

    u=A0[:,j],   v=A0[:,i],   A1=A0+u v^tr+v u^tr.

The two pivot rows and columns vanish. Indeed the
two-column array (u,v) is the identity on the ordered
rows i,j. Continue on A1, preserving all earlier
zero rows. The last nonzero coordinates of u,v are
i,j respectively. Every pivot coordinate is distinct
over the entire run. Write B for all columns so
obtained. They are independent by the distinct last
coordinates and Z=B J B^tr.

For every outside suffix O, the nonzero columns of
B_O are exactly those with last coordinate in O,
and are still independent. Consequently r_t counts
these columns (J B^tr has full row rank), and s_t is
twice the number of pairs **both** of whose columns
survive there. For the latter, singletons give zero
in the restricted alternating product, and the complete
pairs form an independent column array with invertible
pairing. This proves evenness of s_t, also for t=0.
Thus nu_t counts exactly the pairs with at least one
column outside C_t. The same peeling has attained every
lower bound in (A2) simultaneously.

Assign each pair to any available slot from the birth
of its larger pivot onward. These are nested suffix
intervals; (A3) gives a matching by processing latest
births first. Use fixed order within ties. Lift the
two columns by public sections of the two tile maps.
The **ordered** product on that slot is the first
lift times the second transpose, not its alternating
sum. The morphism, not the physical reader, performs
the symmetrization. Pad unused slots by zero. Finish
by the single global translation (T4) of the companion
note. This proves equality of the literal factor and
coefficient fields, with bounded polynomial work.

## 4. Quadratic version

Another linear morphism on the **entries of E** retains
the homogeneous quadratic polynomial

    P2(E)(x) = sum_t x^tr L_t E_t L_t^tr x.                    (A4)

Take im H=ker P2 in this case. Keep one coefficient
per square and one per pair of different variables.
These coordinates also describe the same function on
binary arguments under x_i^2=x_i. Allow D_t on the
second factor as above. Polarization gives (A1).
Apply the alternating construction to that common
polarization with the original capacities. Subtract
the resulting quadratic polynomial from (A4). Only
a sum of squares is left. Over F2 this is

    (sum_i d_i x_i)^2

with d_i exactly the common remaining square coefficients.
Put this one pair d,d in an extra slot on the last
tile via its two sections, including d=0. Then apply
(T4) with P2 instead of P. Thus **one extra slot per
chain**, not per pivot, suffices. A purely square
input with zero polarization illustrates why the
polar calculation alone cannot be used for (A4).

## 5. Boundaries and domains

One pair crossing a cut, with one column on each side,
can give r_t=1 and s_t=0; it uses one later slot,
not half a slot. Two outside columns of a complete
independent pair give r_t=s_t=2 and again one slot.
At zero Z no pair is needed for (A1). Repeated and
dependent supplied columns were never required to
match or even to be nonzero.

Public local basis changes, passive blocks, scalar
tile mixing, and independent additional dictionary
columns can be handled as in the companion note,
charging all extra slots and routing. E.g. take two
active w by w corners, w<=W/T, in each pair of tiles.
The kernel of (A1) there consists of pairs (A,B)
with A+B symmetric. A free matrix A and the upper
triangle of that symmetric matrix are a dictionary
of O(w^2) bits, with each entry read by a constant
number of fixed scans. Choices with A nonsymmetric
require a coupled change, not two allowed isolated
ones. The rest of each tile uses the passive rule.
This realizes a short concrete family but is not
a decomposition theorem for arbitrary H. All objects
are constructed from a supplied tape; the argument
does not provide an issuer on a bare answer table.
