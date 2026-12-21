# Absorb the whole dense dictionary at the last cycle

21 December 2026, Role 2 on 146675c with shared drafts.
[Plan](../plan.md), [bilinear bottom](bilinear-bottom.md) especially
(4a), Sections 4-7. **Preferred new bottom.** Proved change of the
honest law and upward transfer. No issuer comparison assumed or
proved. No inverse operation on responses. Same full B and exclusions.

Instead of a fixed dictionary at the leaf or a second set of large
bilinear terms, put the entire affine contribution into the *outgoing*
bottom port. The two ports at a vertex then have the ordinary law,
with **no inherited parameter**. Across the cycle this needs two
changes together: sharing matrices with specified XORs, and translating
the input on just one end of each directed edge. The latter is done
from the actual sampled private tapes. It is not a transformation
that needs any tape for an ordinary challenge.

## 1. Exact final step

Keep the affine alternative (4a) above the last cycle. Its incoming
value in a row is

    G y + F(u,v),    F(u,v)[t,x,z]=sum_{i=1}^R u[t,x,i] v[t,z,i],

with G a common M by d public matrix, y a private d-bit column,
and R=(14+K-1+2(m0-1))n. Tile side W, M/W^2 tiles. Arbitrary
G is allowed; pad it and y with zeros to dimension k_b>=d.
In the first parameter choice below G is just the block diagonal
dictionary doing the S by R1 contraction separately at each c.
Use exactly the seven vertices of the final cycle. Number them
0,...,6, edge i directed i to i+1 modulo seven. Color the edges

    A={0,2,4}, B={1,3,5,6}.

Sample uniform M by k_b matrices D_i subject to

    XOR_{i in A} D_i = G = XOR_{i in B} D_i.                  (D1)

Independently in each class choose all but the last uniformly and
set the remaining one by XOR. Use these matrices across all I rows.
Independently per row sample y_A uniform k_b bits and y_B=y+y_A.
For edge i of color a(i), sample an independent uniform k_b-bit
p_i and independent length-M rate k_b^(-1/2) error e_i with the
same W by W cap n as in the other note. Give the two ends

    outgoing at i:  p_i + y_{a(i)}, e_i,
    incoming at i+1: p_i,           e_i.                       (D2)

Use the same D_i in both cases. Share u,v as in the 3-cube of
bilinear bottom Section 4 with independent linear coefficients
and those constants, independently of everything just sampled.
Call the evaluations u_j,v_j. A bottom answer at j is now

    F(u_j,v_j) + D_(j-1) p_(j-1) + e_(j-1)
               + D_j (p_j + y_{a(j)}) + e_j.                 (D3)

All edge errors and unshifted terms cancel, including capped
errors. The extra total is G y_A + G y_B = G y by (D1).
The tile part is exact by degree two. Thus the original answer
is recovered on **every** tape. Neither y nor its shares are
inputs to the bottom algorithm: only the indicated port tapes,
matrices and tile factors are. The target simulator is given no
private input of that row at that vertex.

## 2. Why the actual proof still works

**Stopped branches.** Any two nonadjacent vertices see four
distinct edge matrices. In A the edges form a matching, so
these vertices meet at most two of them. In B the only pair
sharing a vertex is 5,6, so the two vertices meet at most three
B edges. Consequently at least one matrix is untouched in
**each** class. Projection of (D1) on the four matrices is
exactly independent uniform, even at fixed G. Conditional
completion draws the other matrices freely except for one per
class set by (D1). This works for a single vertex too.

Each of the four supplied ends belongs to a distinct edge.
Conditional on y_A,y_B, translation of the independent uniform
inputs preserves their full independent law. The capped errors
are independent across those edges. Thus two nonadjacent full
batches, including all matrices, are independent with the stated
marginals. Complete them by choosing the y split with its original
law, copying each **supplied private port tape** to the opposite
end with the prescribed XOR translation and identical error,
and generating unused tapes. This uses the private inputs
included in the stopped product comparison, never a response in
lieu of such an input. Complete the tile sharing as before.
Conditional completion is efficient even at fixed arbitrary y.
The one-vertex completion beside a positive shifted simulator
is the same argument. The two challenges are enlarged over all
I rows, not generated once per small subbank.

**Completed branches.** Expose zero, one or two adjacent vertices.
At a single exposed end the private column is independently
uniform conditional on the y split. At a doubly exposed edge
the joint law uses just its single color share. There can be
at most one such edge. Either color share alone is uniform
independently of y. More explicitly generate the internal pair
from one fresh uniform p, an independent uniform translation
and one common capped error. At the two outside ends use
independent uniform columns and errors. The joint exposure law
is therefore parent independent, including the tile evaluations,
at every fixed G. Independence from y would not follow merely
from the marginal law of one vertex. All companion rows can
be generated independently on (D1).

Delete the exposed vertices and use a spanning tree of the
survivors as before. On a tree edge i the two original *table*
contributions have the form

    Z_i + D_i y_{a(i)},  Z_i,        Z_i=D_i p_i+e_i.

Its target input tape is used nowhere else. Undo just its cap
by coupling. To replace Z_i by uniform, take the ordinary
matrix and response at dimension k_b and M samples. Complete
(D1) conditional on that matrix by the above XOR rule. Generate
the y split, all other matrices and tapes including companions,
and use the given response once at each end with the indicated
known translation. Neither algorithm is given a private target
port there. This comparison is averaged over **its own** matrix
and recomputes all dependent fields. It is valid in a sequence
of changes with earlier uniform strings. Cost per change for
bounded tests at most

    eps_{M,k_b} + 2 (M/W^2)(3 W^2/(sqrt(k_b)(n+1)))^(n+1).

The factor two allows [-1,1] normalization; use the same factor
on the cap terms of the other note wherever needed.

With uniform tree strings, at fixed remaining data the surviving
arguments are uniform subject to one total. Translations in (D2)
change the total exactly by the amount needed in (D3), not its
uniform split. The total is the parent answer XOR the exposed
answers, also on the shifted dummy side. This removes every
remaining use of the target y split. Thus the signed cancellation
and bounds in bilinear bottom Section 5 apply with the same
P=7,C=2^100, m0 and list lengths. At higher steps G may itself
contain ordinary matrices: those changes regenerate the entire
dependent computation on the supplied data. No conditional
ordinary premise for (D1) is used.

## 3. Concrete sizes

All notation not changed here is as in bilinear bottom. Two options:

* Keep that note's long-axis frame and upper edges, k=2^(2 floor(b/20)),
  W=2^floor(b/64), v=floor(b/65536), T=2^v. Then
  d=(M/S)R1(m0-1)<=2^(7b/10+o(n)). Use
  k_b=2^(2 floor(3b/8)). The two matrices at a bottom invocation
  cost 2 M k_b bits and 2 k_b global alternatives, shared across
  all I rows. The larger matrix fits. The nonlinear read uses
  2R M/W factor bits and choices per row, not a rank-k^2 term.
* A smaller bottom dimension suffices. Use **one ordinary length-L
  column per frame stream**, all on the same L by k matrix, and
  one ordinary length-M column per upper edge row, with one
  independent M by k matrix per edge. No long-axis repetition.
  In the frame, for each record use the k^2 columns of pairwise
  products of the L by k matrix on that record alone, zero
  off-record. The k^2 coefficients there are the sum of seed
  pair products as in Section 2 there. This costs E k^2 affine
  coefficients, and at most 14n tile products at any address
  since the records are disjoint. Each upper edge adds k affine
  coefficients and n tile products. These are precisely (4a)
  with a general linear dictionary, for which the interpolation
  and accumulator arguments need only linearity. Thus
  d=E k^2+(K-1+2(m0-1)) k <=2^(b/5+o(n)). Use k_b=2^(2 floor(b/8)). For switches, replace
  (2) there by eps_{F,k}+2 zeta_F for F=L,M respectively.
  The fresh accumulator uses its one upper-edge dictionary and
  a fresh ordinary tape in just that port as before. All
  dictionaries used before the last cycle fit (even dense M d).

In either case k_b>=d eventually, W^2/sqrt(k_b) is exponentially
small and the tile cap cost is negligible. All ordinary inputs
are the same independent binary decision family, now at the
specified dimensions and sample counts. The size of an actual
small-bank experiment is not multiplied into the ordinary gap
by conditioning on (D1). Each small-bank comparison sees just
two iid ordinary matrices. The latter may be concatenated for
algebraic notation, not treated as an ordinary premise with a
changed rate. Under the capped law use the two honest tapes.

The full scalar reader, labels, layout, verification, exact
fallback and conditional outer accounting in bilinear bottom
Section 7 still fit: poly(n) M/T global, poly(n) T^2 subbank
options at r=T^3. An extra factor T on the clear read, e.g.
for sums of T packets, also fits since T^2/W=o(1) and
T^2 k_b/M=o(1). Same xi=1/(4*65536) and conditional
eps=xi/[144(8+xi)]. Shared matrices and all retained fields
are in the complete comparison.

**Result.** The private nonedge law now consists solely of
independent tile factors, R=O(n log^2 n) pairs per tile, all
coordinates independent fair. Independent genuine bottom
pads remain. No low-rank problem involving the long axis and
no pointwise public-dictionary task remains in the leaf.
The actual comparison for publishing this sum, or for its
balanced pair, is open.
