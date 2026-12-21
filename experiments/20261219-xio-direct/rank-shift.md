# Q164. One batch change with a small integer product on each tile

21 December 2026 on 146675c with the direct drafts.
[Contract](plan.md), [lists](balanced-quotient.md),
[fair tiles](fair-tiles.md), [polarization](
constructive-resume/polarized-publisher.md),
[ordinary switch](constructive-resume/tracks.md) Sections 1 and 5.
**Positive issuer, exact utility, partial proof only.** This is an
alternative to the vote interface, not a way to invoke it with
shared private coins. The last comparison here is for one change
in a **joint** publication. No assumption on that comparison.

B is for every fixed polynomial source bound on positive NOT,
CNOT and Toffoli words (distinct wires, rightmost gate first),
N=2^n, bounded poly(N) generation, same n wires and exact same
permutation on every tape, fixed length Theta(N^(1-eps)), constant
eps>0. Compare all gates given both equivalent inputs, even of
unequal lengths, at nonuniform poly(N) size and poly(N) fresh
calls with gap negligible in N. Not a comparison of single reads.

## 1. One joint group

Use Q159 Sections 3-4 with the exact fair change in Q160. No
scattering, M1 enlargement, weak vote or moment bound is needed.
Retain h,b,I,J,E,L,M,W,v,T,r=T^3,g=T^2 as in Q159. In particular
M=E L=2^(b+o(n)), W=2^floor(b/64), T=2^floor(b/65536),
I=2^floor(h/2), J=2^b. One group has T actual rows. Write

    k=2^(2 floor(b/25)),       k_b=2^(2 floor(b/12)),
    m=M/W^2,  d=T(R2+2n^2),  H=[D | U].

These are modified dimensions for the second alternative in
[last-cycle absorption](constructive-resume/absorbed-bottom.md)
Section 3. In its notation the incoming dictionary has width
E k^2 + (K-1+2(m0-1)) k <= 2^(4b/25+o(n)) < k_b eventually.
Here R2=(14+K-1+2(m0-1))n from Q159. Both W^2/sqrt(k) and
W^2/sqrt(k_b) decay exponentially since 1/32<1/25<1/12.
The cap bounds in the upper levels and the binomial convolution
in Q160 still apply. The test sizes are still polynomial in the
respective ordinary dimensions. The reason for the change is
the literal cost of a long **integer** sum on D in Section 5.

Use the actual lists of (159.1)-(159.2), with D of size M by
2k_b global and U0,U shared within this group. A list X supplies
W by d and d by W binary factors A,B on each tile, including the
diagonal switches incorporated on the left as in (160.5). Keep
all raw inputs in the comparison. The normalized target is

    Y=P_H(F(X)),    F(X)=AB mod 2,    P_H(w)=w+H c_H(w)

using the fixed first-pivot section of Q159. At the designation
the two lists supply exactly the same Y. Only this equality will
be used in the middle step. At other rows take the ordinary first
list in both publications. These other lists do not require the
designated packet. The group algorithm takes the T available lists
together, **not** both lists for any one row. The outside
restoration still uses H c_H(V(w_i)+U0) and U0, not coefficients
from the chosen list. This works even for a supplied arbitrary
answer in the simulator: (159.2) holds by construction of U1 with
that supplied answer. No extra invocation on a companion is
needed. The grouping is fixed independently of the designation.

## 2. A new modular two-track calculation

Use the single ordinary decision input and Ebox of tracks Section
1 literally. Denote its dimension by d0=n^c, c>=3 fixed, let
l0=2 ceil(n^4/2), Z=2^l0, take ell the largest odd integer at most
floor(l0/6), and put

    q=2^ell,  p=2^((ell-1)/2),  Delta=p^2=q/2,
    S=Z/q,    B0=2^(n^2),       a0=d0 l0.

In particular q^6<=Z<2^12 q^6. Both q and Z divide the original
modulus. Use the same binary-column combinations and fresh boxes
as in (1) of tracks. The old noise translation bound is unchanged.
The honest algorithms use bounded fair bits only.

Choose each row's active position by a private fair bit. Conditional
on this position and supplied lists, generate the two tracks
independently. Each track contains independent uniform
m W d by d0 matrices G,J0 mod q (reshape one column to a full
factor array), and two response arrays P,Q. In the inactive
position both responses are independent uniform residues. In
the active position they are

    P = p A + G s + e,            Q = p B + J0 t + f   mod q,

with independent uniform d0-vectors s,t mod q and independent
centered B0-box integer entries e,f. All track randomness is
fresh, even for overlapping lists. Define privately

    a=P-G s=p A+e,             b'=Q-J0 t=p B+f    mod q.

On each tile concatenate the columns of P and each reshaped G
column in every track of the group to make L0, and likewise
stack the rows of Q and reshaped J0 to make R0. Their common
inner size is j=2 T d (d0+1). The public map Y0 mod q is

    (l,r',c') |-> L0 l + r' R0 + Delta H c'.                  (164.1)

The first two coefficient arrays are separate per tile; H c'
is on the whole group address space. Use standard nonnegative
lifts of all entries of this M by w matrix to the integers,
where w=2m W j+2k_b+1. A row computes a private column h_i of w
residues using only its supplied argument and sampled active tape.
Put pB-b' on the P block of l and -s_j' times it on the successive
G blocks (j' indexes secret components). Put pA on the Q block
of r' and -t_j' times it on the corresponding J0 blocks. Use
zero elsewhere except for c'=c_H(F(X)). Then

    a(pB-b') + pA b' = Delta AB - e f,
    Y0 h_i = Delta Y - e f   mod q.                            (164.2)

These identities are tilewise ring identities, not independence
or average estimates. The second uses that Delta annihilates
all even integers mod q. In particular there is no rounding
of an approximate table before applying c_H. If two honest
tracks for the designated row have been installed and their
supplied lists have equal Y, the integer difference v0=h_1-h_0
satisfies

    Y0 v0 = e_0 f_0 - e_1 f_1    mod q.                        (164.3)

The right side as an **integer** matrix on each tile has rank
at most 2d, with an explicit factorization and entry bound
2d B0^2. The reduction in this step knows both factorizations.
Neither a lifted parity carry nor a true input factor occurs in
them. No statement about the rank of an arbitrarily rounded
ciphertext evaluation would give (164.3).

## 3. Publication and the proved part of the change

Take any M by k0 integer auxiliary map R computed from public
tracks, H and format only, with k0<=poly(N) and row 1-norm
2^o(ell) or less. The compact baseline takes R empty. Let

    A0=[Y0 | R],       w'=w+k0,
    Cplus=[Cker | q Id],      Rhi=A0 Cplus/q,
    Rbar=[R | Rhi].

Here Cker is a w' by w' matrix of integer lifts in [0,q) of
generators of the modular kernel of A0. For completeness, take
an entry with smallest 2-adic valuation, move it to the leading
position, multiply the row by the inverse of its odd factor
and clear the column and row by multiples of the pivot. All
current entries are divisible by that power of two. Iterate on
the remaining block. For diagonal entry 2^a the generator in
the new coordinates is q/2^a, and for a zero or missing pivot
it is 1. Undo the variable change and lift; zero generators
may be retained. Thus Rhi is integral and has row norm at most
q 2^o(ell). If A0 x=0 mod q and ||x||_infty<=2q, take kernel
coefficients in [0,q), followed by the integer correction
(x-Cker b)/q. This gives x=Cplus b' with
||b'||_infty<=w'q+2, without a division by a nonunit.

Use the following independent masks, all private unless named:

* V uniform binary T by a0 (public); P0,Theta independent uniform
  mod Z of shapes a0 by w and a0 by (k0+2w').
* rho independent q^2-box entries in T by w, N0 independent
  q^5-box entries in a0 by M. E2 has T rows with independent
  boxes of width Jl=2^floor(23 ell/4) on the first k0 columns,
  Jh=2^floor(9 ell/2) on the remaining 2w' columns.

With H0 the T rows h_i^tr, publish besides V and all tracks

    L=V P0+S H0+rho,    C=V Theta+E2,
    K0=P0 Y0^tr - Theta Rbar^tr + N0    mod Z.                 (164.4)

All reader constants are deterministic functions of the
publication and the designated external common data. No secret
used to choose the active position is an additional label.
At address m' use the test of circular distance <Z/4 to Z/2 in

    L_i Y0[m',:]^tr - C_i Rbar[m',:]^tr - V_i K0[:,m'].

The signal is Z/2 times Y by (164.2). The absolute error in an
integer lift relative to that signal is bounded by

    S d B0^2 + w q^3 + (Jl + q Jh) 2^o(ell) + a0 q^5 < Z/8

eventually, uniformly over all tapes. Use strict comparisons
and a fixed tie rule. The last row restoration is binary. Thus
there is no statistical utility debt or row-dependent failure
signal. As usual the large-size argument leaves the contract's
finite cases to the common finite fallback.

**What is proved.** In comparing two eligible lists at one
designated row, install the other list on the unused track
there, switch h_i, then erase the first track. The first and
last steps together cost at most 4 Ebox(m W d,B0) on Boolean
tests at enlarged sizes. For each array use the ordinary
response translated by the known pA or pB, with the supplied
matrix. The challenge secret is never used in H0, and all
dependent fields are recomputed. The public precomputation
uses no missing error. The fair choice of position makes
the endpoint after erasure the other honest law. Conditional
on all lists no other slot has to change; the proof can
generate the other tracks using the supplied lists. This
proves an entire-law statement including the common K0, even
with the actual overlapping peer data and all input tapes.

For the middle step put H1=2^(3 n^2). If the reduction can
supply an integer t with ||t||_infty<=H1 and

    R t = e_0 f_0 - e_1 f_1    mod q,                          (164.5)

the change is proved. Indeed take x=(v0,-t) in the kernel
calculation; Y0 v0=Rbar b1 exactly, b1=(t,q b'). In (164.4)
use an ordinary T-sample comparison at Z with box
Bb=2^floor(n^2/2). V is the binary expansion of its uniform
matrix, with gadget G0 so the response y in the ordinary branch
is V G0 s0+e'. For j'=0,1 add to L and C respectively

    (y+j' S unit_i) v0^tr,       (y+j' S unit_i) b1^tr.

In the uniform branch the two laws agree. In the ordinary
branch change variables by shifting P0,Theta by G0 s0 times
the indicated rows. Conditional on the ordinary coins their
independent uniform law is preserved; K0 is **unchanged**
because Y0 v0=Rbar b1. The high S q part vanishes modulo Z.
The small translations in rho and E2 then cost, together
with the ordinary terms, at most

    2 Ebox(T,Bb) + 2 [2 T w Bb q/q^2
      + k0 (T Bb+S) H1/Jl + 2w' T Bb q (w'q+2)/Jh].           (164.6)

The box terms are negligible in N since log2(T w')=O(n),
S<2^12 q^5 and ell=Theta(n^4). The ordinary gap is retained
at the prescribed enlarged sizes. With R empty this still
handles *all* changes with zero residue. For R=Id one can
take (164.3) itself; that version exceeds the price because
it prints an additional T by M field. Neither is a general
compact proof. The public choice of R must be possible in the
inactive changes too. In particular it cannot simply use the
two privately sampled left factors of (164.3).

## 4. A compact class and the quantitative missing step

For a concrete family of R, use at most T^8 columns per tile
of public left vectors of length W and at most T^8 public right
vectors of length W. Give each left vector arbitrary coefficients
across the columns, and each right vector arbitrary coefficients
across the rows, exactly as for (164.1). Bound entries by H1.
This includes the empty map. Each vector must be computed from
the tracks and common data by bounded poly(N) forward work;
the value at a tile and one coordinate can then be preprinted
as row constants. This allows different vectors on every tile.
The resulting k0<=2m W T^8 fits the last section.

In this class one sufficient condition is a decomposition of
(164.3), modulo q, into public left times small private right
plus small private left times public right, in these lists,
all private entries bounded by H1. The proof may compute the
decomposition only at the two-honest-track stage. If it has
a deterministic bounded procedure that succeeds with probability
at least 1-1/(128 C0), C0=2^100, over this entire experiment,
one can pay 1/(128 C0) for exceptions. Decide success from the
lists, tracks and sampled tapes **before** drawing the fresh
ordinary comparison and outer masks. For instance on failure
the two simulations can use a common fixed default in the
middle proof, paying the exception probability for the difference
of the original Boolean expectations there. No conditioning of
an ordinary comparison is necessary. A finite list of such
decompositions can be tried in the proof if all the vectors are
already in R and the total cost is within these bounds.

For a more general solution it is enough to switch directly in
(164.4) under (164.3), or change the publication maintaining
both inactive steps, at this same total error. This is **not**
a requirement to solve for private factors of a public table:
both e,f pairs and both active tapes are available in that step.
What is not provided is a compact public list containing the
necessary directions, or a switch that avoids that requirement.
Rank alone supplies private vectors and does not give (164.5)
for an admissible R.

## 5. Literal prices

Preprocess all high products instead of enumerating entries of
Rhi on an address. For the high part c of a C row, form
Cplus c^tr mod Z q offline. The dot product with A0[m',:] mod
Z q is divisible by q and shifting right ell bits gives the
required high term mod Z. The congruence holds even when the
integer dot product wraps around. It is not permissible to
take residues just mod Z before dividing. Direct Y0 and low
R products need no such shift. All integer widths are poly(n).

For clarity the column indexed by U is handled **separately**
from the D sum, and K0 is also separate from both. The fixed
number of totals, subtractions and comparisons cost poly(n)
copies by logarithmic-depth Boolean arithmetic. For a sum of
l arbitrary nonnegative poly(n)-bit integers use the literal
five-state cost poly(n) (l+1)^(23/5) from [Q163 audit Section
3](discovery-resume/q163-audit.md), including the finish. Take
enough width for the sum, then reduce modulo the indicated
power of two. At each leaf a scalar multiplication costs poly(n)
copies by bit products, parallel triples and final carry. Thus:

* The tile terms have O(j+T^8) summands. For one left term
  read a vector value by (tile,x) and its coefficient by
  (tile,y); interchange these for a right term. This uses
  poly(n) m W fixed global choices with row-specific actions.
  Each such choice may contain the **whole group's** constants
  for that vector position in the sense that the chosen action
  at row i is precomputed for i, not that there is a free
  table lookup. Pay for every different vector by the sum
  multiplier. The total is bounded by
  poly(n) (M/W) T^(184/5) <= poly(n) M/T since W>=T^1024.
* The 2k_b terms on D use global bit controls with precomputed
  row actions. They cost poly(n) k_b^(23/5) <=
  poly(n) 2^(23b/30), also within M/T up to poly(n).
  U and U0 each take poly(n) group control copies. So do
  the a0 length-M rows of K0 with row actions from V. The external
  binary restoration uses the original Q159 parity price.
* All row and track constants, including the high products,
  have total length per reading row at most
  poly(n) ((M/W) T^8 + k_b + 1). The rows of K0 are
  **one bank per T rows**, not per row. The dense Cplus
  matrix is generation-only storage. All generation, including
  its formation and high preprocessing, is bounded poly(N).
  For the comparison one may give the full public fields even
  if the rendered programs omit some of them.

This gives at most poly(n) M/T global options and poly(n) g
subbank options. Hence the conditional scalar total is
2^o(n) [(I+J) M/T + (I/r)(r+J) g] <= 2^(h-v+o(n)).
With a proved compact switch the Q159-Q160 upward proof would
use xi=1/(4*65536), eps=xi/[144(8+xi)], assuming its other
inputs including the array and shuffle estimates. At the
bottom the single group change would cost at most 1/(128 C0)
plus negligible terms, below 1/(16 C0) eventually. The signed
proof above the group, not a naive union of constant gaps over
calls, is needed before telescoping over fresh complete words.
The cited upper transfers are not independently certified here.

**Status.** The modulus lift, exact all-tape reading, inactive
steps, compact prices and conditional small-dictionary change
are the claims here. A compact middle proof under the actual
paired integer products is still missing. No additional
indistinguishability premise is offered.

[Internal review](discovery-resume/q164-audit.md) checks the
new dimensions, order of the forward products, mask translations
and program costs. The [finite check](check_rank_shift.py)
and [counts](rank-shift-results.json) exercise the arithmetic
only. They include a zero column and a nonunit pivot; using Z
instead of Z q in the high product fails on 36,756 of 46,656
examples. This is not a test of any security claim.
