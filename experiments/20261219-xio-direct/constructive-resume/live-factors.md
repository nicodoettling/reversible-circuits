# Live factors for a signed group relation

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Checkpoint](live-checkpoint.md), [plan](../plan.md),
[tracks](tracks.md) Sections 1 and 5, [Q164](../rank-shift.md),
[Q165](../one-relation.md). **Partial.** I give a joint publisher
with two live factors, a proved aligned change including an exact
transfer of a *marked* factor, and an ordinary change on the
other axis when unmarked. They do not yet meet at the required
joint law. No assumption on that law.

The target is B for each fixed polynomial source bound: N=2^n,
positive n-wire NOT/CNOT/Toffoli words (distinct wires, unordered
controls, rightmost first), bounded poly(N) generation, exact same
permutation on every tape, same n wires, one public length
Theta(N^(1-eps)), constant eps>0. Compare all public data and
whole words given both equivalent spellings, including unequal
lengths, with nonuniform poly(N) tests and poly(N) fresh calls,
gap negligible in N. Not a uniform word law.

## 1. Review of the change to Q165

**Checks out at the claimed local scope.** Use Q164's revised
k=2^(2 floor(b/25)), k_b=2^(2 floor(b/12)), not the example
k_b in Q160 Section 1. For n/4<=h<=n-3, b=ceil(h/2),
M=2^(b+o(n)), W=2^floor(b/64), m=M/W^2, T=2^floor(b/65536),
r=T^3, g=T^2. The single packet width is d1=R2+2n^2,
R2=(14+K-1+2(m0-1)) n in Q159's notation. A real record
answers Y_j=A_j B_j+D z_j over F2: the D columns are the two
ports, and the factors include the two switched terms of Q160.
The same representation generates the one independent helper
on this D. No helper is needed on another vertex or edge.
U is the XOR of all T+1 answers; the supplied answer replaces
just its concrete summand in Sim. In particular there is no
conditioning of D or of any upper tape on U.

Keep Q164's Y0 with H=[D | U], one track per position,
j0=(T+1)d1(d0+1), w=2mW j0+2k_b+1. Use the ring and
ordinary inputs below. With b_U the U coordinate vector,

    Y0 h_j = Delta Y_j - e_j f_j,      Y0 b_U = Delta U    mod q.

Indeed (pA+e)(-f)+pA(pB+f)=Delta AB-ef and the H
coefficients are (z_j,0), not a quotient section. For the
changed row use h'_i=b_U-sum_{j!=i} h_j including helper 0.
Since U-sum_j Y_j is coordinatewise even,

    Y0 h'_i = Delta Y_i + sum_{j!=i} e_j f_j               mod q.

This holds for arbitrary supplied Y_i, without h_i. Other rows
remain h_j. When all tracks are honest, for *each* i the
difference h'_i-h_i is the same signed v*=b_U-sum_j h_j, and

    Y0 v* = E* = sum_j e_j f_j                             mod q.   (1)

The signs are all plus on the right, and an even *integer*
carry need not vanish before multiplication by Delta. Centering
v* modulo q only after the subtraction preserves both (1) and
S v* modulo Z. The rank list now has s=(T+1)d1 terms per tile.
There is no need to choose or disclose a row orientation.

For the bare Q165 publication, condition on the true supplied
packets and matrices and sample the helper, hence U. At the
installation of 0, H0 (the T private rows) uses no h_0. At
erasure of i, even row i uses no h_i. The *widths and formal
positions* in H0 stay fixed. For either such position two
ordinary comparisons translate the independent responses
by pA and pB; under uniform responses those translations
disappear. Recompute all fields depending on the public tracks,
including the high map. Total 4 Ebox(m W d1,B0). No response
error or challenge secret is needed. The supplied real packets
may remain with the test throughout. This check also applies
with extra fields generable by the same forward procedures.
It does **not** license adding E* to the inactive publication.

On a stopped branch the experiment uses the supplied peer
packets; on completion there is just the one missing packet
per affected vertex and designated row, with the supplied
answer sufficient. Other groups need no packet from this
group. The unused helper has no upper alias. This matches the
Q160 Section 3 regeneration interface; the two copies of a
changed edge answer still use the same translated table.
The common direction assertion is for the same all-honest
tape *before* selecting i. Offsetting a single ordinary column
by S times a binary vector implements multiple middle changes
with the low explicit translation charged once per 1. It
does not give a simulator with several unknown input packets.
The outer signed proof and frame are dependencies as in Q164,
not recertified here.

## 2. A two-factor publication

Use Q164's parameters

    d0=n^c (fixed integer c>=3), l0=2 ceil(n^4/2), Z=2^l0,
    ell largest odd <=floor(l0/6), q=2^ell, p=2^((ell-1)/2),
    Delta=p^2=q/2, S=Z/q, a0=d0 l0, b0=d0 ell,
    B0=2^(n^2), Bb=2^floor(n^2/2), Jl=p, Jh=2^floor(9 ell/2).

Thus q^6<=Z<4096 q^6. X-box means uniform integer in
[-X/2,X/2). Ebox(d',X) below is exactly tracks (1), with
R0=(d0+1)l0+4n^2,

    eta0 + d' 2^(-2n^2) + 10 R0 exp(-pi n^4/2)
                         + d' R0 d0 n^2 / X.

The only cryptographic comparison used here is that ordinary
decision input: uniform d0 by R0 matrix mod Z, independent
uniform secret, independent integer errors of weights
exp(-pi z^2/d0^2), versus independent uniform responses.
Retain eta0 at the enlarged nonuniform poly(N) sizes, needing
negligibility in N, not just in d0. Tracks Section 1 gives
the explicit binary combinations, reduction mod q or Z,
and fresh boxes. Odd ell makes no difference to that proof
since q divides Z. No common-secret auxiliary input is used.

For each tile tau and lane j<=s publish a binary b0 by W
matrix J_{tau,j} and W residues

    R_{tau,j}(y) = [ b_{tau,j}^tr J_{tau,j}[:,y]
                            + beta_{tau,j}(y) ]_q.                  (2)

Use independent binary matrices, and for b use the powers-of-two
gadget applied to independent uniform d0-vectors modulo q, taking
nonnegative lifts. In a live lane beta is a small private row,
say norm <=2 B0. A dead lane may instead issue fresh uniform
residues, with the no-mark convention of Section 4. Set
l=m W s. Write R,J for the M by l and M by l b0 maps with
one output at (tau,x,y) given by summing the respective products
of R_{tau,j}(y) and J_{tau,j}[:,y] against coefficients indexed
by (tau,x,j). B is l b0 by l, repeating the block column b
on the diagonal for each x. Thus on live lanes, in integers,

    R-J B = beta_map + q Dwrap,      ||Dwrap||_max <= b0+2.       (3)

The bound follows by taking the actual remainder in (2). The
symbol Dwrap has nothing to do with the port matrix D.
Importantly J is binary, but R need not have small entries.

Take Abar=[Y0 | R | J], u=w+l+l b0. Use the Q164 Section 3
public kernel generators for Abar mod q, nonnegative lifts,

    Cplus=[Cker | q Id_u],         Hi=Abar Cplus/q.

This is integral with row 1-norm <=(2u^2+2u)q, since Abar
has entries <q. This is a *high* map only: no assertion that
R has small row norm as a Q164 low dictionary.

Draw V uniform binary T by a0. Independently draw uniform
P0,A,Theta,Psi mod Z of a0 rows and w,l,l b0,2u columns,
respectively. Let rho,alpha0,eta,eta_h have T rows and those
same respective widths, independent entries from boxes
q^2,q^2,q^4,Jh. Let N0 have a0 by M independent q^5-box
entries. For an integer T by l array Lambda put

    alpha=alpha0+S Lambda.

Lambda can be fixed from the active data (a *mark*), or
sampled from independent Jl-boxes on live lanes. Take
||Lambda||_max<=p and Lambda=0 on any dead lane. Besides the
inner publication, J,R,V, issue only the following mod Z
and their prescribed deterministic program data:

    L   = V P0 + S H0 + rho,
    C   = V A + alpha,
    F   = V Theta + alpha B^tr + eta,
    Ch  = V Psi + eta_h,
    K0  = P0 Y0^tr - A R^tr + Theta J^tr - Psi Hi^tr + N0.        (4)

On dead lanes put B=0. All products in K0 are summed *before*
printing. The addressed read on the T rows is

    L Y0^tr - C R^tr + F J^tr - Ch Hi^tr - V K0
      = S H0 Y0^tr + rho Y0^tr - alpha (R-J B)^tr
                         + eta J^tr - eta_h Hi^tr - V N0.           (5)

The large part of alpha kills q Dwrap because S q=Z.
The small part needs no modular cancellation. Thus for an
actual endpoint with Q165's H0 the error about the desired
Z/2 bit has absolute lift at most

    S s B0^2 + w q^3 + l (b0+1) q^3 + 2l S p B0
       + l b0 q^4 + (2u^2+2u) q Jh + a0 q^5 < Z/8

eventually, on every tape. This includes uniform dead rows
and arbitrary supplied answers. Use Q164's strict circular
test with fixed ties and the contract's common finite fallback.
One actual sampler is to mark each active track's lanes
locally, set beta=f there, use dead lanes for the omitted
track, and use (4). A different sampler uses beta=f+xi
with fresh independent B0-box xi on active lanes. The
distinction is essential below.

## 3. Proved aligned change, including marks

Condition on the entire honest middle data and any live beta
and b, sampled before the fresh outer comparison. Given a
known v of norm <=2q and integer a of norm <=B0 supported on
live lanes such that

    Y0 v = beta_map a   mod q,                                    (6)

one ordinary comparison in each direction transfers

    H0 -> H0 + unit_i v^tr,   Lambda -> Lambda + unit_i a^tr.     (7)

This does not require the marks on the two ends to have the
same law. In particular a mark can move from a retiring active
lane to a newly active lane. With independent Jl-boxes on the
changed entries, the second transfer can instead be absorbed.

Indeed x=(v,-a,B a) has norm <=q(B0+2) and is in the modular
kernel of Abar by (3). Write x=Cplus d by taking canonical
kernel coefficients then appending the *integer* correction
divided by q, as in Q164. Thus ||d||_max<=u q+B0+2 and

    Y0 v - R a + J B a = q Hi d                                  (8)

exactly. Only public map preprocessing and supplied known
vectors are used. In particular no claim that B a is small
on the scale B0 is needed.

At Z take the T-sample response y using Ebox(T,Bb), with
V the binary expansion of the corresponding uniform matrix.
In the ordinary branch y=V gamma+zeta with gamma the gadget
applied to its secret, zeta fresh Bb-box. For j'=0,1 take
y'=y+j' S unit_i and append to the four row fields L,C,F,Ch

    y' v^tr,         y' a^tr,        y' (B a)^tr,      y' q d^tr,

leaving K0 unchanged. This is forward computation; it uses
neither gamma nor zeta. Uniform-response laws agree exactly.
In the ordinary branch translate P0,A,Theta,Psi by gamma
times the four indicated rows. Conditional on the ordinary
coins the independent uniforms stay independent uniforms,
and (8) cancels the entire translation in K0. Translate
rho by zeta v^tr, alpha0 by zeta a^tr, eta_h by zeta q d^tr.
The shift j' S q d^tr vanishes. The change in alpha B^tr
is exactly the remaining term in F, including the j' S
part. **There is no translation of eta.** The Boolean cost is

    2 Ebox(T,Bb) + 2 [ 2 T w Bb q/q^2 + T l Bb B0/q^2
                         + 2 T u Bb q (u q+B0+2)/Jh ].            (9)

For independent Jl-box absorption add at most l B0/Jl.
A binary vector instead of unit_i costs only its weight
times this last addend. These statistical charges are
negligible in N since log2(T u)=O(n), ell=Theta(n^4).
If a=0 this includes the unmarked modular kernel case.

## 4. What an ordinary right change supplies

On lanes with all Lambda entries zero, suppress the
alpha0 B^tr term in F at TV cost <=T l b0/q: each affected
entry is bounded by q^3 before translation in a q^4-box.
B then has no further use in these lanes except generating R.
This is valid jointly with other lanes and K0, which uses
Theta, not a separately printed Theta-A B^tr. It is also
valid for any already sampled f in an honest inner track.

For beta=f+xi with independent B0-box xi, one ordinary
comparison per such (tau,j) now replaces R by independent
uniform responses. Use the binary expansion J of the ordinary
matrix and translate the supplied response by the known f.
This changes *every* dependent read and field by recomputation,
including Cplus, Hi and K0. The cost for all such lanes is at
most

    m s Ebox(W,B0) + T l b0/q.                                    (10)

The resulting dead lanes need no f. Thus when removing a
track, remove its unmarked right lanes **first**, then do
the two original Q165 comparisons. Install in reverse order.
For independent fresh beta=xi the same argument just omits
the translation by f. When Lambda is nonzero in other lanes
one keeps the corresponding B blocks in F throughout.

For beta=f exactly, the tape used in the inner response Q is
also used in (2). The comparison above installs f+xi, not f.
The simple exact middle path for (1) would take beta=f
everywhere, a the concatenation of all e_j, Lambda in Real
equal to -e_j in row j on its own lanes and zero elsewhere.
After (7) row i has e_j on every lane j!=i, including 0,
and zero on i. Every other row still has just its own
negative mark. These endpoint prescriptions require only
available packets. With these marks the scaled live term
in (5) cancels the inner product errors exactly. **The
ordinary installation and erasure for this exact choice have
not been proved.** Nor does the suppression bound for alpha0
suppress S Lambda B^tr on a marked lane.

For the version beta=f+xi these same procedures give the two
inactive steps at total cost <=4 Ebox(m W d1,B0) plus twice
(10). The middle identity instead has excess

    X = sum_j e_j xi_j                                             (11)

over (1), with the sum over all tracks and their d1 lanes.
This is a *single* common excess, not T independently needed
controls. Its entries are bounded by s B0^2. The magnitude
suffices for reading (5) but not equality (8). Installing the
extra scalar control X literally would use xi in (10) and
e in the inner inactive comparison, neither of which that
procedure supplies. No conditional or joint ordinary input
is being invoked here.

## 5. Physical price

Use Q164 Section 5 with j0+s(1+b0)=O(T poly(n))<=T^8
eventually. J is stored by (tile,y,j) and its bit position.
R uses the same lookup without the bit position; C,F use
(tile,x,j) and the corresponding scalar index. All these
and the inner and high coefficients are fixed row actions.
Compute Cplus Ch_i^tr modulo Z q offline, dot with Abar at
the addressed row modulo Z q, then shift right ell bits.
Mod Z alone would not justify division. This charges all
copies of R,J also in the high product. There is only one
a0 by M bank K0 per T rows. No hidden B, Dwrap, beta,
Lambda, or private mask is an extra control.

In particular per reading row the constant count in bits
is at most poly(n)((M/W) T^8+k_b+1) outside the group
controls. With the literal sum bound of Q163 audit Section 3
as in Q164, the global option count is at most

    poly(n) ((M/W) T^(184/5) + k_b^(23/5)) <= poly(n) M/T

by W>=T^1024 and k_b^(23/5)<=2^(23b/30). U and K0 are
separate group controls. A constant number of additional
M-entry controls of poly(n)-bit width would also fit, separately
from both long sums. The subbank cost is poly(n) g. Thus
with I=2^floor(h/2), Jsize=2^b the conditional scalar total is

    2^o(n) [(I+Jsize) M/T + (I/r)(r+Jsize) g].

All preprocessing is bounded poly(N), including the dense
kernel matrix. Counting it as generation storage is not
license to disclose different extra data in the two laws:
all emitted program constants here are deterministic functions
of the compared fields. The conditional transfer parameters
would remain xi0=1/(4*65536), eps=xi0/[144(8+xi0)] from Q164,
subject to its signed, array, routing and shuffle dependencies
and the missing group comparison within 1/(128*2^100).
No direct union bound on a constant gap over calls is used.
