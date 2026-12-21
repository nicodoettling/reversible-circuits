# A one-axis rounded program and a paid change by two units

Role 2 on 146675c with direct drafts. [Checkpoint](program-tape-checkpoint.md),
[previous publisher](rounded-checksum.md), [Q216](../carry-slice.md),
[Q165](../one-relation.md), [contract](../plan.md).

**Constructive partial result.** I get a new actual group
publisher and simulation. The simulator generates all its own
rounded panels, with **the same** marked-carry rule as Real,
but with zero messages on the missing slot. I pay for planting
and removing a message-dependent column, then for the response
change on its full proof tape. The remaining shift can be
specified on *one vector* at a time, with no product, message,
slot designation, ordinary comparison secret supplied as
input, or other axis. On one of the axes I give a bank which
pays for any bounded even change of this shift. **The required
change is odd.** I have not proved the two unit changes.

B is still for every fixed polynomial source bound on positive
n-wire NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), N=2^n, bounded poly(N) generation, exactly
correct on every tape on the original wires, a common length
Theta(N^(1-eps)), constant eps>0. Give both equivalent spellings
of possibly different lengths, all public data and all words
from poly(N) fresh calls to nonuniform poly(N) tests, with
negligible-in-N gap required uniformly. This continues the
spelling-based packet construction. It does not reconstruct
from a table, sample a uniform fiber or posit a new premise.

## 1. Sizes, inner panels and carries

Use Sections 1-3 of [rounded-checksum](rounded-checksum.md)
with the following changes. At n/4<=h<=n-3 use b=ceil(h/2),
T=2^floor(b/65536), W=2^floor(b/64), M=2^(b+o(n)),
m=M/W^2, k=2^(2 floor(b/25)), k_b=2^(2 floor(b/12)),
d1=R2+2n^2 as in Q165, n1=m W d1<=2^(3n/5) eventually.
Use the actual supplied packet A,B,z of each slot, giving
Y=A B+D z over F2 (two ports in D, diagonal switches already
in A). All factor products are separate on each W by W tile
with d1 lanes; all panel columns are flattened in that order.
Set

    p=2^(8n),  Delta=p^2,  q=2 Delta, D0=2^(2n^2), Q=q D0,
    d=n^c, c>=3 as before, l=log2 Q, u=(d+1)l, B0=2^(n^2),
    v=2^(4n), K=p v, J=2^(14n), J*=2^(13n).

There are independent left and right panels of these shapes
at each slot. On one axis let V be v on the left and p on
the right, Dv=V D0, a=log2 Dv. The message F on that axis
is A or B respectively. The public matrix Bmat=[G | g] has
**d+1** columns, all uniform mod Q, G having d. Independently
sample x uniform of length d+1 mod Q. Publish

    P = [ floor([Bmat x]_Q/D0) + p F ]_q.                    (1)

Here and below brackets mean nonnegative residues, including
on signed inputs. For k=0,...,l-1 let

    H_jk=floor([2^k Bmat_j]_Q/D0),
    z_jk=[2^k Bmat_j]_Dv,
    L_jk=(2 z_jk-z_(j,k+1))/Dv       (0<=k<a, z_(j,a)=0).

The last columns are bits. These z's are unrelated to the
packet coefficient z. For a supplied private key x write

    S(x)=sum_(j,k<a) z_jk x_jk,   D_V(x)=floor(S(x)/Dv),       (2)
    U=[P]_V - [H]_V bits(x),     C=floor(sum_(j,k<l)
                                     [2^k Bmat_j]_D0 x_jk/D0).

In sums j ranges over all columns of the relevant matrix and
only k is truncated. The keys in (2) are taken mod Dv.
Direct binary expansion as in (2),(13) of the previous note
gives

    P=H bits(x) + p F + C    mod q,    C=U+V D_V(x),           (3)
    0<=C,D_V(x)<=u.

In particular the carry D_V does not include any plaintext.
Write X=D_v(xL), YR=D_p(xR) for the left and right carries.

**Second panel on the left only.** With the same Bmat on
the left, the quantity needed on a new private key y is

    Xaux=D_v([y]_(v D0)).                                     (4)

Use more precision for the public response than the
modulus v D0 in (4). Sample y independently and issue
only Paux from the following draw:

    y uniform modulo p D0,
    Paux=floor([Bmat y]_(p D0)/D0).                           (5)

The matrix for this auxiliary response is still the actual
left matrix. Let Hhi=floor([H]_p/v). Taking the high quotient
in (3) for y gives

    Xaux = floor(Paux/v) - Hhi bits(y)   mod p/v.              (6)

Indeed C_y+[H]_v bits(y) has quotient Xaux on division by v.
The equality is needed only modulo p/v since 2 K (p/v)=q.
No public matrix contains the private y or that witness.
Using just Paux mod v in (6) would lose the quotient.

## 2. Printer, normalization, exact reading

On both axes include the panel and bit directions of the
previous note (P,H and bit planes of their residues mod V)
with arbitrary tilewise opposite-axis coefficients. Include
also the L columns of (2) on each axis, and on the left the
extra directions floor(Paux/v), Hhi of (6). Keep the one
global Delta D. Use R for the bit planes and L columns
of this slot only. Sample rho independently in J-boxes
for these R slots, a J-box being the integer interval
[-J/2,J/2). Give duplicate directions separate slots.
No boxes are needed for the non-bit high directions.

Real produces a private coefficient vector for the image

    b_i = Delta Y_i - K (X+2 Xaux) YR + R rho  mod q.         (7)

To verify the forward witness, use the actual supplied A,B,z
and the private C on each axis, denoted CL,CR. As in (5)
of the previous note,

    (P_L-H_L bits(xL))(-CR) + p A (P_R-H_R bits(xR))
           + Delta D z = Delta Y_i - CL CR mod q.

Add U_L CR + v X U_R by the low bit directions, using
(3). This leaves exactly -K X YR as the error. Add the
auxiliary term by (6) with right coefficients -2K YR
and the corresponding positive multiples by bits(y).
There is no height restriction on these private coefficients
before reduction mod q. Finally add R rho. All operations
use keys generated by Real and the given packet, never a
private quantity inferred from a response.

Print one group control Bsum=sum_i b_i mod q. Append that
column to the full group module and use the fixed Smith
representative of each forward vector padded by a final
zero. This is the canonical *function* of
[product-reservoir Section 3](product-reservoir.md), not a
linear map. It preserves the image, and gives identical
outputs for equal images: in diagonal coordinates with
pivot 2^j keep the least residue modulo q/2^j, zero all
nonpivots, then undo the invertible coordinate change.

At designation i, Sim generates every other slot as usual.
At i generate (1) with zero messages on both axes and
the usual (5). Use the actual carries of those draws in (7)
with the supplied arbitrary Y_i. It is not necessary to
represent this expression in the base module. After appending
the checksum, normalize the signed vector

    (-sum_{j!=i} h_j ; 1),                                    (8)

where h_j are the other raw witnesses. Its image is b_i
exactly. In Real this is an alternative input to the
same representative function for the designated row, with
no change at all to the emitted string. Thus after this
replacement the complete output can be generated with
only the panels and b_i from i. In particular there is
no independent use of its masks in the normalization.
Give the comparison all panels, the common data and all
deterministic program copies.

At each address read membership of the canonical residue
in (q/4,3q/4). Even at an arbitrary supplied answer the
error from the intended bit times Delta has lift bounded by

    3 K d1 u^2 + 2 d1 (1+u)(1+log2 p) J < q/8                (9)

eventually on every tape. The separate large terms inside
the module are not charged as small; (9) is after the exact
cancellations. No other row's errors are charged at i.

## 3. Plant and remove one column per axis

For clarity define the programmed tape at shift F by

    G uniform,   t uniform d-column modulo Q,
    eta independent B0-box array of length n1,
    g_F = [G t + p D0 F + eta]_Q.                            (10)

Use either value of the plaintext in (1) with this **same**
matrix during a change. Programming g on either side costs

    e0=eta0 + n1 2^(-2n^2) + 10 R0 exp(-pi n^4/2)
                         + n1 R0 d n^2 / B0,
    R0=(d+1)l0+4 n^2, l0=2 ceil(n^4/2).

This is exactly [tracks (1)](tracks.md) at the enlarged
nonuniform sizes: ordinary uniform d by R0 matrix mod
2^l0, independent uniform secret and independent integer
errors with weights exp(-pi z^2/d^2) versus uniform responses.
Here Q divides 2^l0 eventually, so the binary combinations,
reduction and box translation there apply. Keep the actual
gap eta0 negligible in N at those sizes as required by the
prior input, not just negligible in d.

The ordinary postprocessor adds the shift p D0 F and
**samples its own x,y** for (1),(5),(7). It recomputes
all L columns, high quotients, masks, the checksum and
all representatives, using (8). It never needs t,eta
of its supplied column. For the zero-message endpoint
F is still known to this proof comparison; a uniform
column translated by p D0 F is uniform. In the simulator
itself neither F nor a programmed column is used.

The following operations happen strictly *between* these
two ordinary comparisons, on a fresh programmed tape
where t,eta were generated. Abbreviate h=(-t;1).
Change the panel message F to zero and x to x+h modulo Q.
The new x is uniform given all programming coins. Modulo Q,
Bmat h=p D0 F+eta. Hence (1) is unchanged unless the shift
by eta crosses a D0 boundary. For a useful joint estimate,
substitute g_F in Bmat x and put r=x_first+t x_last mod Q.
Given t,x_last this r is uniform independent of G and eta.
Except with probability 2^(-d) at least one entry is odd.
Then given r,t,x_last,eta the product in each row is uniform
mod Q over G. A union bound charges

    e_b = 2^(-d)+n1 B0/D0.                                   (11)

The offset p D0 F has already been accounted for, including
a wrap at Q. A preserved D0 cell also preserves the
coarser quotient cell of size Dv for the translation by
eta alone. The auxiliary y in (5) need not move here.

## 4. The carry of the programmed key

In this section write g0=[G t+eta]_Q, including when
using g_F. Define from the programmed proof tape only

    E = (S_G(t) - [g0]_Dv + eta)/Dv,                          (12)

where S_G is (2) on the first d columns. It is integral,
|E|<=u+2, and [g_F]_Dv=[g0]_Dv for either V. Equivalently
it is the nearest integer to (S_G(t)-[g0]_Dv)/Dv since
B0/Dv<1/2. Neither (10) as an ordinary input nor a
simulator receives this extra quantity.

In the first d components subtract the digits of t from
those of x, and in the last add 1. If delta_jk are these
signed digit increments and m_jk the outgoing carries
in {-1,0,1}, the new bits satisfy

    x'_jk=x_jk+delta_jk+m_(j,k-1)-2 m_jk,    m_(j,-1)=0.

This relation holds also for the low a bits when the
whole key is taken mod Q. Doubling of the z columns in
(2) gives the **integer** equality

    S(x') = S(x) - S_G(t) + [g_F]_Dv - Dv sum L_jk m_jk
          = S(x) + eta - Dv (E + sum L_jk m_jk).             (13)

The last outgoing carry is included. On the good tapes
of (11) this proves

    D_V(x') = D_V(x) - E - sum L_jk m_jk.                     (14)

All L columns are unchanged even if g_F is replaced by
g0, since V divides p and only residues modulo V D0 enter L.

For a left switch, (14) changes b_i by +K E YR plus
the analogous term from L m. For a right switch the
change is +K (X+2 Xaux) E plus its L term. These latter
terms are shifts of the respective L coefficients by
at most 3 K u. This proves an entire-law TV charge per
axis of at most

    e_b + w 3 K u / J,         w=2 n1 (1+u)(1+log2 p),         (15)

apart from the displayed E term. Indeed first couple
x to x+h, then charge the bad event and the translations
in the independent boxes of rho, conditional on the
other coins. Neither actual algorithm is allowed an
out-of-box coefficient. The use of (8) ensures the same
estimate with all other rows present.

## 5. One-vector insertion, not a premise

Here are the exact intermediate computations that I have
not fully compared. Use the zero-shift version of (10)
and (12) throughout. Let L r denote the vector sum of
the L columns with **one scalar per column**, not one per
address. Use all u columns, padding nonexistent high
positions with zero. Take r independent J*-boxes of
that length. Form the strings for integer c:

    left:   G,g0,Paux,     [ L r - 2K Xaux + c K E ]_q,
    right:  G,g0,          [ L r            + c K E ]_q.      (16)

The auxiliary on the left uses (5) with [G,g0].
Call the actual absolute Boolean differences for c=0,1
delta_L and delta_R at enlarged sizes. These names measure
unpaid changes, not additional ordinary inputs. One string
in (16) uses a single n1-vector in its last field, not a
tile product. It contains neither of the rounded responses
(1) nor a revealed opposite key. The programmed secret
and the actual eta do not accompany it.

To prove the reduction for the **entire publication**, fix all
external packet data and consider the postprocessor after
(8). For the left case replace g0 in the matrix by g_F
using the known plaintext translation. Paux is still
exactly (5) for that matrix since p D0 divides every
entry of the translation; L is unchanged too. Generate x
privately for (1), with the original message F, and draw
the other side, knowing YR. Reshape the last vector of
(16) into m left arrays and multiply by YR on each tile.
Add this to

    Delta Y_i - K X YR + R rho

before the checksum is formed. This is possible without
the hidden auxiliary y. It gives (7) plus c K E YR and
the extra term (L r) YR. For each k,j and each lane the
latter is exactly a shift of the associated left L
coefficients by r_jk times the right lane on that tile.
The same scalar may be reused at many places: condition
on it and charge all affected coefficients. The cost on
either side is at most w 3 u J*/J.

For the right switch form g_F in the same way, make the
full left side including (5) independently, and multiply
the last vector in (16) **on the left** by X+2 Xaux.
Here add this to the entire (7). The sign is positive
for c=1, and the same coefficient cost holds. This
procedure also works when the first axis already has
zero message. No comparison receives a product of an
ordinary response error with a private opposite factor.
The use of the last vectors of (16) is only a way to
bound the still unpaid steps, not an invocation of an
ordinary assumption on those vectors.

Combining installation, translation and erasure for each
axis gives the whole-group estimate

    beta <= 4 e0 + 2 e_b + 2 w 3 K u/J + 4 w 3 u J*/J
                        + delta_L + delta_R.                 (17)

For example w J*/J<=poly(n) 2^(-2n/5) eventually.
There is no loss m or d1 multiplying either unpaid change.
One may use the other orientation of the printer, not
erase the second axis from a proof for the first.
Neither (15) nor (17) divides a group error budget among
the T rows. For the affected group the peers are still the
supplied ones on a stopped branch and have their actual
tapes on completion. The designated packet need then
supply only its answer. Other groups, the two ports and
their shared edge aliases are not rerandomized by this
construction.

## 6. A payment with its parity specified

For the **left** release in (16), the comparison between
c and c+2j costs at most

    2^(-d) + n1 |j| B0/D0 + 2 u K (|j|+1)/J*                 (18)

for any integer j of polynomial size in n in absolute value.
In particular no ordinary term is used in this change.
Condition on the fresh (10) tape at F=0. Translate y in
(5) by j h modulo p D0. Since Bmat h=eta mod Q, the
change of Paux is zero unless j eta crosses a D0 boundary.
Averaging over the generated coins costs at most the first
two terms of (18) by the argument for (11), now using
y_first+t y_last modulo p D0. In particular the conditioning
here is for translation invariance of a uniform variable;
the small boundary estimate is **not** claimed conditional
on a fixed G.

Apply (13) with j times the signed increments, taking
binary outgoing carries m_jk of magnitude <=|j|+1.
Indeed at one digit the new carry is the floor of
(old bit + increment + previous carry)/2, giving the
bound inductively even for negative increments. Then

    Xaux' = Xaux - j E - L m.

Thus at the translated y and the **same** c the final
field is that for c+2j on the original coins, plus
2 K L m. Translate r by -2 K m to remove this term.
The cost on the u boxes gives the last term of (18).
This proof keeps the auxiliary response and g0 themselves.

There is a specific reason not to divide (18) by two.
The preimage in (6) is valid modulo p/v, so multiplying
by K rather than 2K leaves an unknown multiple of Delta.
Printing the next bit of the auxiliary response instead
would allow the smaller factor, but then translating g0
to g_F in the insertion of Section 5 need not preserve
Paux: p D0 F y_last can be nonzero mod 2p D0. Neither
the real tape nor a proof computation is permitted to
ignore such a public bit. For y_last odd and F=1 the
new bit toggles. When j=0 the identity change is of
course free. The argument is for the left release;
it does not assert (18) on the unaugmented right.

**Paired correction.** The next note
[arc panels](arc-panels.md) uses a *joint* high-precision
auxiliary response when two plaintext increments cancel
modulo two. There the unit changes really are paid. It
does not suppose that the two independent axes here obey
such a relation.

## 7. Physical price and verdict

Each axis has O(d l) original or bit directions per lane,
plus O(d l) doubling directions and on the left O(d l)
auxiliary directions. There is one extra n1-entry panel
per packet, but no second M-entry group checksum. The
raw public fields and all preprocessing use polynomial
time in N with polynomial-bit arithmetic. The matrix of
the representative function is generation-only; all
printed vectors have at most 2 m W T^8+2 k_b+1 residues
since the number of tile vectors per axis in the group
is O(T d1 u (1+log2 p))<=T^8 eventually. Include all
fields even if some are not separately needed in the
literal program. The left and right terms use respectively
(tile,x),(tile,y) and the reverse, with row-dependent
constants, global D a separate parity sum, and the one
Bsum handled by itself. With the earlier Q164 Section 5
sum cost the global choices are bounded by

    poly(n) ((M/W) T^(184/5)+k_b^(23/5)) <= poly(n) M/T,

using W>=T^1024 and k_b^(23/5)<=2^(23b/30). The subbank
cost is poly(n) T^2 at r=T^3. Thus for I=2^floor(h/2),
Jsize=2^b the unchanged total is

    2^o(n) [(I+Jsize) M/T + (I/r)(r+Jsize) T^2]
        <= 2^(h-floor(b/65536)+o(n)).

The single-axis fields in (16) are not used in the
printer, and in particular there is no separate n1-vector
lookup or fresh comparison per opposite column.

**First remaining step.** For this construction I have
not paid delta_L or delta_R in (17). For example bounds
<=1/(512 C0) each, C0=2^100, would fit the group target
1/(128 C0) eventually with the stipulated negligible
ordinary terms. No such estimate is an input. Nor have
I bounded the full joint gap directly. The signed
amplification, last-cycle, array, routing and shuffle
dependencies of Q164 remain separate; this note does not
recertify them. Their conditional xi=1/(4*65536),
eps=xi/[144(8+xi)] and the padding and small-n conventions
of product-reservoir Section 6 are unchanged. Only a
negligible whole-word bound would permit the final
polynomial fresh-call telescope. Unrestricted B is open.
