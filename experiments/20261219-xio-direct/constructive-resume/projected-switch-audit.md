# Q229 independent audit

Role 2 on 146675c with direct drafts. [Q229](../projected-switch.md)
Sections 1-5, [Q228](../selector-keys.md), [its audit](selector-audit.md),
[Q160](../fair-tiles.md), [cycle](bilinear-bottom.md),
[absorption](absorbed-bottom.md), [plan](../plan.md).
**Keep as a conditional transfer.** No blocking defect found.
The setup shared at one vertex is new compared with a literal
per-group reading of Q228; below I check why it works. The
auxiliary complement has a direct scan price, **not** Q228's
example T^4 record width. The [companion note](projected-lanes.md)
gives an alternative ordinary proof requiring less side information
and a fixed-coordinate option. Neither proof supplies the projected
publisher.

Scope: comparison B for every fixed polynomial positive source
bound on n wires, NOT/CNOT/Toffoli on distinct wires with unordered
controls, rightmost gate first. N=2^n, bounded poly(N) generation,
exact original permutation on all tapes on the original wires,
one length Theta(N^(1-eps)), constant eps>0, negligible-in-N gap
for the whole words with all retained fields given both equivalent
spellings even of unequal lengths to nonuniform poly(N) tests with
poly(N) fresh calls. This is a spelling-based signed base transfer,
not a uniform word law or a reconstruction claim.

## 1. Domain, independence and correction

Let b=ceil(h/2) for n/4<=h<=n-3, I=2^floor(h/2), Jsize=2^b,
M=2^(b+o(n)), W=2^floor(b/64), m=M/W^2 on the inherited grid,
v=floor(b/65536), T=2^v. Then W>=T^1024 and r=T^3 divides I
eventually. Each subbank has g=T groups of l=T^2 actual rows.
Each group uses l-1 first extras and one final extra. With
d=l Rbase<=T^3, K=2 k_b, k_b=2^(2 floor(b/8)), put

    a=floor(b/64)-3v-4, k=2^(2 floor(a/2)),
    p=k+2d, w=W-p, delta=1/sqrt(k).

The rounding gives exactly k=W/(16 T^3) or W/(32 T^3).
Thus p=O(W/T^3), 0<p<W/2 eventually, delta is dyadic and
W and N are fixed polynomials in k in the sense of upper
bounds. m w^2 need not divide M; all permutations and scans
below are within the original m tiles. The tolerance M/T is
integral, measured on the **original** grid. The eventual
claims need no k or w convention for a<=0; use Q228's bounded
prefix there.

At one actual bottom vertex, conditional on D, the two ordered
lists are independent. The unmasked original lanes are Q160
Section 4's independent product entries. Each port adds two
independent fair arrays and its independent diagonal; neither
array has been multiplied by a flag at this point. Concatenation
is just a permutation, with no lane repeated among these 2l
positions. Inactive columns are present and independent too.
The full inputs include the seed of each packet, not just an
aggregate linear coefficient. D is independent uniform at
this vertex by (D1); the paired occurrence of a port on a
neighbor is treated at completion, not as another independent
packet here. These are precisely the independence hypotheses
for (229.4)-(229.5). They do not hold for the two *masked*
left matrices or conditional on the resulting U.

For each successful tile let Cg select the p independent rows
of G, and Cj insert at the p selected columns of J. Write
Bg=(Cg G)^(-1) Cg, Bj=Cj (J Cj)^(-1). The systematic choices
give

    I+S L = G Bg,        I+R T0 = Bj J.

For the first identity both sides replace a vector by the
column-span element with the same pivot coordinates; the second
is the row version. Thus the issued coefficients in (229.3)
may be exactly Bg Y and S L Y Bj of sizes p by W and W by p.
The reader adds G(Bg Y)+(S L Y Bj)J, using no section or
basis computation at reading time. These fields are fixed by
Y,G,J, including at a zero product or zero selector.

Here Y=V_i+U0 before the external U0 addition. With a supplied
table V_i at designation, form U from that table, all other
actual answers and both extra pools. The other list plus U
is then Y algebraically, even off the genuine law. Neither
the complementary coefficients nor the setup requires the
designated private packet. Because the same L,R apply to
all data of a tile, projecting each D column and U and the
two factors gives the exact selected pi(Y), with the diagonal
inserted just once. For error E of the smaller reader the
restored result is exactly Y+S E T0; its error weight is
**equal** to wt(E), not just bounded by it. This uses coordinate
injections; the same conclusion need not hold for arbitrary
right inverses. A rank failure may use the clear first or
second list as appropriate, including its selected U bit;
this remains available in Sim and is exact. Fixed placeholders
for unused fields suffice.

## 2. Comparison and full view

Use only the independent binary decision input in
[omission Section 1](omission.md) at the displayed k, W samples,
error rate delta, uniform matrix and secret. Let eta be the
absolute Boolean cost at enlarged nonuniform sizes. In either
direction use 2d columns and 2d rows per tile, 4md comparisons.
In the comparison for one column, draw all raw packets and
use the given uniform matrix for G0. Translate the one response
by the corresponding raw column. All already installed columns
on that base use independent fresh draws, not copies of the
one response. J uses the transpose convention. Every following
step is computable from the resulting panels and sampled inputs,
including all masters, corrections, checks and publications.
This proof does not attach ordinary secrets or errors to a
response. It applies also to the actual honest overflow indicator.

On the completely installed law use the translation bijection
of (229.4) **before** computing U, any outputs or completions.
Conditional on the bases, X,Z,e,f, flags, seeds and unrelated
coins, the map to G1,J1 translates independent fair raw arrays.
Hence (229.5) with fresh X,Z reconstructs exactly the full input
law from the prescribed fresh sparse tapes and panels. The
projection removes the G0,G1 and J0,J1 terms. This is a joint
generation identity, not an independence statement about
the raw arrays given the resulting panels. Discarding e,f
from the test without changing this particular reconstruction
would require another argument; see the companion note.

For fixed full-rank panels, pi is surjective, with section
lift. On one column (229.6) equals lift(Dbar) plus the uniform
image of D0 under I+lift pi, which has image exactly ker pi
(it is the identity there). Use independent D0 draws per
column and tile, but **one resulting D** everywhere within
the invocation. This proves the independent uniform Dbar law
as well as the correct joint lift. The full U and U0 must
then be computed on these same raw tapes, not independently
completed. In particular pi(U)=Ubar. The reduced setup and
encoder may see the panels but not these unprovided lifts.
The common public processing computes the complementary
fields at the same Y on both sides, then any checks and
corrections using the issued reader. It may not read an
unissued private master.

The global panels are sampled **once per enlarged bottom
vertex**, shared over its I rows, not once per group and not
once over several vertices. Given D and these panels all other
groups and subbanks are generable with independent private
setups; Dbar is fixed by them. Nothing requires a comparison
conditional on a particular panel or D. In the challenged group
the l-1 ordered companions already use its one master. They
are retained with all inputs, not resampled with another key.
On the alternative side only the designated encoding uses
the second list. Changes to the common global fields in an
ordinary hybrid require regenerating all dependent groups,
not keeping their earlier encodings. This is why the extra
sharing does not cost a factor g, l or I/r. For an averaged
designation retain the physical position and whole-packet
shift as in the Q228 audit; the global coins do not depend
on the shift.

In the stopped two-vertex use the public panels and setup
coins of the two vertices are fresh independently. The
two disjoint incident sets leave a free matrix in both colors
of (D1), and the original packet tapes permit copying identical
port factors and switches to the mate with the stipulated
seed translation. Thus the preceding local comparison is on
the correct independent enlarged calls. In a completed tree
switch the only missing target data are used as supplied
tables at the two aliases; their private tapes are not used
by companions, projection, complement or clear second-list
read. Regenerate the entire dependent computation including
both projected dictionaries. One must not replace the two
occurrences of a full edge matrix by independent D lifts.
Here (229.6) was a one-vertex comparison step, not the
procedure for this completed branch. The separate Q160
ordinary tree comparisons are unchanged.

Let alpha=2m 2^(p-W). A union bound over nonzero column/row
combinations gives this bound on any panel deficiency. Use
identical default outcomes in the reduced comparison, without
resampling. In the middle full comparison the two sides can
share the failure event and their outputs on it cost at most
its mass **once** for a Boolean test. There is no conditioning
of an ordinary input on success. Thus, C=2^100,

    beta_pre <= 8md eta + alpha + 1/(256 C),
    q_honest <= 4md eta + alpha + 1/(1024 C).

The test for q_honest is the one-way comparison. Both meet
Q228's respective 1/(128 C), 1/(512 C) budgets eventually
under that ordinary input and a successful reduced algorithm.
Charge the actual Real overflow convention only once, by
using the designated dummy on both sides first. Then
beta<=5/(512 C), signed b0<=2 beta and exact Real utility on
every tape. Neither a separate simulated overflow tail nor
a union over companion overflows is needed.

## 3. Price, caveats and verdict

* Project each of K dictionary columns **once**; its padded
  value and the original clear column are global controls.
  Raw dictionary size at most 2 M K bits for these two sets.
  Pad the bars into the retained original coordinates offline.
  Retained-row and retained-column flags are common across
  all rows of the invocation. Gate the entire reduced answer,
  even if constants at zero inputs would produce a one.
* Ubar is a **group** control, not a global one; the same
  applies to U0 and to U if retained. Read the phrase about
  global flags in Q229 Section 5 as applying only to common
  index data. A group-dependent tile record needs its charged
  tile scan or batch control. No dynamic indexing into a
  projected dictionary is included for free.
* Each section of the thin correction costs O(p M/W) global
  alternatives including the panel scans, by using the p
  fixed products of an x-axis and a y-axis bit per summand.
  This is O(M/T^3). Store 2p M/W bits per row of coefficients
  and 2p M/W bits of panels per invocation before copies.
  The extra records may exceed T^4; this price invokes the
  literal option bound and does not squeeze them into Q228's
  sufficient smaller record example. Similarly the clear
  list on rank failure costs O(d M/W+K) up to polynomial
  factors, plus the already counted controls. Multiplexing
  fixed branches and gate copies is covered by the fixed
  product depth parity construction.
* Adding the reduced layout, checks and clears gives at most

      poly(n)[(T^8+p+d) M/W + K^3 + T^8 + M/T]

  global options. Even K^3<=2^(3b/4+3) fits. The batch amount
  is poly(n) g (T+O(1))=poly(n) T^2 per subbank. In particular
  a private setup cannot give each group K new full addressed
  columns. On the old address representatives the total is

      2^o(n)[(I+Jsize) M/T + (I/r)(r+Jsize) T^2]
          <= 2^(h-v+o(n)).

  The original n wires, padding schedule, conditional
  xi=1/(4*65536), eps=xi/[144(8+xi)] and enlarged outer
  requirements are those of Q228. No separate certification
  of the higher transfers is intended.

The sparse estimate d/k<=32 T^5 Rbase/W before projection
is correct by a union bound, including any fixed switches.
No analogous estimate for the actual projected cells follows.
No assumption on projected outputs, FE, pairings, iO or
evasive/decomposed inputs is used here. **First gap:** issue
the reduced selected message with the required honest utility
and full companion comparison. The unconditional identities
and the ordinary transitions alone do not prove this or B.
