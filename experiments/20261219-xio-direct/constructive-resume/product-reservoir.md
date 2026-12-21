# Two-axis subtraction with a common product table

Role 2 on 146675c with direct drafts. [Checkpoint](reservoir-checkpoint.md),
[contract](../plan.md), [Q164](../rank-shift.md),
[Q165](../one-relation.md), [previous one-axis construction](live-factors.md).

**Partial constructive result.** A new issuer with one short
calculation on each axis, one extra group table, no outer LWE
selector, no private pivot space and no approximate middle change.
I get exact identity of the complete issued strings in the fully
populated middle. I can make the original inner changes through
ordinary inputs. Two further unselected changes per end, on the
fresh auxiliary arrays, are **unpaid**. In particular removing
the inner errors from the residual product does not make
publication of the new product independent of those changes.

B means each fixed polynomial bound on positive n-wire NOT,
CNOT and Toffoli sources, distinct wires, unordered controls,
rightmost first, N=2^n, bounded poly(N) generation, exact same
permutation on every tape, same n wires, no setup, common
public length Theta(N^(1-eps)), constant eps>0. Compare all
printed words and public data given both equivalent descriptions,
including unequal lengths, at nonuniform poly(N) size and
poly(N) fresh calls, with negligible gap in N. The constant
comparison target below is **only** for the last-cycle group
inside the earlier signed reduction. Nothing here assumes a new
comparison, deals with a uniform word law, or changes the contract.

## 1. Data and constants

Use the Q165 one-omission interface directly, not two balanced
lists for each row. At n/4<=h<=n-3 use

    a=floor(h/2), b=h-a, I=2^a, Jsize=2^b, M=2^(b+o(n)),
    W=2^floor(b/64), m=M/W^2, T=2^floor(b/65536),
    r=T^3, g=T^2, k_b=2^(2 floor(b/12)), k=2^(2 floor(b/25)),
    K=2^(2 ceil(log2(log2(n+4)))+1)-1, m0=ceil(log2(12n)),
    d1=(14+K-1+2(m0-1)) n + 2 n^2, s=(T+1)d1.

M has the divisibilities of Q164. The common binary D has M
rows and 2k_b columns. A packet j, 0<=j<=T, supplies binary
matrices A_j,B_j of sizes W by d1 and d1 by W per tile, and a
global port column z_j. The bit table Y_j on all tiles obeys

    Y_j = A_j B_j + D z_j  over F2.

The switches, zeros and disabled lanes are included in these
dimensions. The proof below needs no particular factor law. Keep
the given packets, matrices and all the external context of the
comparison. Packet 0 is the extra independently generated
packet on this D. Use the actual U=XOR_j Y_j. In Sim on i
substitute the supplied bit table at i, not a reconstruction of
a packet. Real omits 0, Sim omits i; all other packets are
available. No table of separate Y_j is public.

Use

    d=n^c for the prior fixed integer c>=3, l0=2 ceil(n^4/2),
    Z=2^l0, ell largest odd integer <=floor(l0/6),
    q=2^ell, p=2^((ell-1)/2), Delta=p^2=q/2,
    B0=2^(n^2), B1=2^(3 n^2), n1=m W d1.

Here an X-box is uniform on the integers in [-X/2,X/2).
All draws in the algorithm are independent entrywise finite
fair draws unless explicitly reused. All response calculations
are over Z/q. All lift bounds below are for integers.

The only cryptographic term used in a proved change is the
ordinary [tracks Section 1](tracks.md) term at enlarged sizes,

    R0=(d+1)l0+4 n^2,
    Ebox(l,B) = eta0 + l 2^(-2n^2) + 10 R0 exp(-pi n^4/2)
                         + l R0 d n^2/B.

This is the uniform d by R0 matrix mod Z, independent uniform
secret and independent integer errors of weights exp(-pi x^2/d^2)
versus uniform responses, cost eta0. It is the same ordinary
quantitative input as [array Section 2](../binary-route/array.md),
not a claim about a rate from the definition. Reduction modulo
q, binary column combinations and independent fresh boxes are
exactly the proof of tracks (1), including for odd ell. All
needed ordinary terms must be negligible in N at the enlarged
nonuniform poly(N) sizes. No response with an attached error
table is provided by this input.

## 2. Printer

Each of the T+1 positions has four panels. A left panel has a
uniform n1 by d matrix G and a response P of n1 residues. Read
each column of G and the response as m left factor arrays in
fixed order. Right panels have the analogous right shapes.
For a private length-d column l write G l with the same reshape.
Use independent matrices G,J,C,F and independent uniform secrets
s0,t0,s1,t1 **per position**. Here C,F are public matrices,
not the constants of the upper proof. Independently sample
fresh B1-box arrays u_j,v_j with the two factor shapes at
**every** position, omitted or not. Issue the one extra group
control

    X = sum_(j=0)^T u_j v_j                                     (1)

tilewise, in residues. Each term in this display sums d1 outer
products. No constituent table, factor or assignment is printed.

At a live (nonomitted) position, suppressing j, sample B0-box
arrays e,f and form

    P = G s0 + p A + e,         Q = J t0 + p B + f,
    R = C s1 + u + e,           S = F t1 + v + f.               (2)

At the omitted position draw P,Q independently uniform and

    R = C s1 + u,               S = F t1 + v.                   (3)

The matrices and all four responses are public in fixed order.
The omission is not labeled. At (3) there is **no** need for
the omitted A,B,z,e,f. In both (2),(3), the u,v entering the
responses are the ones in (1). They are not printed separately.

Form a public module map H. Per tile concatenate, in every
position, P,R and every reshaped column of G,C as a left list L,
and similarly Q,S and J,F as a right list V. Both inner sizes
are j0=2s(d+1). For independent coefficient arrays l,r0 on
the tiles and a single global vector b0 and scalars b_U,b_X set

    H(l,r0,b0,b_U,b_X) =
          L l + r0 V + Delta D b0 + Delta U b_U + X b_X mod q. (4)

The two products have full free opposite-axis coefficients
of sizes j0 by W and W by j0 per tile. The number of formal
coefficients is w=2mW j0+2k_b+2. The public vectors selecting
the last two entries are denoted t_U,t_X.

Here is the actual computation of an active private column h_j.
Subtract the second left panel from the first using its own
issued keys, and likewise on the right:

    a'=(P-G s0)-(R-C s1)=p A-u,
    b'=(Q-J t0)-(S-F t1)=p B-v.

Use the coefficients for a' v + p A b' in (4), plus b0=z.
Explicitly use v,-v and the respective multiples -s0_i v,
s1_i v for P,R and the two sets of matrices, and p A,-p A
and the respective multiples -t0_i p A,t1_i p A for Q,S
and their matrices. All other positions have zero coefficients.
The identity is

    H h_j = Delta Y_j - u_j v_j mod q.                          (5)

Indeed (p A-u)v + p A(p B-v)=p^2 AB-u v, and multiplying by
Delta reduces parity exactly. This also explains the checkpoint:
correcting -e f by e(f+v)-(e+u)v gives -u v. Direct subtraction
needs neither the intermediate marks nor the outer selected-row
field of live-factors. In particular **do not** output the private
coefficients before normalization.

Real uses h_j at all requesting rows 1,...,T. Sim uses these
same rules at j!=i and at i uses

    h'_i = t_U - t_X - sum_(j!=i, 0<=j<=T) h_j.                (6)

For the supplied bit table Y_i, arbitrary or not, one has

    H h'_i = Delta Y_i - u_i v_i mod q.

This is a subtraction of signed module elements. The product
terms cancel as integers before reduction; the bit relation
uses Delta annihilating the entire even difference. The minus
sign on t_X is necessary. Since d1 B1^2<q/8 eventually, the
strict (q/4,3q/4) test on the canonical output lifts is correct
on every large tape, with no exceptional set or public repair.

## 3. Exact normalization and the changed object

Precompute a deterministic canonical representative function N_H
using **only the public generator matrix**. Its two guarantees are

    H N_H(x) = H x,                                           (7)
    N_H(x) = N_H(y) iff H x = H y.                            (8)

To construct it, compute invertible U0,V0 with U0 H V0
rectangular diagonal, nonzero entries 2^a. Pick a remaining
entry of minimal two-adic valuation, move it to the leading
position, scale by the inverse of its odd factor, and clear
its row and column using divisibility by 2^a. Recurse on
the smaller rectangle; stop on a zero block. Use fixed ties.
For any supplied coefficient x take V0^(-1)x. At pivot i
replace its entry by the least residue modulo q/2^a and
zero all nonpivots. Apply V0 to this vector to give N_H(x).
Multiplication by 2^a gives the same answer and identifies
exactly entries with the same retained residue. This proves
(7)-(8) also for zero rows, repeated generators and rank zero.
This function need not be additive. At q=8, H=[2], the rule is
N_H(x)=x mod 4 in [0,4), so N_H(3)+N_H(1)=4 in Z/8 whereas
N_H(4)=0. Also N_H(1)=N_H(5), as required by (8).
All row and column operations are on H,
not on hidden data. No step requires deriving a factor, error
or witness from a response. Apply the precomputed rule to
the issuer's own forward coefficients only.

Print the normalized vectors at all T requesting rows, the
public ingredients of (4), and deterministic program data
only. In the fully populated middle share all the coins of
(2) at every position. By (5)-(6) the two coefficient choices
have exactly the same H-image at **every** row, including i.
Thus (8) gives identical complete publications. The middle
comparison costs zero, including copies, row choices and group
controls. In contrast, the old one-axis auxiliary calculation
left the product of an inner and a fresh error, and comparing
the unnormalized marked fields required another ordinary change.

Throughout, take the entire signed sum (6), including any pad
correction in Section 5, **before** applying N_H once. Reads use
(7); identity of the two publications uses (8). When parameters
change in Section 4 the postprocessor recomputes the function
from the supplied H. In (11) H and the input to the function
are fixed on the coupled draws. None of these uses distributes
N_H over sums, subtractions or coefficient shifts.

## 4. What the ordinary comparisons actually pay

First install P,Q at 0 in Real while (3) still applies to
R,S. This costs 2 Ebox(n1,B0). Use the two supplied arrays
separately, add the known p A or p B, and recompute H, the
normalizer and every printed field. Neither e nor f of that
position has any other use; its u,v are independent private
draws. In the next intermediate law one can sample P,Q oneself
and know both errors. Change the sleeping R,S of position 0
to the lower line of (2). The position still has zero private
coefficients. The exact middle then applies. Reverse these
two stages at i in Sim, first removing e,f from its R,S,
then erasing P,Q for another 2 Ebox(n1,B0). Other positions
and their coefficients are regenerated once with their actual
coins throughout. In particular removing P,Q first at i
would not be justified by this proof.

Here is a precise **account of the unpaid change**, using only
a single tile lane of fresh data at a time. This is not a
black-box input. For a fixed integer W-column z of norm <=B0
write g(z) for the actual Boolean difference maximized at
the enlarged size between j=0,1 on

    C, F,    C s+u+j z,    F t+v,    u v^tr                     (9)

where C,F are independent uniform W by d matrices modulo q,
s,t independent uniform d-columns and u,v independent W-columns
of B1-boxes. All products in the release can be residues. The
transpose on the last field converts the second column to a
row. The opposite-axis change has the same bound by renaming
and transposing. Put gamma=max_z g(z). This is an upper bound
target, **not asserted small**.

For the version of (9) exactly as written, use a small layout
change in (2)-(3): give the second panels C,F independent
secrets for every tile and rank lane. The first panels G,J
still use their original n1-sample secrets. No matrix shape
or number of public entries changes. In (4) the opposite-axis
coefficients are already free per tile and lane, so insert
s1_i,t1_i for that particular tile and lane in (5). Use this
layout for the following quantitative bound.

Condition on all packet and inner draws, before drawing any
auxiliary coins. Change the left and then the right response
separately for every lane. At each change the postprocessor
can add the known offset to the other response if already
present. Insert the supplied dyad by addition into (1) with
all other independently generated products. Other live rows
can require their own second-panel secrets, never the one
undergoing the change. (6) only uses the summed table via
the formal t_X and all the other rows. Thus the whole-group
bound with both inputs included is

    beta <= 4 Ebox(n1,B0) + 4 m d1 gamma.                       (10)

There is no loss T in (10), as just 0 and i are touched.
The single-dyad release is stronger than needed. One should
not charge (10) on top of a simultaneous gap: alternatively
keep original n1-sample secrets, one pair of matrices and
two shifted responses of length n1 in (9), use the **sum**
of the d1 products per tile and both known offsets at once.
If the resulting actual maximum difference is g_all the
bound is 4 Ebox(n1,B0)+2 g_all. This second layout has the
same exact middle proof. The group budget in Q165 is
1/(128*2^100); e.g. gamma<=1/(1024*2^100 m d1) suffices in
(10) eventually, assuming the ordinary quantitative bound.
These costs are for nonuniform poly(N) tests including the
polynomial generation and normalizations.

The unchanged-product coupling u'=u-z leaves a product
difference -z v^tr, even when both public responses are kept
fixed. Merely charging W B0/B1 for the first box translation
omits this term. The ordinary comparison for C s+u has no
output u v^tr. Generating (1) from independent substitute
noise at the sleeping end, then using actual noise at the
live end, is not a step in the proof. Section 5 gives a
positive variant that does pay for the auxiliary change and
isolates the resulting cost elsewhere.

## 5. A paid variant: a common additive pad on the table

Take the same genuine printer but replace X by X'=X+Z0
where Z0 is an independent M-table of B2-boxes with
B2=2^(6 n^2). Use X' also in (4), with t_X now selecting
this control. In Real there is no change to (5); in Sim
(6) now has additional read error -Z0. Thus large-tape
utility remains exact even for arbitrary supplied answers,
since d1 B1^2+B2<q/8 eventually. There is only one printed
table in place of (1). Do not publish Z0.

The **whole preparatory change** of the two second panels at
one unselected position now costs in TV at most

    tau = 2 n1 B0/B1 + M d1(2 B1 B0+B0^2)/B2.                 (11)

Indeed to go from (3) with genuine first panels to (2) put

    u'=u-e, v'=v-f, Z0'=Z0+e v+u f-e f.

These are tile products for that one position; adjust the
single global pad by the entire stacked table. Both response
arrays and X' stay exactly fixed. No coefficient from that
position is needed anywhere, including in (6). The shear
of Z0 is a translation conditional on u,v before the latter
translations. By independence and contraction, charging that
translation first and then the two independent factor boxes
gives (11). The inverse direction costs the same by symmetry
of TV. This works even with the smaller per-lane secret layout.
Both ordinary inner changes still apply. In particular it
is possible to go **all the way to two genuine inputs on
both sides** with only independently established ordinary
terms and negligible statistical loss, with this modified
table.

There is a useful exact trade here. Generalize (4) by any
additional common short columns D0 with the appropriate
physical price, and sample the pad by any bounded forward
procedure. If Z0=D0 t mod q with an available witness at
the simulated endpoint, then using +t on those coefficients
in (6) restores (8) in the middle. To use (11) in that
version one must also couple the **printed D0 and corrected
coefficient**, not just X'. For example printing Z0 separately
and using t=1 makes the middle exact but does not keep Z0
fixed in (11). With the independent pad and no such change
the exact difference of the two H-images in the middle
is -Z0 on row i. A small norm for this difference is a
utility statement only. So (11) is a positive incorporation
of the product shift, not a bound for (9), and not yet a
complete publication proof.

## 6. Price, dependencies and first gap

The direct coefficient representation has no K0,V-selector,
high carry map, power-bank, error list or new setup. One group
has O(m W j0) residues for its panels, two length-M group
controls U and X (or X'), and T w row coefficients; D is the
existing global control. Every residue has poly(n) bits. Even
the intermediate matrices needed for elimination have polynomial
size in N and need not be emitted. Matrix multiplication over
the ring, diagonalization, verification and all sampling cost
bounded poly(N) time.

The literal [Q164 Section 5](../rank-shift.md) count applies:
each of 2 j0 terms uses one (tile,x) and one (tile,y) scan
with the roles reversed for the right list. All global
address predicates are fixed in the layout. Their constants
and actual coefficients are precomputed for the requesting
row. Use the stated [integer sum bound](
../discovery-resume/q163-audit.md) Section 3, multiplication
and interval testing on poly(n) bits. As 2 j0<=T^8 eventually
and W>=T^1024, tile and global D choices cost at most

    poly(n) [ (M/W) T^(184/5) + k_b^(23/5) ] <= poly(n) M/T.

The two shared controls are each multiplied only once after
row coefficient selection, outside those long sums. This
uses poly(n) g subbank choices with g=T^2, including both
tables and all bit copies. There is no address control for
a private product term. The previous scalar accounting with
r=T^3 is consequently still

    2^o(n) [ (I+Jsize) M/T + (I/r)(r+Jsize) T^2 ]
         <= 2^(h-floor(b/65536)+o(n)).

This uses the upper Q165, Q164, Q160 and signed-cycle and
frame interfaces, including their separate ordinary inputs;
they are not recertified here. The conditional slack
xi=1/(4*65536), eps=xi/[144(8+xi)] from Q164 is unchanged
with the independent array, routing and shuffle transfers.
At that handoff take 2^floor((1-eps)n) symbols or floor after
division by 2+3 ceil(log2(n+1)) for a serialized bit bill.
Use actual surplus, the odd five-symbol identity
X_a CX_ab X_a CX_ab X_b (a controls) if needed and doubled
NOTs. At fixed small n>=2 use the common shortest spelling
with fixed ties padded to the common source bound plus six;
n=0 empty, n=1 respect the endpoint parity. Finite leaf
fallbacks can print the common table. Only after a negligible
whole-word comparison with both spellings supplied may one
telescope polynomially many fresh calls; (10) is not that
bound.

## 7. Preferred implementation: one checksum, no helper

The reservoir permits a further simplification of the actual
issuer. There is no reason to introduce an omission at Real.
Delete packet 0, replace s by T d1 in the panel counts, and
start Real with **every position live**. Define H_base by (4)
without its last two columns. Print just one M-table

    Bsum = sum_(j=1)^T H_base h_j  mod q                       (12)

in Real. Attach it as the last column to H_base to form H_new;
this is an ordinary residue column with coefficient 1, **not**
a bit column scaled by Delta. Do not separately print X or U.
Real issues the T outputs of N_(H_new) on (h_j;0). The common
preprocessing uses (8), not an additive operation on normalized
vectors. Equivalently (12) is Delta times the XOR of all real
answers minus the sum of their fresh products.

On i, Sim generates all other records normally. Generate the
panels at i by (3), take Y_i from the given answer, and put

    Bsum = Delta Y_i - u_i v_i + sum_(j!=i) H_base h_j,
    a_i = (-sum_(j!=i) h_j ; 1).                              (13)

Use N_(H_new)(a_i) there and exactly the Real rule elsewhere.
Then H_new a_i=Delta Y_i-u_i v_i holds including at an arbitrary
supplied table. This proves utility by (7). No H_base preimage
of this arbitrary answer or of the simulated contribution is
needed. Everything in the unselected raw coefficient in (13)
apart from the unit uses **other** records. At the fully live
coupling (12)=(13), and the i-th images agree by (5); (8)
applied separately at every row proves literal equality.
In particular (13) is **not** constructed by subtracting
already issued representatives and claiming additivity.

This order lets the reduction start from (12), replace only the
raw coefficient at i by a_i at zero cost, then perform just
the erasure half of Section 4. The postprocessor can form (13)
using the supplied dyad in (9) plus other independent lanes,
then only its own draws of u_i,v_i when erasing P,Q. Thus

    beta_one <= 2 Ebox(n1,B0) + 2 m d1 gamma,                 (14)

or 2 Ebox(n1,B0)+g_all in the other layout. The change is
only once at the designated slot, not once per companion.
With a single pad -Z0 added to (12),(13) the analogous
preparatory cost is 2 Ebox(n1,B0)+tau. In that case the
middle i-th image discrepancy -Z0 still has to be paid.
There is no appeal to the ability to change the distribution
of a dummy input or to an additional pad-generator comparison.

The single control is selected with a row coefficient at
the price of X in Section 6. All panels on other groups are
generated normally. No private packet is shared between groups
by the new printer. At a stopped vertex use the supplied
companions; during completion at the affected group (13) only
needs the supplied designation answer and the other packets.
The aliases of the original edge contributions entering that
answer and the other groups are unchanged. No new upper edge,
helper on D, port secret or reconstructed factor is required.
For T=1 (13) just uses the last unit and pays one full table
for one row. The saving is from the specified growing T.

### Single-record consequence, independent of the four panels

There is a useful exact transfer in (12)-(13). For each record
let the actual generator return a short public list of columns
and private forward coefficients giving **one** vector b of
M residues, possibly also using the common global columns. Let
a second procedure on just the given answer return its short
list and one such vector, **without needing coefficients**.
Both vectors must pass the read bound everywhere for their
respective inputs, and all lists must be within the charged
schedule of Section 6. These procedures can otherwise have
different internal representations.

For any such algorithms the literal group gap is at most the
gap on the single joint output (list,b) at the designation,
including the paired external context. To see this, generate
the other records and their forward coefficients; concatenate
the lists and use the one global copy of any common columns.
Give the checksum column the **sum** of b and those other
images. Use the genuine coefficients of the peers and the
signed sum plus unit of (13) on the designation. This is
one postprocessor. On the true input its outputs agree
with Real by (8), and on the simulated input they are
literally Sim. Thus even a random table b that is not
supplied with a short computation on the simulated branch
can be used: there are not T published tables of that kind.
One must prove the ordinary comparison of the actual joint
outputs, not only that both read the same bits.

For example, the actual (2) gives the forward coefficients
and b=Delta Y_i-u_i v_i. In the **single-record output**
alone the variant b=Delta Y_i-u_i v_i-Z0 on both branches
has the complete comparison 2 Ebox(n1,B0)+tau by (11),
including b. It has a forward coefficient only for the
unperturbed vector. This locates the remaining issue even
without a group, an auxiliary proof designation, or the
other records. The transfer is a bound for algorithms, not
a black-box premise about any of them.

**Boundary checks.** With v=0 a left shift has zero dyad
change, whereas f or a right shift need not vanish. At
e=f=0 both unselected changes are free; this does not
replace the noise used for the inner ordinary comparisons.
For a single rank lane (5) follows from the same signed
product expansion and (6) still needs X. No rank or
nonzero-pivot assumption is made. The padded shear signs
include the minus e f term even if both responses wrap.

**Verdict.** For the exact-middle version the first unpaid
step is the unselected auxiliary translation with the actual
common product present. The fully paid preparatory variant
moves this cost to one independent pad in the middle; I have
not removed both costs at once. No estimate for a new
distribution is assumed. **Unrestricted B remains open.**
