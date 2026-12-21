# Strips with a moving low bank and one binary auxiliary

Role 2 on 146675c with direct drafts. [Checkpoint](unit-bank-checkpoint.md),
[Q224](../strip-interpolation.md), [Q179](../private-spans.md),
[ordinary program](one-axis-program.md), [plan](../plan.md).

**Partial constructive proof.** On the Q224 path one set of
integer plates and a single low bank pay *both* sorts of edits
on the common part of the publication. There is also one binary
field required by the reader. I give two implementations at the
saved price and prove a different part of the path for each,
including that field and the complete read coefficients. I have
not paid for going between the two implementations.

Comparison B still means N=2^n, every fixed polynomial source
bound for positive n-wire NOT/CNOT/Toffoli with distinct wires
and unordered controls, rightmost acts first, bounded poly(N)
generation, same wires and permutation on every tape, one length
Theta(N^(1-eps)), constant eps>0. Include both equivalent
spellings even of unequal lengths, the public data and all words
from poly(N) fresh calls, with negligible-in-N gap at nonuniform
poly(N) size. This uses the spelling-derived packets, not
discovery of a spelling or a representation from the table.

## 1. The witness path and its linear map

I use Q224 Sections 1-3 as stated, writing r for its local strip
width q, G for its array of m local r by r matrices, and
s=m r^2. The R2, T, W, M, k_b, K=2 k_b+1, r=2T(R2+2n^2)+4n^2
parameters are as there in the algebra. Section 6 adjusts W,k_b
and the earlier k to pay for integer arithmetic.

The common matrices are H=[D | U] and P_t,Q_t from (224.1).
With a=(1,c) use the ordered array u_ij=a_i a_j,
0<=i,j<=K, of length f=(K+1)^2. This only duplicates some
coordinates of Q224. Let l_0=P, r_0=Q; l_i,r_i for i>=1
denote the two strips of H[:,i]. For any integer s-column X
reshaped like G define the M by f integer matrix

    F(X)[:,ij] = l_i X r_j,                                (1)

with tile multiplication and concatenation. Let A have D,U
in the columns for u_(0,j), j>0, and zeros elsewhere. Then

    Y = A u + F(G) u    mod 2.                             (2)

The use of unreduced integer products in (1) is intentional.
No claim that these products of strips equal the intended
products over the integers is needed. The map X -> F(X)
is integer linear. In particular every entry of F(X) is
bounded by r^2 ||X||_max.

The Q224 path checks out on the supplied packet tapes. At the
two original witnesses, H c_H(F_s) restores the common Y by
the linear section; (224.3) is used only with the known retained
factors. On the full comparison draw, the concatenated full
column and row conditions in (224.4) give each diagonal identity
and both off-diagonal zeros by block multiplication. The per-tile
conditional failure bound is <=2^(1+2d-r), also when one list
has no active lanes. Here d=T(R2+2n^2). Thus with loss at most
2m 2^(-4n^2) the endpoints admit the three stated edits. There
is no ordinary challenge selected according to this event.
The following calculations hold pointwise on any such path.
An end edit satisfies F(G-G')u=0 **mod two**, and a middle
edit satisfies (A+F(G))(u-u')=0 mod two. These two equalities
are different.

## 2. A single direction for all local entries

Use

    Delta=2^(16 n^2), q=2 Delta, D0=2^(4 n^2), Q=q D0,
    d0=n^c0 for fixed ordinary c0>=3, ell=log2 Q,
    b0=(d0+1)ell, B0=2^(n^2).

All actual draws are independent uniform on the indicated
power-of-two sets unless specified. The public matrix B=[B1,g]
has s rows, d0+1 columns modulo Q. Take private x and y
uniform mod Q, both length d0+1. Issue

    P = [ floor([B x]_Q / D0) + Delta G ]_q,
    R = floor([B y]_(Delta D0)/D0).                         (3)

Here P without a tile subscript is a response, not a strip.
One x serves *all* entries of G, including different tiles.
For proof and generation put

    Z = floor([B y]_Q / (Delta D0))                         (4)

using the full y. Equation (3) only needs y mod Delta D0,
but (4) needs the extra high bit of each coordinate.
Thus Z is a binary s-column and R+Delta Z is the missing
full-precision quotient. Z is not inferred from R.

For j and 0<=k<ell let

    J_jk = floor([2^k B_j]_Q / D0),   z_jk=[2^k B_j]_D0,
    L_jk = (2 z_jk-z_(j,k+1))/D0,    z_(j,ell)=0.

For either full key w put
C(w)=floor(sum z_jk w_jk / D0) using its binary digits.
Thus L consists of bits, each C lies in [0,b0], and

    P-J bits(x) = Delta G + C(x)           mod q,
    R-J bits(y) = C(y) - Delta Z           mod q.
    C = C(x)+C(y).                                           (5)

The low bank has a special role: its carry is used with
coefficient **one**, including for a nonzero product change.
The last term in (5) is accounted for below.

## 3. Actual reading module

An auxiliary integer dictionary Baux of M rows will have a
private forward coefficient d with

    Baux d = F(Z) u   mod 2.                                 (6)

It need only give this parity, not a small integer lift.
Two actual choices are in Section 5. Take the public reading
matrix V with the following columns:

* A and Baux;
* F(X) for every bit plane X of P,R and of each J_jk;
* F(L_jk) for all j,k.

V is the literal integer matrix, not its residue mod q.
All columns have norm <=r^2, taking r>=1. Every item is
available on the public data. A small lift of the desired
signal has a supplied preimage h:

    V h = Delta A u
          + F(P + R - J(bits(x)+bits(y))) u + Delta Baux d
        = Delta Y + F(C) u                   mod q.          (7)

Use the bit weights in the corresponding coefficient blocks;
the sign of the last term cancels (5). For every standard
unit e_i of the **global** record, give the issuer the
private lift

    g_i=2 F(C) e_i.                                          (8)

Indeed twice the middle F term of (7) with e_i in place
of u is a preimage, as 2 Delta=q. It uses no d and does
not require (6) at e_i. There are f such lifts. They are
not printed or supplied to the reader.

Apply [Q179 Sections 1-3](../private-spans.md) to V,h, the
actual lift e=F(C)u and the list (8). Take

    H0=E0=4 f r^2 (b0+1),   X0=2^(8 n^2),   zeta=2^(-n^2).

In particular X0>4 M H0 eventually. The public fields are
all common data, B,P,R, the extra dictionary data and the
Q179 coefficient column, with deterministic copies used for
the program. No key, basis choice for the private span,
opening d or error column is returned. The addressed dot
product mod q is compared with the open interval (q/4,3q/4).
The all-tape absolute deviation about Delta Y has a lift
bounded by

    E0 + 2 M (X0/2 + M H0 + E0) < q/8                       (9)

eventually, by (179.1). Ties and finite-start conventions
are unchanged. Q179 works from explicit preimages and samples
a modular kernel; it does not obtain any private data from
responses.

The useful feature of (8) is the identity of real spaces

    span_R(V, g_i : all i) = span_R(V, F(C)).                 (10)

The factor two is harmless for this equality but indispensable
for a valid preimage on every global coordinate.

## 4. Two changes, with the auxiliary requirement isolated

**Fixed G, global u change.** Keep all coins of (3)-(5).
If the auxiliary data are identical under this coupling and
(6) holds on both sides, the public matrices are identical
and so are the lists (8). The difference of the error lifts is
F(C)(u'-u), in (10). By (179.2)-(179.3) the complete releases
differ by at most

    tau=4 M^2 H0/X0 + 2 zeta.                                (11)

This need not be an even difference of the two integer
records. It is the private *doubled* list and the common
affine lattice of Q179 that permit the odd coefficients.

**Fixed u, local G change.** Set Dg=G-G' as signed integers.
At each endpoint program the one column

    g = B1 t + Delta D0 Dg + eta  mod Q                       (12)

with t uniform mod Q and eta independent centered B0-box
entries. The cost at either side is the ordinary e0(s) of
[one-axis-program Section 3](one-axis-program.md):

    ell0=2 ceil(n^4/2), R0=(d0+1)ell0+4 n^2,
    e0(s)=eta0+s 2^(-2 n^2)+10 R0 exp(-pi n^4/2)
                         +s R0 d0 n^2/B0.

This is the [tracks (1)](tracks.md) input at enlarged sizes:
uniform d0 by R0 matrix mod 2^ell0, independent uniform
secret and independent integer errors of weights
exp(-pi z^2/d0^2), versus uniform responses. Q divides
2^ell0 eventually. The quantitative ordinary gap eta0 must
be negligible in N at these sizes. No joint comparison is
an input. The postprocessor adds the known translation and
samples x,y itself. It forms the actual auxiliary data and
the entire Q179 call without t or eta of the supplied column.

Between these ordinary changes sample the entire program
tape. Put h0=(-t;1) and use

    x'=x+h0,    y'=y-h0   mod Q.                             (13)

The translated pair is independent uniform given the
program coins. For each of x,y, the rounding cell after
accounting for the multiple of D0 stays fixed except with
probability <=2^(-d0)+s B0/D0. To check this, absorb the
last key coordinate times t into the first d0 coordinates.
The result is uniform given t and the last coordinate. If
any entry is odd, each row phase is uniform over B1, also
given eta. The two events need not be independent.

On the joint good tapes P,R are identical, and

    Z'=Z+Dg   mod 2.                                        (14)

Indeed the full y quotient moves by -Delta Dg, including
any wrap at Q. In the integer sum of low remainders for
C(x), the signed digit increments in (13) contribute
-sum z_(B1,jk) t_jk + [g]_D0. For C(y) the contribution
is its negative. Each sum has the extra term -D0 L times
its own outgoing binary carries, including the last digit.
The final fractional residues of the two sums change by
+eta and -eta respectively on the good cells. Hence, with
m0 the sum of those two vectors of outgoing carries,

    C'=C-L m0       over the integers,   ||m0||<=2.           (15)

This is the unit cancellation: no hidden programmed carry
survives in the sum. In particular the list (8) changes too,
but F(C')-F(C) is in the public span column by column,
by (1) and the L blocks. If Baux and its printed data
couple identically, (10) agrees and so do the error cosets.
The cost for the entire local edit is bounded by

    2 e0(s) + 2 [2^(-d0)+s B0/D0] + tau.                     (16)

This charges every one of the m tiles in s but only one
ordinary column per endpoint. There is no need to compare
the two original local assignments one rank-one step at a time.
The binary target of (6) remains identical by (14) and
F(Dg)u=0 mod two. It is not asserted that Z stays fixed.

## 5. What can be issued for the top bit?

Here are two literal printers:

* **Full top.** Give Z, take F(Z) over the integers as
  the f columns of Baux and use d=u. Its entry norm is
  <=r^2. The global change costs (11). The extra field in
  the local proof moves by precisely (14).
* **Projected top.** Give just a deterministic compact
  representation of the one binary column F(Z)u, and use
  d=1. It is the product L_t(c) Z_t R_t(c) on each tile
  over F2. It has width <=r, and (16) compares the whole
  printer. A global change, however, would change this
  column by F(Z)(u'-u), not necessarily zero. In particular
  (2) for the *given* G is not (2) for an unrelated Z.

For the projected version fix an encoding by the first
independent columns of the **new auxiliary product** in
address order and the unique coefficient arrays on those
columns, padding to r. This is just deterministic formatting
of a product formed on our own tape, not a way of obtaining
any factors of a supplied response. Use no other representation
of that product. For an alternative implementation of the same
encoding, use the supplied left and right factors on our own
tape, discard right combinations vanishing under that left
factor by an echelon calculation and apply the first-column
rule in that quotient. Both implementations give the same
encoding, including on zero products. In particular printing
the three separate factors in the second printer would *not*
prove (16).

### A compatible bank (partial coverage)

There is an intermediate choice that need not give all of Z,
the projected column, or any announcement of a basis for a
private strip space. Let Omega be a linear subspace of the
binary s-space, chosen using common data only, and let J0 be
an agreed binary reading dictionary of allowed price. Choose
a fixed linear reduction pi modulo Omega, e.g. retaining the
nonpivot coordinates after eliminating with a public echelon
basis. Give just

    Z0=pi(Z),       Baux=[F(Z0) | J0].                        (17)

As in the first printer take the integer version of F(Z0).
Require on the actual tapes:

1. Each local edit Dg mod two belongs to Omega.
2. The issuer has a forward coefficient t for
   J0 t=F(Z-Z0)u mod two.

These are sufficient conditions for this rule, **not**
independent premises. Use d=(u,t). Indeed (17) is unchanged
in (13)-(14), and is also unchanged at fixed G across u.
This is one and the same algorithm throughout (224.6),
with (6) on each call. There is no requirement that t or
any upper preimage itself stay fixed. Its total cost in
Boolean gap on the path is bounded by

    4 e0(s)+4 [2^(-d0)+s B0/D0]+3 tau+2m 2^(-4n^2).          (18)

Only the rank event is averaged here. If using a restricted
rule, (18) applies where the two conditions hold throughout;
no general bound on their failure is inferred. An actual
procedure can use fixed defaults on unrepresented reads,
subject to the usual real verification and failure charges.
The field Z0 and the actual dictionary, not just projected
address values of those fields, are included.

For example, one can take Omega with a common basis of a
small number of *arbitrary, whole-grid* matrices X_i and
use all F(X_i) as J0. Reduce by pivot operations on Z, whose
coins are known, retaining in generation the coefficients
lambda_i of Z-Z0. Use lambda_i u in the correction blocks.
This works for any common u change, not just a change
annihilated by those extra matrices. No local edit in this
example needs to be orthogonal at the other u.

There is also a rule allowing a large Omega. For each tile
fix public binary matrices S_t (W by j) and T_t (j by W).
Give J0 the left S_t and right T_t with arbitrary opposite
coefficients as in Q164. Suppose Omega is a sum of spaces
with column restrictions and spaces with row restrictions,
such that for each allowed local component X respectively

    L_t(c) X = S_t E_t,       or      X R_t(c) = D_t T_t     (19)

with available forward coefficients at the actual u. The
condition need only hold on the components used for Z-Z0
at that u. The correction uses E_t R_t(c) or L_t(c) D_t,
respectively. This permits r^2 free entries *per tile*
for example when all allowed left products have a supplied
common containing list of j<=T^4 vectors. Add the previous
whole-grid space if desired. The reason for both strips in
(19) is to allow a sum of two different corrections. Neither
of them must be zero. For a small algebraic illustration with
r=2 take Omega spanned by the local matrix units (1,1) and
(2,2), S containing L[:,1] and T containing R[2,:].
The change by their sum is admissible at an input with
L[:,1]=L[:,2] and R[1,:]=R[2,:]. At a second input the
unused second column of L and first row of R can change,
so the same sum need no longer act by zero. The correction
still works. This illustrates the bank identity, not a
claim about how often these strips occur.

**Scope check against Q224.** In (224.4), the zeros are
B_s[:,J] G^* A_(1-s)[I,:]=0. They are *not* identities
for G_s in place of G^*. In particular they do not imply
F(G_0-G^*)u_1=0. Taking Omega to be the local kernel at
the calling u does not give a common projection in (17).
Nor is a basis containing the two actual Dg's available
at either issuer. With Omega the full local space, one
may use (19) with the actual L_t(c) on the calling side,
but those lists would themselves have to compare. The
common thin strips in (224.1) are strips of Y rather
than of the separate F_s. Replacing L_t(c) by P_t in
(19) would omit (H_t c)[:,J]. These qualifications rule
out using (18) on the unrestricted law on the strength
of the interpolation calculation alone.

## 6. Literal arithmetic and price

There is a price issue in using arbitrary Q179 coefficients
with the binary price calculation of Q224. In particular
a 23/5 power of K^2 would give exponent 23b/15 at the
original k_b, and one cannot multiply a strip scan of
length M/W by that cost. I use the second frame of
[absorbed bottom Section 3](absorbed-bottom.md) with

    k=2^(2 floor(b/48)),       k_b=2^(2 floor(b/22)),
    W=2^floor(b/128),          T=2^floor(b/65536),
    b=ceil(h/2), n/4<=h<=n-3, M=2^(b+o(n)), m=M/W^2.

The incoming width E k^2 + poly(n) k <=2^(b/12+o(n))
is below k_b eventually (E is the frame record count).
The two exponents 1/64-1/48 and 1/64-1/22 are negative,
so W^2/sqrt(k) and W^2/sqrt(k_b) still decay exponentially.
Thus the earlier cap charges and Q160 tile rounding and
rank bounds have slack. The dimensions remain fixed powers
of N up to constant factors in the exponents. The check is
for that frame, not the original long-axis frame. The actual
samples/size requirements at these dimensions remain those
of the earlier independent ordinary inputs. Also W>=T^512
and r<=T^2 eventually. M includes the disjoint frame records.

In the two printers of Section 5 or in (17) allow <=T^4
extra whole-grid X_i and j<=T^4 per axis in (19). Their
values must be common compact data, charged here even if
computed from the other common fields. Q179 uses
poly(n)+O(T^4) blocks of f coefficients plus at most
2 m W T^4 individual strip coefficients and the single
projected column if used. All residue widths are poly(n).
B,P,R,J,L and the additional matrices on the local G grid
have in total <=poly(n) m r^2 (1+T^4) entries. Preprocessing
V, its pivot choices and the Q179 integer algorithms use
bounded poly(N) work, never printed as dense auxiliary
matrices. In particular there is no m K^2 field of reader
coefficients.

Here are explicit bounds on the sum scheduling. For each
X and local pair (a,b') take the selected bit X_t[a,b']
times the sum

    sum_(i,j) l_i[t,x,a] r_j[t,b',y] lambda_ij              (20)

where lambda is the actual Q179 block of **global**
coefficients. The strip index 0 and the index of U on
either side are special. With two ordinary indices, use
the K^2 global D-control products with selected coefficients.
With one special index, take that strip bit times an entire
sum over the ordinary index, not a copy of the strip scan
per summand. With two special indices just multiply their
bits and one scalar. Thus (20), including X and width
guards, takes at most

    poly(n) [M/W + K^(46/5)]

global alternatives. This uses the integer sum price of
[Q164 Section 5](../rank-shift.md) with the *total* copy
bound, binary multiplication and truncation modulo q.
The bit for a selected ordinary D strip position is one
global control at each fixed strip index as in Q224.
The special strips and X use respectively m W and m
alternatives, not an M-table of row constants. Sum all
blocks and pairs at a further cost at most poly(n) T^(184/5)
since their count is O((poly(n)+T^4) r^2)<=poly(n) T^8.
The J0 strip blocks and projected binary column use at most
the same bound by separate left/right scans and the compact
factor coding. The direct A term is separate, with one
ordinary K-term sum and one whole U use per group, not
duplicated on the long list. The total global bound is

    poly(n) T^(184/5) [M/W + 2^(46b/55+O(1))]
                         <= poly(n) M/T.

The whole U uses poly(n) g subbank choices at g=T^2;
the other U uses are just thin strips. With I=2^floor(h/2),
Jsize=2^b and Rbank=T^3 the conditional scalar total is

    2^o(n) [(I+Jsize) M/T + (I/Rbank)(Rbank+Jsize) g]
                         <= 2^(h-floor(b/65536)+o(n)).

All statements include the actual program copies and
arbitrary selected coefficients, not merely the length of
a private generator. At the Q159 transfer retain its external
restoration and per-row checks. An individual rank failure
still requires the exact real fallback and corresponding
simulation convention; the joint rank bound in (18) concerns
the comparison path. The earlier conditional parameters
xi=1/(4*65536), eps=xi/[144(8+xi)] and finite conventions
of [product-reservoir Section 6](product-reservoir.md)
are unchanged. This check is not independent certification
of those upper transfers.

## 7. First open operation

For the common low bank (3), the exact binary task is to
supply (6) at the stated price, keeping the auxiliary output
coupled both at Z -> Z+Dg on a local edit and at u -> u'
on a global edit. More generally one could compare the
resulting whole fields without such a coupling. The mask
proof pays the integer part of *both* changes even when
the private spanning lists differ. The projected printer
pays both local edits with all public fields; the full-top
printer pays the middle edit. No estimate comparing those
two printers is implicit. The compatibility calculation
(17)-(19) is not known to cover the actual random pairs.
In particular I have no general bound 1/(512*2^100) on each
complete edit. Even those group bounds would require the
signed and upper transfers before a polynomial fresh-call
telescope. No unrestricted B claim.
