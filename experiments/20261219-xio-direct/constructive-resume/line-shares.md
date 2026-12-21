# Q237 follow-up: three shares and disjoint line reads

Role 2 on 146675c with direct drafts.
[Q237](../one-block-law.md), [Q236 audit](two-linear-laws-audit.md),
[Q234 audit](linear-deletion-audit.md), [Q228](../selector-keys.md),
[Q160](../fair-tiles.md), [contract](../plan.md).
**Positive construction of the joint input law; conditional transfer,
not a deletion proof.** Two laws, one long and three short calls
total, with constant comparison budgets. The short *whole array*
has iid coefficient blocks. Its noise is independent over all y at
each fixed x, and over all x at each fixed y. Even entire columns
are independent across different narrow bands of y. There can be
dependencies on different x and different y in the same band.
This does not turn a single-column comparison into a joint one.

B is still for every fixed polynomial positive source bound,
distinct-wire NOT/CNOT/Toffoli with unordered controls, rightmost
gate first, N=2^n, bounded poly(N) generation, exact same-wire action
on every tape, one length Theta(N^(1-eps)), constant eps>0.
Compare the literal words and public fields given both equivalent
inputs even with unequal lengths, for nonuniform poly(N) tests
and poly(N) fresh calls with negligible gap in N. The constant
charges here belong to the positive base only.

## 1. A fixed binary linear share map

Take the Q237 dimensions
M=m W^2, l=T^2, R=Rbase, k=T^12, p=k+2lR, delta=T^(-6),
K=2 k_b, W>=T^1024. Use eventual powers S dividing W with
log S=Omega(n), for example S=T^64. Split x and y into
consecutive intervals of size S. Inside each S by S square
use a common fixed grid of L points and S^2 subsets Q(x,y).
The grid points are **separate** between squares and tiles.
Use the same notation Q for the M by H binary incidence map,
H=m(W/S)^2 L. We require:

* L<=S^(9/8); each subset has q-1 points for q=poly(n).
* Subsets through a fixed x at different y are disjoint,
  and likewise through a fixed y at different x. Any two
  distinct subsets intersect in at most one point.
* For every tile column a of W bits there is a fixed binary
  linear encoding on the points of that tile whose parity on
  Q(x,y) is a[x], for every y. Denote the map, also applied
  columnwise and to all tiles, by E. Thus Q E(a) repeats a
  along y. There is no decoding or search for a column of
  a supplied answer.

Here is a direct construction. Use a field F of order
q=2^u, u=ceil(64 log2 n), r=ceil((17/16) log2(S)/u).
In F^r take a Cartesian grid of side floor(q/(2r)).
This grid has at least S points eventually: its log size
is at least r(u-log2(4r)), and log2(4r)/u<=1/64+o(1).
Take S distinct points X_x there, and S distinct directions
D_y in F^r. These are local indices within a square.
The point bank is F^* times F^r, and

    Q(x,y) = { (a, X_x+a D_y) : a in F^* }.

Thus L=(q-1)q^r<=S^(17/16) q^2<=S^(9/8) eventually.
The first coordinate forces a common a at an intersection.
Equal x or equal y gives disjointness for different cells;
otherwise two distinct solutions for a would imply equal
directions. These statements also hold for all W rows and
columns with the disjoint banks.

For the specified S bits on the X_x, put zero elsewhere on
the Cartesian grid and interpolate by tensor products of
univariate Lagrange polynomials. The resulting polynomial F0
has total degree <=r(floor(q/(2r))-1)<=q-2. At (a,z) store
the value of F0(z) under a fixed binary linear functional
on F taking 1 to 1. For each y the univariate polynomial
F0(X_x+a D_y) has sum zero over all a in F. Indeed the
constant sums to zero, and for exponent j in [1,q-2] scaling
by a nonzero element whose j-th power is not one fixes the
sum and multiplies it by that power. Such an element exists
by the polynomial root bound. Removing a=0 therefore leaves
the desired bit. Apply this prescription to the x interval
in every y interval. It uses only binary linear operations
on input bits. Field arithmetic and grid choices are
uniformly bounded poly(N); e.g. find a degree-u irreducible
by enumeration and trial division in the binary polynomial
ring, with 2^u polynomial in n. Existence also follows by
factoring X^(2^u)-X: its distinct roots form a field in a
splitting field, and the union of proper subfields has
size at most sum_(i<=u/2) 2^i < 2^u for large u.

## 2. Two input laws

Use C=2^100. As in Q236 use l slots, zero the entire
designated record in Delete, keeping the requested answers,
and compare the full group publication given **all** the
input tapes, true records included. Real has no designation.
Printers get their dictionaries, records as indicated and
answers, not private noise tapes. Require bounded total
behavior on arbitrary answers. In each law a sufficient pair
of targets is Boolean gap <=1/(2048 C) and honest probability
<=1/(2048 C) of more than M/(4T) read errors at the indicated
slot. Use the Q228 price and enlarged polynomial sizes.
These are tasks to construct, not premises about security.

* Long: iid M by K matrix D and independent uniform K-bit
  record c per slot. The answer is D c plus the parity of
  **three** independent full tables of iid rate-delta bits.
* Short: a single call handles **all** m W blocks b=(t,y)
  in the group. Take independent fair matrices G of shape
  M by k, P and P' of shape H by p. Use the addressed matrix

      J_b = [ G_b | (Q P)_b | (Q P')_b ],                      (L1)

  where the subscript restricts to (t,:,y). The dictionaries
  include P,P' themselves. Every slot has iid uniform
  (k+2p)-bit records at all b independent of the dictionaries.
  For each slot take independent fair right columns B_b of
  R bits, set C_b=[B_b;1+B_b], and draw e of shape H by
  2R and f of length M independently iid rate-delta. Use

      Z_b = J_b c_b + (Q e)_b C_b + f_b.                       (L2)

  Keep B,e,f in the test. The uniform records are independent
  of all these tapes. Each slot has fresh tapes.

For each cell (L2) uses exactly 1+(q-1)R independent noise
bits, even conditional on the entire B. For fixed x the
subsets are disjoint over y, so the whole noise row is iid
with this parity law. Similarly at fixed y the W noise
entries are iid. Conditional laws just stated do not depend
on B. The addressed dictionaries have the same two
independence properties for their fair rows. Entire
(t, y interval) arrays are independent across intervals
and tiles: all relevant point banks are disjoint, and the
right choices are fresh, with no shared flag. At fixed B
even the individual S by S squares have independent noise.
Two different cells in one square can share at most R noise
bits and one point row in each of P,P'. In particular there
is no use of joint iid over the entire square. A column has
at most S-1 other columns in its dependence band. This is
a reduction of the joint dependence, not merely a check
of the single-block marginal.

## 3. Generating the four calls from the spelling packets

Start at Q160 before Q234's preprocessing. Absorb the switches
into the **left** factor A and keep raw right factors B, so the
B_b above are actually independent fair. Retain all original
tapes including disabled entries. The original slot answer is
Y=D z+A B, with one uniform z per slot. Write G for the first
k columns of D and I for their embedding. Work over F2.
The three short calls have cyclic indices d=0,1,2.

For each available slot take three H by 2R point shares U_d
whose sum is E([A | 0]). Draw two independently fair and
set the third by XOR. **Any two** are iid fair conditional
on the entire original trial. Hence

    sum_d (Q U_d)_b C_b = A_t B_b.                             (L3)

No U correction is issued. This is why the zero half is
permitted: joint fairness is needed for two shares at a
time, not for the two halves of the unshared original.

For each d draw one fresh H by k fair F_d for the group.
For each available slot j independently draw k by 2R uniform
S_dj and H by 2R iid rate-delta e_dj, and put

    V_dj=U_dj+F_d S_dj+e_dj,     P_d=[F_d | V_d1 | ... | V_dl].
    H_dj=[S_dj ; I_j],            X_db=H_dj C_b,

where I_j inserts the 2R coordinates into their block of 2lR,
and the slot index on X,C is suppressed. Thus
P_d H_dj=U_dj+e_dj on every tape. There is no basis sampler.
The masks S_dj are common over the H rows; each of the 2R
columns uses an independent k-vector.

Independently per slot take three uniform k-vectors s_d,
three iid rate-delta tables f_d, and put L_d=G s_d+f_d.
Per block draw three k-vectors r_db uniformly subject to
sum_d r_db=0, and independent fair p-vectors v_db for each d.
Write Gr_d for the table of G_b r_db and T_d for the table
of (Q P_d)_b v_db. The actual calls are

    Long:   c=z+I sum_d s_d,          Z*=D z+sum_d L_d;
    Short d (panels P_d,P_(d-1)):
            c_db=(s_d+r_db, X_db+v_db, v_(d-1)b),
            Z_db=(Q U_d)_b C_b + (L_d)_b + (Gr_d)_b
                          + (T_d)_b + (T_(d-1))_b.             (L4)

In each short law both panels are iid fair even given B
and all e,S: translate the two independent point shares
at fixed F. X_db is padded by its own v_db, and the
previous v is independent. A single r_db array is iid
uniform over blocks even given s_d. Thus the whole record
array is uniform independent of all the required tapes,
and (L2) holds with e=e_dj and f=f_d. In Long the z pad
gives the claimed law. The records across different calls
are not jointly independent. By (L3) all four answers sum
to Y pointwise: the L terms occur twice, the Gr terms
sum to zero and each T occurs twice.

In actual Delete at i use independent fair fills for all
three V_di, with no point shares or mask coins there. Take
three independent uniform M-bit short answers there, and
Y_i plus their sum for Long. Pass four zero records there
(all blocks in every short call). Use the given Y_i even
if arbitrary. The other slots follow the genuine formulas
with these same panels. This is a bounded simulation on
the required interface.

## 4. Comparison with full context

At first use the genuine formulas on all slots. Change Long,
then short 0,1,2 one at a time to their zeroed inputs. Keep
the requested answers throughout. Use fresh independent
printer coins conditional on their inputs.

* Given the Long comparison tapes, sample all s_d and set
  z=c+I sum_d s_d. Use the three supplied f tapes in their
  actual positions. Draw the rest forward as in Section 3.
* At short d the comparison supplies G,P_d,P_(d-1), B,
  e_d,f_d and all true triples (a_b,b_b,c'_b). Extend G
  to D with independent columns. Generate the original
  full raw left tapes, flags and z independently, using
  the given raw B at all occurrences. Draw S for both
  supplied panels and the other panel's e_(d-1) privately.
  Use the supplied first k columns as the two F matrices.
  On these proof tapes form U_j=V_j+F S_j+e_j for each
  of those two indices. Set the third point share by (L3)'s
  prescribed encoding sum and generate its panel forward.
  This is just the inverse ordering of two *uniform*
  translations on generated full tapes. No ordinary
  response is involved.
* Draw all s freely; set r_db=a_b+s_d, choose one of the
  remaining r per block freely and fill the last by XOR.
  Set v_db=b_b+X_db and v_(d-1)b=c'_b; draw the last v
  independently. Use the supplied f_d and fresh remaining
  f's. These are the exact conditional orders of the
  uniform pads. In particular v_(d-1) is also used in
  the previous call, and X_d must use this very B.
  Run all other calls in their current states.

The postprocessors use one challenged publication, not
coupled private outputs. They generate the entire original
packet context, its full edge aliases and outside groups
on the same D as in Q234. No sampled matrix is fixed in
the comparison. The correlations of the third share with
the two supplied panels remain present in this proof.

Only after all four zero replacements, change the three
target L_d to independent fair tables one at a time. Use
the ordinary k-column binary decision input at M rows,
rate delta, for G and one response. Complete D and generate
every Gr, all panels and other slots on this G. Use the
response at both occurrences of this L_d. Neither s_d nor
f_d at i has another use since all four records are zero
in the printer inputs. No auxiliary openings are given to
the outside test, which still knows the original packet
tapes. Conditional even on the other fresh draws the three
short answers now form independent uniforms, and the long
answer is determined by their sum and Y_i. Use precisely
this split, discarding the other target answer calculations.

Finally change the 6R columns of V_di to fair, one at a
time. For index d use the ordinary H-row matrix as F_d,
and add its response to the corresponding point share U_di,
generated from the full original packet and the two free
shares. Generate the other columns on the same matrix
as prescribed in this hybrid. All uses of P_d, including
the next short call and all other slots, are retained.
The required S or e column is used nowhere else after
the uniform split. At completion no missing share is used
at all. The simulation in Section 3 is therefore literal.
Both kinds of ordinary change use only the independent
binary input of [omission](omission.md) Section 1 at
polynomial sample and test sizes in k.

## 5. Price, losses and first gap

With eta_h the ordinary Boolean charge at h rows, the
pre-correction Boolean bill is at most

    4/(2048 C) + 3 eta_M + 6R eta_H.

The honest overflow charge is at most 4/(2048 C) by the
union bound on four thresholds M/(4T). No constant gap
is multiplied by a number of squares, tiles or columns.
Retain Q228's verification, common correction and clear
real versus dummy designated overflow rule. The combined
cost is below 1/(16 C) eventually at the stipulated ordinary
bounds, and Real is exact on every tape. The bootstrapping
and other prior transfers remain separately conditional.

For a prescribed column of Q P, select a point of P by
a row action and its fixed **global** incidence bit at
the original address, and XOR over all H point indices.
The global incidence predicates are the same in all
groups and slots; they include the tile and square test.
There is one such global option per point up to polynomial
factors, not a scan of all points per physical address.
A G bit is an original global control, and a coefficient
at (t,y) costs M/W. Thus a degree-j addressed tensor for
(L1) with arbitrary coefficients per block has price

    poly(n) (1+k+2p)^j (H+M/W)

using fixed-degree products of parities, including the
point accesses. As H<=M/S^(7/8), S<=W and 1+k+2p<=T^13
eventually, this fits poly(n) M/T at S=T^64 for j<=3
and even at S=T^16 for j=1. At S=W it fits j=64 since
13*64=832<896=1024*7/8. Long uses the Q235 cubic price.
Named full group fields still require grouping before
multiplication; allow only poly(n) T occurrences per group
including all copies. The four outputs, clear branches
and canonical corrections keep poly(n) M/T global and
poly(n) T^2 per subbank, hence the Q228 conditional scalar
bound 2^(h-floor(b/65536)+o(n)). All private grids and
transforms are of bounded polynomial size in N.

**First gap:** construct the Long and whole-array Short
publishers with the stated joint comparison. Even in
Short, different columns inside a band are not being
replaced by independent experiments. Independence in
each coordinate direction is proved for the input law,
not for arbitrary publications or comparison gaps.
The construction is an alternative to Q237's one-block
route, not a relaxation of its per-block theorem by fiat.

## 6. Independent whole columns with segmented coefficients

There is a second option if the block syntax may change. It
gives independent **entire W-cell blocks** in Short after
a fixed permutation. Each such block contains S segments,
each with its own coefficient; it is not the one-vector
iid-row experiment (237.1). Keep two laws and constant
charges, with six Short calls instead of three.

Use e.g. S=T^64, so S^2 divides W. Write the original
indices as

    x=(a,u),    a in [S],     u in [W/S],
    y=(b,v),    b in [W/S],   v in [S].

Use consecutive S-intervals inside u for Section 1. Regroup
the cells by the new column (a,b), with new row (u,v).
A column now contains W/S^2 disjoint S by S squares. The
grouping is fixed before sampling. The same address map
applies to the appropriate rows of G; no physical
permutation of a supplied source is required.

For every available slot and tile split the raw right-hand
matrix into two arrays, one for each side h=0,1. Independently
over a and y take a fresh uniform R-vector B^0_(a,y) and
set B^1_(a,y)=B_y+B^0_(a,y). Thus **each side** is a fresh
product across a and y, even at fixed original B. This is
essential: copying the old B into different a would keep
a joint choice of all the selected point coordinates.

On each side independently generate the three point shares
of the same E([A | 0]) as before. Use the paired selector
[B^h_(a,y);1+B^h_(a,y)] on that side and use **segment**
indices (t,a,b,v) for X,r,vectors v,Gr,T and the short
coefficients of (L4). That is, restrict each segment to
the W/S rows with the same a and original y, and use one
uniform pad vector on that segment. The r sum vanishes
within each side separately. Use the **one** Long call
with the sum over all six s and L terms in (L4), hence
six iid columns of noise. Each Short uses just its own
two adjacent panels within its side. At every cell the
three product contributions on side h add to
A_t[x,:] B^h_(a,y), so the sum over both sides is exactly
the desired product. The other cancellations are unchanged.

The new Short task takes the law (L1)-(L2) with exactly
these segment restrictions and fresh right choices per
segment. All six calls have this one law. In particular
the entire input of a **single** call, including the
point banks of its two panels, e,f, right choices, records,
G and answers, splits into independent identically
distributed blocks indexed by (t,a,b). Every point belongs
to just one block, and all coefficient and right choices
are fresh there. Uniformity of the pads proves this
despite the common s and S in actual generation. Within a
block the segments still have line intersections. The
printer may work jointly on all blocks. No claim concerns
independence between the six calls.

In the Short postprocessor use the supplied right choices
for its side, generate the original raw B and flags
independently and fill the other side by the displayed
XOR. Generate the other side's point shares freshly
conditional on A; complete the two panels and all aliases
on the challenged side as in Section 4. In Long generate
both sides directly. Use one designation, one Long change
and six Short changes. At seven zeros change the six L
masks, sample the six uniform answers and their complement
against Y, and then change the 12R missing masked columns.
In actual Delete no B^h, U, S or e for the designation
is needed. The Boolean price at 1/(2048 C) per comparison
is <=7/(2048 C)+6 eta_M+12R eta_H. With M/(8T) thresholds
and honest overflow <=1/(2048 C) per invocation the overflow
cost is <=7/(2048 C); 7M/(8T)<M/T. Use the same outer
correction convention. All ordinary inputs are unchanged.

The coefficient scan now costs MS/W per named bit. Replace
H+M/W in Section 5 with H+MS/W: at S=T^64, W>=T^1024
and j<=3 this still gives at most poly(n) M/T global.
The point incidence and coefficient segment predicates
are fixed global predicates on the original cells. Read
only the addressed segment, not a sum over all segments
of a tensor with arbitrary cross-segment entries. The
group and subbank bills are unchanged up to constants.
This trades the within-band dependence of Section 2 for
independence of reindexed blocks with a segmented read.
The comparison required is still for one joint Short
publication, not separately for each independent block.
