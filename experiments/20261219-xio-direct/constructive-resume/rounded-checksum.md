# A rounded one-checksum issuer and its high carry change

Role 2, 146675c with direct drafts. [Q216 audit](carry-checkpoint.md),
[plan](../plan.md), [Q164](../rank-shift.md), [Q165](../one-relation.md),
[normalization](product-reservoir.md) Sections 3 and 7.

**Partial constructive proof, not B.** This is an actual group
printer on unrestricted packet inputs. It uses no outer selector
or auxiliary ciphertexts of the inner errors. The inner genuine
response is obtained by rounding a noiseless product at generation.
I get a comparison through the ordinary changes with a common
dither on the checksum. The preferred simulator in Section 4
uses an independent carry product on the same matrices. The
outstanding term is one change of coupling on zero-message
rounded panels. It is confined to the high
4n+1 bits of a residue, and its multipliers are polynomially
bounded carries of secret digits on the *sampled* tapes. I do
not prove a small gap for this translation.

The full target is every fixed polynomial source bound, N=2^n,
positive n-wire NOT/CNOT/Toffoli with distinct wires and unordered
controls, rightmost gate first, same wires and same permutation
on every tape, bounded poly(N) generation, one public length
Theta(N^(1-eps)), constant eps>0. Compare all printed data and
whole words given both equivalent spellings including unequal
lengths at nonuniform poly(N) size for poly(N) fresh calls with
negligible-in-N gap. The constant group budget is not that gap.
The construction continues the spelling-based last-cycle route;
it does not take arbitrary tables for all the slots.

## 1. A panel with no box error in the actual algorithm

Keep Q164's revised k,k_b and Q165's d1. Explicitly, at
n/4<=h<=n-3 set b=ceil(h/2), M=2^(b+o(n)) as there,
W=2^floor(b/64), m=M/W^2, T=2^floor(b/65536),
k=2^(2 floor(b/25)), k_b=2^(2 floor(b/12)),
d1=(14+K0-1+2(m0-1)) n + 2 n^2 with K0,m0 as in Q159,
and n1=m W d1. In particular n1<=N eventually. Each of T
real packets supplies A,B,z with binary answer on the M addresses

    Y=A B+D z   over F2.

The products are W by d1 times d1 by W separately on each
tile. D has 2 k_b global columns; the switches are already
in A. The simulation on one designation takes its answer
instead of that packet. Use **no** extra packet 0.

Change the **inner** arithmetic schedule to

    p=2^(8n),   Delta=p^2,   q=2 Delta,
    D0=2^(2n^2),    Q=q D0,    l=log2 Q,
    d=n^c (the prior fixed c>=3),    u=d l.

Here D0 is the rounding divisor, not D and not a divisor of
p. No use is made of D0|p. Take n sufficiently large that Q
divides Z=2^l0, l0=2 ceil(n^4/2). All brackets below are
nonnegative residues. In one panel sample uniform G of size
n1 by d modulo Q and an independent uniform s modulo Q of
length d. For a binary factor A flattened in the given order
publish G and

    P = [ floor([G s]_Q / D0) + p A ]_q.                     (1)

Define the public u columns with entries

    H_jk=floor([2^k G_j]_Q / D0),    X_jk=[2^k G_j]_(D0)
              (1<=j<=d, 0<=k<l),

and let sigma be the binary digits of the sampled s. Then

    C=floor(X sigma / D0),     P=H sigma+C+p A   mod q,     (2)
    0<=C<=u.

Indeed sum the decompositions D0 H_jk+X_jk with weights
sigma_jk. Reducing the sum mod Q before division changes
the quotient by a multiple of q. This is a forward identity
using the actual private tape. The entire carry is independent
of A. For the right factor use independent G',s' with Qr,
H',X',sigma',F in place of P,H,X,sigma,C. Thus Qr denotes
a response, not the modulus Q.

**Ordinary cost without a carry attachment.** For one panel
the change of P to independent uniform residues given G costs

    e_round = Ebox(n1,2^(n^2)) + n1 2^(-n^2) + 2^(-d).        (3)

Here the sole ordinary term is [tracks Section 1](tracks.md),
with R0=(d+1)l0+4 n^2,

    Ebox(n1,B0) = eta0 + n1 2^(-2 n^2)
        + 10 R0 exp(-pi n^4/2) + n1 R0 d n^2/B0.

This is the decision comparison for the uniform d by R0
matrix mod Z, independent uniform secret and independent
integer errors with weights exp(-pi x^2/d^2), versus
independent uniform responses, at the enlarged nonuniform
sizes. Its proof by reduction mod Q, binary combinations
and independent fresh boxes uses only Q|Z, Q<=Z. Keep the
actual ordinary gap eta0 negligible in N at those sizes;
polynomial security in d alone is not being invoked.

Apply the same public rounding and plaintext addition to
the supplied response. The uniform branch stays uniform
since every fiber of the rounding map has D0 elements.
In the genuine box branch compare to (1) on its own draws.
Unless all secret coordinates are even (probability 2^(-d)),
each raw product row is uniform mod Q conditional on s:
condition on all entries except one at an odd coordinate.
An independent shift e of absolute value <=2^(n^2) crosses
a rounding boundary on at most |e|/D0 of those residues,
including the wrap at Q. A union bound proves (3). No
conditioning is imposed on the ordinary input. The public
procedure for that input uses only the supplied data; it
does not have the tape to append C. This qualification is
essential below.

## 2. Smaller high part by asymmetric low directions

Let P0,Q0 denote the zero-message versions of the two
responses on the same tapes. Use

    r0=2^(4n),     pR=p/r0,     K=p pR=2^(12n),     J=2^(14n).

On each tile take all bit columns of P mod p and H mod p
in left shape and all bit rows of Qr mod pR and H' mod pR
in right shape. Give every left column one coefficient per
tile column and every right row one per tile row, as in Q216.
Denote this public map by R. Its number of columns is

    wR=m W d1 (1+u)(log2 p+log2 pR).

It is literally the same for P0,Q0 as for P,Qr since both
divisors divide p. This uses the high quotients of (1),
not the unreleased low residues of G s. Uniformly generated
inactive panels have exactly the same public construction.

On the honest tape define over the integers

    U=[P]_p - [H]_p sigma,       V=[Qr]_(pR)-[H']_(pR) sigma',
    cL=(C-U)/p,                 cR=(F-V)/pR.

These are integral by (2), and |cL|,|cR|<=u+2 eventually.
In particular they depend on **neither** plaintext factor.
One can also write cL=floor(([H]_p sigma+C)/p) and likewise
on the right. All claims hold with zero secret or zero
factors. On every tile,

    C F = U F + p cL V + K cL cR = R t + K cL cR.             (4)

For the left block use 2^a F and -2^a sigma_jk F for bit a;
on the right use p 2^a cL and -p 2^a cL sigma'_jk.
Consequently

    ||t||_max <= (u+2) K,     ||cL cR||_max <= d1 (u+2)^2.

The numeral K rather than p^2 in the first estimate matters.
Using p on both axes with these scales would not justify
the box translation below. Here the ratio K/J=2^(-2n)
beats the **whole coefficient count**, while J/q is small
enough for a deterministic read.

## 3. Whole printer

Give each packet its own two panels, independent across
packets given their inputs. Use independent private J-box
coefficients rho_j for each R_j, with entries uniform integers
in [-J/2,J/2). Form one common public module Ybase modulo q:

* each P,H column in left shape, Qr,H' row in right shape,
  with arbitrary opposite-axis coefficients on that tile;
* all the R_j with separate coefficient slots;
* the single global Delta D.

Take the true private coefficients h_j for the following image:

    b_j = (P-H sigma)(-F) + p A (Qr-H' sigma')
                  + Delta D z + R_j rho_j
        = Delta Y_j - C F + R_j rho_j    mod q.               (5)

The first line specifies the coefficients by distribution,
using only slot j apart from D. The two mixed p A F terms
cancel. For example even if the answer bit is zero, one
may not omit the minus sign on C F. Multiplication by Delta
implements bit parity, not an integer identity for the bits.

Real issues the panels and one control Bsum=sum_j b_j.
Append Bsum as one more column to Ybase to get Yplus.
For each requesting row issue the canonical representative
of (h_j;0) under Yplus, not that raw column. Use the fixed
Smith section in [product-reservoir Section 3](product-reservoir.md):
in diagonal coordinates reduce each pivot coordinate modulo
q/2^a at a pivot 2^a, zero all others and undo the variable
change. This is a **function**, not an additive operation.
Equal images give identical representatives and each image
is preserved. The preprocessing is on the public module;
apply it only to supplied forward coefficient vectors.

At designation i, Sim generates the other panels and images
normally. Use independent uniform matrices and uniform
responses for i, assemble its R_i in the same way, and use

    b_i = Delta Y_i + R_i rho_i,                              (6)

with the supplied arbitrary Y_i. Append the resulting sum
as in Real. At i use the canonical representative of

    (-sum_{j!=i} h_j ; 1),                                    (7)

and at peers use their usual representatives. No separate
b_j or rho_j, private factors or canonicalization data are
printed. This is a single group change, not a simulator
with many missing rows.

Each row reads its addressed image mod q with the strict
open interval (q/4,3q/4) on canonical residues. In (5)-(6)
the absolute deviation from the intended bit times Delta
has a lift bounded by

    d1 u^2 + d1 (1+u)(log2 p+log2 pR) J < q/8

eventually, on every tape. The bit columns have absolute
value at most one. Even the intermediate -K cL cR replacing
-C F fits by (4). In (7) the other images cancel **exactly**,
so there is no multiply-by-T charge for that read. Every
statement includes supplied answers off the genuine law.

## 4. What the whole-law proof pays

Start in Real and designate i. Replace only the *input* to
the representative function at i by (7). Its image is already
b_i, so the complete strings are identical. From here on one
postprocessor needs from i just the panels and b_i. In
particular, its construction of (7) uses the **other** real
packets. No use is made of additivity of a representative
function.

In (5) at i, use (4) and replace rho_i-t by a fresh rho_i.
Conditional on the actual panel and secret draws, this costs
at most

    tau = wR (u+2) K / J <= poly(n) 2^(-n)                     (8)

in TV by interval overlap and a union bound. There are wR
coordinates, not one translation per matrix entry and not
T copies of the charge. The hybrid now uses

    b_i = Delta Y_i + R_i rho_i - K cL cR.                    (9)

No other field has a separate use of rho_i. This is precisely
where normalizing **after** taking the signed sum helps.

For clarity fix the following two explicitly generated
intermediate strings of the proof. Draw just the independent
zero-message panels and rho of one record as in Sections 1-2.
With zeta=1 or 0 the strings are

    G, G', P0, Q0,    [ R rho - zeta K cL cR ]_q.             (10)

Concatenate all tiles in the last field. Write delta for
the actual absolute difference of Boolean expectations on
these strings, maximized at the enlarged sizes. This notation
records a debt, **not an input to a security proof**. In
particular, (3) does not say delta is small.

For the comparison between (9) and the law dropping its last
term, add p A,p B to the two zero-message responses of (10)
mod q. Use the actual external A,B, available for this proof
comparison at a genuine designation. Add Delta times the
actual answer to the last field. By divisibility the R's
are unchanged and by (2),(4) the two private multipliers
in (10) would be the same on the translated honest tapes.
No such multipliers are needed by the postprocessor.
Generate all peers, assemble Bsum, normalize (7) and the
peer coefficients under the new Yplus, and render all the
fields. This bounds the difference by delta, with the
entire external context present. It would be incorrect to
suppress the last field in (10) on the grounds it does not
contain a plaintext.

Once the last term of (9) is gone, use (3) for the left
then right panel. Draw rho independently and form R from
the supplied matrices and responses. No secret digit,
fractional remainder or carry of the supplied panel is
needed. The result is literally (6), including the peer
representatives and the actual checksum. Thus for the
group printer the Boolean bound is

    beta <= tau + delta + 2 e_round.                          (11)

The comparison can be conditioned on the true supplied
input packets before drawing any of the new coins. For
other groups use their actual independent coins. On a
stopped branch the given peers suffice; on a completed
branch only the supplied answer replaces the missing
packet. The aliases and external D in Q160 do not change.
The proof that translates P0,Q0 is not a request for the
missing factors in the simulator.

### Which carries are left?

There is an exact simplification of (10). Take L the
least power of two >=16(u+1). For a nonnegative residue
w mod v put h_v(w)=floor(L w/v). Then

    cL=floor( h_p([H]_p) sigma / L
              + (1-2 [[P0]_p >= p/2])/4 ),
    cR=floor( h_pR([H']_(pR)) sigma' / L
              + (1-2 [[Q0]_(pR) >= pR/2])/4 ).               (12)

The double brackets here indicate a bit test, not a second
residue. Indeed [H]_p sigma/p equals cL+[P0]_p/p-C/p.
The error from truncating the summands and omitting C/p
has magnitude <=u/L+u/p <1/8 eventually. Q216's two
signed quarter intervals give (12); use u/pR on the
other axis. Thus even the generation of the *unpaid*
term does not use a Gaussian or box error, a full
unrounded phase, a source bit or a port value. The
rest of (10) still includes all entries, not only
the short coefficients of (12).

Coupling the two strings on the same tapes gives the same
residues modulo K in the last field at every address.
For example (11) **without delta** is proved for the
intermediate panel and low-checksum data when that field
is taken mod K throughout. This observation does not
apply to the full printer, which needs the upper bits in
both reading and normalization. In exact arithmetic the
outstanding change to floor([R rho]_q/K) is the subtraction
of cL cR modulo 2 r0, keeping [R rho]_K and both panels.
No independence between the low and high pieces of R rho
has been proved or used.

A forward attempt to cancel the high change is to continue
the bit expansion on **both** axes to p. This would give
the same proof of (4) but the multiplier of the product
would be Delta, still nonzero mod q. In addition the
coefficient bound in (8) would use Delta/J=2^(2n)
instead of 2^(-2n). Extending a panel past p would also
lose the equality of the low lists before and after the
plaintext addition. These calculations are limitations of
that attempted proof, not claims about the possible joint
comparisons.

### Preferred version: refresh, do not delete, the high product

Keep Real exactly as printed. Change Sim only at (6). Draw two
independent fresh private vectors of residues, sL* mod p D0
and sR* mod pR D0, each of length d. Use the actual matrices
G,G' of the inactive slot. For a side with modulus v=p or
pR, put a_v=log2(v D0) and calculate the following function
of a supplied **private draw** x and that side's matrix G:

    D_v(G,x) =
        floor( sum_{1<=j<=d, 0<=k<a_v} [2^k G_j]_(v D0) x_jk / (v D0) ).
                                                                  (13)

Here j ranges over 1,...,d, k over 0,...,a_v-1, and x_jk
are the bits of x. Use the same shapes as for C,F. Set

    cL*=D_p(G,sL*),     cR*=D_pR(G',sR*),
    b_i = Delta Y_i + R_i rho_i - K cL* cR*   mod q.            (14)

No P,Qr entries, true secrets, real factors or errors enter
(13). These auxiliary draws are neither published nor used
in the other rows. Equation (7) and the all-tape bound hold
unchanged. This still takes one checksum, not a second
per-address control or a second published panel.

To see why (13) is the relevant law, write the integer identity

    [2^k G_j]_(v D0) = D0 [H_jk]_v + X_jk.

Both terms vanish for k>=a_v. The integer part of the sum
of the X terms divided by D0 is precisely C on the left,
or F on the right, with fractional part in [0,1).
Taking floor after adding the integral H contribution and
dividing by v is unaffected by dropping that fractional
part. Thus on the full proof tapes

    cL=D_p(G,[s]_(p D0)),    cR=D_pR(G',[s']_(pR D0)).

In particular, conditional on **both matrices**, the two
whole products cL cR and cL* cR* are identically distributed,
including dependence across all tiles, and independent of
one another when using fresh draws for the starred pair.
Using fresh digits independently at each tile would not
give this conclusion. Nor is the equality asserted after
conditioning on the two responses.

For comparison use the two distributions

    G,G',P0,Q0,     [R rho - K B]_q,
    B = cL cR   or   cL* cR*.                                   (15)

Let delta_refresh denote the outstanding absolute Boolean
gap at the enlarged sizes. The first is (9) after the
plaintext adjustments already proved. The second permits
both ordinary changes (3): compute (13) on the *supplied
matrix* with one's own fresh digits in the postprocessor,
including when the response is replaced by uniform. This
gives the actual (14), at total group cost at most

    tau + delta_refresh + 2 e_round.                            (16)

In contrast to (10) this asks for no deletion of a high
term. It is a different simulator, not an asserted bound
on delta by delta_refresh. The equality of the product
marginals is an exact forward coupling fact; (15) includes
the responses as well as the entire masked table. For
example swapping the two low secret draws in generation
interchanges the products but changes the corresponding
rounded response, and the same R rho cannot simply be
held fixed after that swap. The ordinary marginal changes
above do not justify that swap. This is the first unpaid
operation for my preferred printer. The following modification
pays for a nontrivial part of this refresh.

### Public wrap columns and a paid private refresh

This version changes the public directions R in the *actual*
printer, including in (5), (14), all normalization and both
ordinary changes. Keep the two axes independent. Work on
one of them with v as in (13), Dv=v D0, x=[s]_Dv, P the
corresponding public response, and

    z_jk=[2^k G_j]_Dv,     Z(x)=sum_{j,k} z_jk x_jk,
    phi(x)=[Z(x)]_Dv.

Use the indices of (13). On a genuine draw

    D_v(G,x)=floor(Z(x)/Dv),    phi(x)=D0 [P]_v + e_low,
                                 0<=e_low<D0.                  (17)

The second equality follows from v|p and Dv|Q. It does
not require e_low to be available from P.

**Resampling a block.** Fix any block of t=floor(log2 T)
digit positions out of the d a_v. Include all the public
directions

    U_lambda=floor((D0 [P]_v + sum z_jk lambda_jk)/Dv),        (18)

for lambda supported on the block with entries in {-1,0,1}.
Reshape them as usual, giving each its own opposite-axis
coefficients. The floors can be signed. In a proof change
resample precisely those t bits independently, calling the
result x'. On the tape put lambda=x'_bits-x_bits. Then

    D_v(G,x') - D_v(G,x) = U_lambda                           (19)

unless some entry of phi(x') is <D0. Indeed use (17) in
the difference of the two integer floors. Dropping e_low
can change a floor only by crossing the preceding boundary,
which requires the final residue to be <D0. This covers
negative differences as well. The bound is for the *one*
actual lambda, not a simultaneous bound over all columns.
Unconditionally x' is uniform independent of G. Except
with probability 2^(-d) at least one coordinate is odd,
and then every row phase is uniform given x'. The total
exception probability on both axes is at most

    e_wrap = 2^(1-d) + n1 (1/p+1/pR).                        (20)

Use (19) at both axes, with old and resampled factors
a,b and a',b'. In the output (9) replace a b by a' b'.
This is a paid whole-law change, because

    K(a' b'-a b) = K(a'-a) b' + K a (b'-b).                  (21)

On the good tapes the right side is a shift of R rho
using coefficients of norm <=K(u+2). The sign for a
translation from (9) to the new draw is **plus** in rho.
The costs are (20) plus at most wNew (u+2)K/J, where
wNew counts all the new and old coefficient slots in this
record. Equivalently first compare the two laws on the
coupled tape conditional on all but rho, then average the
interval bound and charge (20) on failures. There is no
test on an ordinary input, conditioning of its coins, or
use of an out-of-box coefficient by the issuer. In (15)
one can therefore start the unresolved comparison with
these bits already independent of the responses.

**A full-length displacement.** The same construction can
move *all* digit coordinates at once if the displacement
comes from a public list. This does not require enumerating
its signed digit differences. Take at most T^2 increments
h in (Z/Dv)^d independent of x,G, either fixed or fresh
public draws. Replace (18) by the directions

    U_h=floor((D0 [P]_v + Z(h))/Dv),
    L_jk=(2 z_jk-z_(j,k+1))/Dv,      z_(j,a_v)=0.            (22)

The second list is shared across increments and consists
of bits by doubling of the residues. For a privately
chosen increment from this list, independently of x,G,
put x'=x+h mod Dv. Let m_jk be the outgoing binary carries
in this addition on the proof tape, including the last
carry, with m_(j,-1)=0. As integers,

    x'_jk=x_jk+h_jk+m_(j,k-1)-2 m_jk,
    Z(x')=Z(x)+Z(h)-Dv sum_{j,k} L_jk m_jk.

Consequently, up to exactly the exception in (20),

    D_v(G,x')-D_v(G,x)=U_h-sum_{j,k} L_jk m_jk.              (23)

This is valid at wrap of x itself. The proof of (21)
works with precisely the same coefficient norm, now
using the opposite factor at each indicated slot with
the corresponding sign. In particular with one independent
uniform full increment on each side, x' is independent of
x even conditional on G **before retaining the increment
data**. The printer must retain the directions (22);
one must not discard the coupling to those columns.

**Joint gap still needed.** In either construction let
delta_next denote the remaining gap in (15) with its first
product using x' on each side, the second using independent
fresh x*, and the same expanded public maps and list data
in both. Including all fields the bound becomes

    beta <= 2 wNew (u+2) K/J + e_wrap
                             + delta_next + 2 e_round.         (24)

All columns are computed on supplied P at both ordinary
changes, including when P is uniform. In (14) the independent
x* can still be sampled directly. The block proof does not
give iteration for free: after a partial refresh (17)
describes the **original** phase, whereas the next floor
difference uses the shifted one. In (22) the analogous
issue is that holding the published list fixed does not
make x+h a fresh independent x*. Simply withholding the
index is not a proof of (24) without delta_next. This is
a concrete limitation on these particular transports, not
an assumption on their distributions.

## 5. Physical accounting and status

Every operation above including fixed-pivot module reduction
is bounded polynomial in N with polynomial-bit arithmetic.
In particular the high input panels cost 2 T n1 d residues
of l bits plus 2 T n1 response residues. The H,H' and
bit lists are deterministic, whether generated as needed
or preprinted. For (24) even printing both lists takes
at most 3^t+T^2+u<=2 T^2+u additional arrays per axis
per packet, plus at most T^2 d l bits for the increments
per axis per packet. Absolute entries are <=u+2 even on
inactive panels. Thus wNew<=wR+2 n1 (2 T^2+u), and
the box costs in (24) are <=poly(n) T^2 2^(-n).
In the all-tape bound add at most
2 d1 (2 T^2+u)(u+2) J=o(q), using T<=2^(n/65536).
The total number of tile vectors per axis per group
is at most

    T d1 [(1+u)(1+log2 p)+2 T^2+u] <= T^8

eventually. Per requesting row the representative has
at most 2 m W T^8+2 k_b+1 entries of log2 q bits, including
the checksum coordinate, with the smaller bound using the
actual tile list also valid. The single Bsum of M residues
is a group control. No row computes or selects an extra
table of carries or a pivot matrix. In particular (10) is
a proof distribution, not an additional row lookup.

As in Q164 Section 5, use the (tile,x) scan for a left
value and (tile,y) for the opposite coefficient, and
interchange these for right terms. Use the literal 23/5
sum bound there with guard bits, binary multiplication
and reduction, summing D separately. The global options
cost at most

    poly(n) [ (M/W) T^(184/5) + k_b^(23/5) ] <= poly(n) M/T

by W>=T^1024 and k_b^(23/5)<=2^(23b/30). The scalar Bsum
coefficient times the selected control is a separate
product. For r=T^3, g=T^2 use poly(n) g subbank choices
including this table. With I=2^floor(h/2), Jsize=2^b,
the resulting count at the Q164 interface is

    2^o(n) [(I+Jsize) M/T + (I/r)(r+Jsize) g]
        <= 2^(h-floor(b/65536)+o(n)).

This accounts for all T normalized vectors, the panels,
the common matrix D, control, and deterministic program
copies. The use of the stated integer sum and upper
transfers is conditional on those earlier results; this
is not an independent recertification of the array,
signed-cycle, routing or shuffle arguments.

For a boundary check cL or cR equal to zero gives no
high correction. A unit pair gives K, not zero mod q;
K d1(u+2)^2<q/8 eventually is only a reading bound.
At T=1 the checksum costs a whole row. The price uses
growing T. All divisibilities and inequalities are for
large n, with the finite common fallback and padding of
[the earlier account](product-reservoir.md) Section 6
unchanged (n=0 empty, n=1 endpoint parity).

**First gap.** The proof does not finish (24) or (15)
on still-genuine panels, nor the deletion (10)
in the first version. In particular I have no bound
delta_refresh<=1/(256 C0), C0=2^100, which together
with (3),(8) and negligible ordinary costs would put
(16) within 1/(128 C0) eventually. This is a calculation
of the intended budget, not an assumption of that bound.
The earlier signed amplification, not a union bound on
constant errors, would still be needed to reach negligible
whole-word comparison before taking polynomially many
fresh calls. The conditional slack parameters remain
xi=1/(4*65536), eps=xi/[144(8+xi)] at that interface.
The construction is for the unrestricted packet law;
it proves neither its full comparison nor B.
