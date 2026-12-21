# Q160: transfer through the translated cycle and frame

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q160](../fair-tiles.md), [(D1)-(D3)](absorbed-bottom.md),
[Q159](../balanced-quotient.md), [balanced audit](balanced-audit.md),
[bilinear frame](bilinear-bottom.md), [contract](../plan.md).
**Transfer audit: keep.** No blocking problem found for the
last-cycle replacement. This checks the use of Q160's forward
calculation, not an independent audit of the rank convolution.
No new premise. No issuer comparison has been established.

## 1. Which layer changes

Use absorption's second choice: n/4<=h<=n-3, b=ceil(h/2),
I=2^floor(h/2), M=EL=2^(b+o(n)), W=2^floor(b/64),
k_b=2^(2 floor(b/8)), h0=n^2, T=2^floor(b/65536),
r=T^3, g=T^2. Keep the **upper** ordinary dimension
k=2^(2 floor(b/20)) and the frame and upper-edge encodings
there. In particular with t0=ceil(log2(log2(n+4))),
K=2^(2 t0+1)-1 and m0=ceil(log2(12n)), the final cycle
has a fixed inherited dictionary G padded to k_b columns:

    d=E k^2 + (K-1+2(m0-1)) k <=2^(b/5+o(n)) <= k_b,
    R=(14+K-1+2(m0-1)) n.

No change to the frame product expansion is needed. The last
cycle gets G y + F(u,v), F a sum of R products per tile.

Keep the two color constraints (D1), A={0,2,4}, B={1,3,5,6},
and the two private vector shares y_A+y_B=y. On each edge i
and row sample **one** independent tuple of arrays L,c,R' per
tile as in (160.1) and a fresh uniform k_b-bit p_i. Denote the
array of products by B_i. The two port tapes have the same
literal factor tuple and shifted/unshifted columns as in (D2).
The row answer at vertex j is

    F(u_j,v_j) + D_(j-1) p_(j-1) + B_(j-1)
               + D_j (p_j+y_{a(j)}) + B_j.                    (T1)

This is the only use of c at this layer. In particular there
is no interpolation of the cubic expression in its three
factor arrays. The terms B_i cancel identically, every tape,
even with zero gates or dependent rows. The remaining translated
sum is G y_A + G y_B and the punctured 3-cube gives F(u,v).
There is no cap on a Q160 edge.

## 2. Stopping, exposure and the ordinary change

The input batches at two nonneighbors see four distinct
matrices. They meet at most two A edges and at most three B
edges, so they have iid uniform marginals jointly at each fixed
G. Conditional on the y split all four private columns are
independently uniform, and the factor tapes on distinct edges
are independent. Complete a stopped pair as in (D2), attaching
each supplied **input tuple** at its other endpoint without
resampling any of L,c,R'. This is important even when the
test is given all private inputs. The one-point completion
also works. In a completed exposure set only an adjacent pair
can see both ends of an edge. Then just one y color share
occurs in the joint exposure, uniform independently of y.
All the exposed extra factor tapes are parent independent.
This continues to apply to every other row, with the matrices
shared over the enlarged call. Giving only the evaluated B_i
at a stop would not justify completion of the full private
inputs.

For a surviving target tree edge i, both endpoint simulators
use that target only through a table. Write Z_i=D_i p_i+B_i.
They need Z_i and Z_i+D_i y_{a(i)}. Here is the full change
for that edge. Use one ordinary input (D0,w), D0 uniform
M by k_b. Draw the private tile changes of basis of Q160 and
let S denote their block-diagonal action on vectorized tiles,
so S is an invertible linear operation on M-vectors. Let J0
be the independent added matrix array of the forward calculation.
Set

    D_i = S D0,       Z = S w + J0.                           (T2)

Apply S to **each column** of D0, with precisely the same tile
maps as on w. Neither S nor J0 is released. Conditional on all
these maps the resulting D_i is uniform. In particular D_i is
independent of the maps, added array and ordinary private
randomness. In the genuine branch the law of (D_i,Z) is thus
within Q160's forward TV cost of (D_i,D_i p_i+B_i), by linearity
and independence. This is a distribution calculation; (T2)
operates only on the supplied ordinary matrix and response.
On the fair branch Z is exactly uniform independent of D_i,
including when a bounded basis draw uses its identity fallback.

Complete (D1) **after** installing this D_i. At fixed G sample
the other class as usual; in its own class choose all other
matrices except one freely and impose the XOR on the last.
Use one D_i for all I rows. Generate all companion rows with
fresh honest Q160 arrays on that matrix. Do not separately
transform the matrix for each companion, or fix companions
generated on a different matrix. Recompute the dependent outside
fields, including the other endpoint matrices. Generate earlier
uniform tree strings independently if this is a later change.
Generate the y split independently. Use Z at the incoming end
and Z+D_i y_{a(i)} at the outgoing end. No factor tape at the
changed target is needed by either endpoint, even for the Q159
group controls and repairs. In particular no basis transformation
of G or of the inherited dictionary is involved.

If rho is the per-tile forward TV allowance including bounded
draws in Q160 Sections 1-2, a sufficient [-1,1] cost is

    eta_bot = eps_{M,k_b} + 2 (M/W^2) rho,                     (T3)

where eps uses the ordinary nonuniform input at the enlarged
size. Use Q160's nonuniform rounded distributions here; the
resulting rho=2^(-Omega(n^2)) suffices even after polynomial
losses. The advice is size dependent in the proof, not data in
honest generation. One ordinary change is for one **whole**
target edge, not separately per tile. The tree argument now
gives a uniform split at fixed total, unchanged by the
translations except for that total. The dummy shift restores
the same total as in (T1). This proves the required completed
term equality up to (T3).

## 3. Balance and price

In each Q159 list concatenate T independent width-R tile
factor pairs and 2T independent width-h0 triples per tile.
The aggregate table before the linear part is

    sum_{j<=T R} X_j Y_j + sum_{j<=2T h0} L_j c_j R'_j

at the selected tile coordinate (the factors have the row
and column indices of that coordinate). All underlying entries
are independent fair bits. Use all triples, **including inactive
columns**, as the private side information. There are no
conditional error-coin completions or cap charges in the
balanced comparison now. Split the raw arrays at their fixed
boundaries; complete the 2T vector pairs given their supplied
XOR z as in Q159. This regenerates the group and the whole
input side of the test. The public matrix is the concatenation
of the two independent M by k_b marginals. The two-list identity,
restoration from V_i+U0, and the use of A_j for j different
from i are unchanged. The literal comparison must still
include D,U,z and **both** complete factor lists. It is not
a comparison with those lists hidden.

Per actual row the new private factor-bit count is

    2 R M/W + 4 h0 M/W + 2 h0 M/W^2.

Add 2 k_b bits for the linear terms. Direct forward clear
reads use at most poly(n) times this many global alternatives:
scan each vector, select c by tile and take a bounded-arity
product, then parity. Even multiplying by T for a list fits
poly(n) M/T since T^2/W=o(1), T^2 k_b/M=o(1). The ordinary
matrices cost 2 M k_b bits shared over I. The Q159 common
controls cost two per group. No transformation matrices,
convolution weights or ordinary response tapes are in the
printed word. As always any extra programs and public fields
of the missing issuer must fit the actual budgets.

## 4. Frame boundary and verdict

The recurrence uses P=7, C=2^100, eta equal to the maximum
of (T3) and the upper cost eps_{M,k}+2 zeta_M. Above the last
cycle every child estimate is pointwise for the inherited
dictionary and arbitrary coefficients. Thus the dependence on
the actual frame matrix is covered: at an upper ordinary change
generate all descendants on the supplied matrix, including (D1).
The accumulator's fresh port is still an **upper** ordinary
draw, not (160.1). The completed frame term still needs only the
frame table. Replace private frame streams once per distinct
stream at cost eps_{L,k}+2 zeta_L; the independent name coverage,
Gram argument, exact all-state verification and clear fallback
are unchanged. The n-hit caps were retained on these earlier
streams. Replacing frame streams themselves by dense tile
products would require a new account of the cross terms in a
frame multiplication: it is not being done here.

Conditional on an actual positive literal issuer with Q159's
bounds, the normalized base fits b0<=1/(4C). The same
N^(-12) pointwise recursion and N^40 signed list then apply.
The array and outer dependencies and printed-label accounting
are those of bilinear bottom Section 7, with the same conditional
xi=1/(4*65536), eps=xi/[144(8+xi)]. **Unrestricted B is open.**
Q160 is the simpler choice for an all-fair dense input law.
Its forward calculation is used solely to change one unexposed
response at a time; it does not supply the missing comparison
of the complete literal publications.
