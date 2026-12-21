# A conditional sampler and a geometric use of the address keys

21 December 2026 on 146675c with direct drafts.
[Graph reduction](selector-graph.md), [Q228](../selector-keys.md).
**Exact forward identities and two bounded publishers at different
prices. The low-price publisher has an outstanding matching step.**
Use the full graph experiment (S1)-(S3), its Q228 parameters and
its B contract. No missing product is used at either algorithm.

## 1. Conditional sampling before compression

For orientation take a tile t of R, write E_t for its W^2 by k
slice, and let p,f be the supplied pivot and tile products.
The map on one tile is f_t+E_t p. Independently of the message
choose an auxiliary tile Z_t (zero suffices). On full row rank
take a right inverse C_t of E_t and form

    a_t = p + C_t(f_t+Z_t) + (Id+C_t E_t) h_t                 (T1)

with fresh independent fair k-bit h_t. Its conditional law is
uniform on E_t a_t=f_t+E_t p+Z_t: the last linear term projects
onto the kernel. Thus it is literally the same for either input
of (S2), jointly over all tiles and with all companion inputs
retained, if the Z_t are common. With public zero Z_t the reader
just takes e_j a_t. Rank failure can instead issue the common
bits of the tile in a fixed fallback. At u nonzero the probability
of any rank failure is at most

    (M'/W^2) 2^(W^2-(k-1)).

Indeed restrict each row to a complement of the line of u.
These restrictions are iid fair by (S1); take a union bound over
their nonempty sums. The rank test uses only E. On u=0 in the
graph experiment charge its original probability as in Section 3
of the reduction, not a resampling of the unknown u.

This exact local draw alone misses the price. Even reducing every
a_t to its W^2 independent coordinates charges M' bits per row.
The following bypass instead has one header and can use offline
tables that need not have low rank.

## 2. A global header with a movable product remainder

Choose a public binary linear map A of shape M' by k and an
invertible linear relabeling B of the M' output coordinates.
Choose them in setup from E and fresh coins. No access to the
product lists or a designation. The key condition in the proof
is a **single equality**, not agreement on a spanning family:

    A u = 0.                                                  (T2)

Equivalently writing L=E+A, require L u=w. Neither u nor w
is computed by the setup. The second requirement is **only on
the supplied side**, a short ordinary matrix representation of

    G = B(f+L p).                                             (T3)

In particular L need not preserve low rank on all inputs, or
even map the supplied p to a low rank table. Only the displayed
sum after relabeling matters. Take rank bound R0=T^4 per tile,
with the extension in Section 4 if desired.

Compute a single k-bit header c=pi_A p by eliminating from
the supplied vector the kernel of A, keeping its first
independent column coordinates. This is projection, not a solve
for an absent message: for a nonbasis column subtract its bit
times that column's dependence relation. Then A c=A p and
pi_A x=pi_A y whenever A x=A y. Alternatively add a fresh
uniform kernel vector to c as in (T1), once for the whole row.
For each tile of G use fixed ordered independent columns of G
and their coordinate rows padded through R0. These are factors
of the new **common** residual, not factors of the opposite
packet. Issue c and these records. The read is

    A c + B^(-1) G = E p + f.                                 (T4)

On (T2) both headers agree (or have the identical uniform law),
and G0+G1=B(w+L u)=0. Thus the issued factors agree too. No
need to compare a requested choice of basis at differing local
spaces. This argument uses no rank of A and permits an empty
kernel, zero pivots or a rank-zero remainder. If either operand
is arbitrary the calculation (T4) still holds on fitting tapes.

Fix a canonical zero dummy on overflow in this intermediate
routine and charge its honest probability in utility. Overflow
itself and the dummy are identical on the two sides under (T2).
The usual Q228 outer verification and enabled clear Real
fallback restore exactness on every tape. With an exact publisher
fallback here instead, add the honest overflow cost once to
comparison. This explains the different accounting. All work
uses bounded binary elimination and fresh bits, in poly(N).

Take the same setup tape and fresh per-encoding coins for the
two proof calls. The l-1 companion computations are identical
even for a private setup: nothing in setup depends on which
message is changed. Thus Pr[A u!=0 or u=0]<=1/(256 C),
and honest overflow probability <=1/(1024 C),
would give (S3) directly for the dummy version. Those are *goals
for a construction*, not assumptions. The read formula can use
a more general common linear map A than the example next.

## 3. Literal pointwise relabeling, including arbitrary masks

Here is an explicit choice of formats for the algebra above.
The group can afford **dense address-dependent** changes of
basis, not just a scalar relabeling. Bundle adjacent tiles into
blocks of s tiles, s the largest power of two <=sqrt(T)/4,
eventually positive. At each position (block,x,y), B applies a
different invertible s by s matrix on the vector of tile entries
at (x,y). Use identity and fixed padding on a last short block.
In particular B may use the triangular shear

    (x0,x1) -> (x0, x1+b_j x0)

for an arbitrary independent choice at every paired address.
Here x0,x1 denote bits. No condition that b be a rectangle or
a low rank mask. To invert, store the **requested row** of
the inverse per address, at most s bits. Multiply by the s
relevant products and sum. The indices of the other lanes
are fixed functions of the block, not a private permutation.
The rank test is on B-transformed tiles, so it need not hold
in the original coordinates.

For example L can be a sum of the following fixed linear maps
on a vector c of k bits:

* Up to floor(T/4) arbitrary group-address masks b_a[j], each
  multiplying a linear form l_(a,t)(c) chosen separately on
  each tile. Compute these coefficients **privately on the
  already issued c** and store only those bits per tile.
* The same with a different linear form per (t,x) or per
  (t,y), or the sum of those two forms. Thus one address key
  bit can control W independent row coefficients and W column
  coefficients, and need not be applied to a constant flag.
* Up to floor(T/4) more masks multiplying the (x,y) entries
  of **arbitrary linear images** of c in W by W matrices,
  one such image per mask shared across tiles. Compute these
  matrices at issuance, not inside the formula. Each costs
  W^2 global choices with fixed equality predicates on x,y.
  Thus each mask may act on a different dense transform of
  the entire header, not just a single named pivot tile.

Equivalently one mask can carry the parity of all three kinds
of images before the multiplication. The address cost pays
the mask only once. The last construction does not grant
independent W by W matrices for every output tile; a private
per-tile choice among all K/W^2 header tiles would require
paying for that selection too. An optional further summand
of L can be arbitrary if evaluated on c at issuance and
given separate rank-R0 factors on each tile. In that case
charge an additional overflow event as for (T3). This
additional fit is not needed for the three displayed types.

For clarity, none of the matrices defining L or the row forms
must be printed. All physical data computed from c are common
under the comparison coupling. The read of A c uses E c once
as in (S8) with header J c, and the L c terms above. The
global cost for inverse relabeling and the stated formats is
at most

    poly(n) [(s R0 + R0 + T) M/W + T W^2 + K + M/T]
         <= poly(n) M/T.

For the first term use fixed scans of the two axes of each
tile; selecting the lane of a block changes the fixed equality
predicate. The other contributions include the optional second
factorization, the mask coefficients, the shared header images,
and verification/correction. Each addressed group bit is used
only after forming its selected argument, so the charge is
poly(n) T group occurrences, not multiplied by R0. There are a
constant number of binary product layers amid long parities.
The bounds use W>=T^1024, W^2<=2^(b/32), K<=2^(b/4+1) and the
Q228 conventions on copies. No second choice of U is issued.

## 4. Eliminate the linear prediction rule

The following stronger publisher **does not require any L**.
Take just b_a[j] for 1<=a<=floor(T/2) and the inverse
relabeling keys as above. Write V for the linear map

    V(z)[t,x,y] = sum_a b_a[t,x,y]
                       (z^1[a,t,x]+z^2[a,t,y]+z^3[a,x,y]).     (T5)

The three coefficient arrays have total dimension at most
T(2M'/W+W^2). The map is fixed at setup, but in the encoder
the choice of z from the **supplied** products may be
completely nonlinear. There is no need to have labels for
potential choices of z at setup. Use

    C0=[E | V],         h=(p,z),        c=pi_(C0) h,
    G=B(f+V z).                                                (T6)

The read is C0 c+B^(-1)G. Exactly as in (T4), on every tape
it is f+E p on fit. Even a fully dense projected coefficient
vector has the same physical format (T5). In particular this
does not require a circuit for computing the nonlinear choice
of z inside the decoder. To include a previous linear L in
this version use the corresponding tile-row, tile-column
and shared arrays applied to p, folding tile constants into
the first array.

The sole matching requirement on a pair of fitted coefficients
is

    V(z0+z1)=w.                                                (T7)

Indeed C0(h0+h1)=E u+w=0 and the two G's coincide. The z's
need not be the same or have related supports. They are never
issued before projection. Only the honest transformed rank
matters on this event. As in Section 2, the comparison includes
all the companions and setup fields; use common proof coins
for a randomized fit of the target and independently common
coins across calls of each companion. Private formation of the
matrix C0 and elimination are polynomial in N even if performed
densely. Its rows are not printed.

Here is an automatic fit for one concrete version of (T7).
Let J_V be any fixed public section on im V extended linearly
to the whole address space, e.g. by pivot rows and columns.
Choose z=J_V f privately. Then it suffices to have

    w in im V,             rank_t B(Id+V J_V) f0 <= R0
                           on every retained tile t.            (T8)

The first condition implies V J_V w=w, giving (T7) on both
supplied tapes; the second is just the actual fit. This
procedure does not compute w, does not require either f_s
in im V and has no test of membership of a missing input.
Different sections can matter for price. For instance, if
every tile of every column combination V z has rank <=R0-d,
B=Id works by rank subadditivity with any section. For dense
masks the rank bound on the **projected sum** in (T8) is
the relevant one, not a rank assumption on each mask.

More generally one may first place C0 in the indicated
elimination form even if V has repeated, zero, or dependent
columns. At V=0 the procedure reduces to using pi_E on p;
in particular the fit alone would not meet (T7).
The literal bill is the one in Section 3: one use per mask
after a parity of three scans, one E evaluation of the first
k projected bits, and the same inverse relabeling. Here z^3
is not an extra W^2 bits per output tile. The same choice
of C0 is used for all messages in the group. This supplies
an explicit conditional sampler at the target price given
appropriate address tables, with no low-rank structure
required of the tables themselves.

## 5. A thinning rule for the matching equation

One can discard a prescribed exceptional set of <=M/T addresses
when forming A u=0, provided the same exceptional positions
are handled consistently throughout. For a concrete version
take full blocks of s tiles chosen in setup, with at most M/T
entries in total. Restrict A,E,L,f,B **before projection** to
the remaining blocks, and use (T2)-(T4) there. On the excluded
positions use the actual supplied selected answer by an address
list in fixed order computed from that answer. Its entries
are common on genuine comparisons. This charges poly(n) M/T
global alternatives; the labels and disabled slots count.
The honest overflow test concerns only retained blocks. The
same argument works for an arbitrary common mask of that size
with B identity by zeroing all its excluded rows in A,E,L,f
and factoring the zero-extended (T3). One must account for
rank after zeroing: deleting isolated cells need not preserve
rank. The original common header and reserve restoration of
the graph reduction are unaffected. For Section 4 perform the
same restrictions on E,V before forming C0 or J_V.

**First gap.** (T1) supplies exact comparison at full-table
scale. The shared-header alternative can arrange comparison
alone by taking A=0 (so L=E), or utility alone by taking
A=E and B identity. Neither is the simultaneous construction:
the first still needs a small transformed remainder, and the
second still needs (T2). I do not have a general choice of
the offline controls with both guarantees. The new freedom
is to fit only one aggregate relation under a movable output
basis while charging rank on the *sum* in (T3), allowing
the actual sampled products rather than a universal rank
preserver. In the stronger form (T5)-(T8) even a linear rule
in p is unnecessary. The outstanding step is to generate
the masks using E alone and arrange the two guarantees, not
to test a proposed mask on a pair unavailable to setup.
No conclusion on the full comparison follows yet.
