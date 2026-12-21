# Q166. A circuit-independent comparison for the joint change

21 December 2026 on 146675c with the direct drafts.
[Q164](rank-shift.md), [Q165](one-relation.md), [contract](plan.md).
**New positive batch construction and reduction; not a solution of
B.** The one remaining comparison of this construction is stated on
plain independent random matrices. It has no endpoint, representation,
private factors, dependent sampling rule, public dictionary or
quantification over possible challenge distributions. It is an
obligation to **prove**, not a premise. No conclusion about its
hardness, and no use of it as an additional assumption.

## 1. The specific comparison

Take the Q164 parameters for each scalar block h: N=2^n,
n/4<=h<=n-3, T=2^floor(ceil(h/2)/65536), M=E L=2^(ceil(h/2)+o(n)),
d0=n^c, l0=2 ceil(n^4/2), Z=2^l0, ell the largest odd integer
<=floor(l0/6), q=2^ell and S=Z/q. Thus q^6<=Z<2^12 q^6.
Write a=d0 l0 and take b'=a for now. Use independent centered
integer boxes of power-of-two widths, as in Q164:

    B=2^(n^2),      J=2^floor(ell/2),       Jn=2^floor(11 ell/2),
    Jhi=q^3.

All displayed matrix arithmetic for publication is modulo Z.
Sample the following independent arrays:

    V  : T by a     independent fair bits,
    R  : b' by M    J-box plus q times an independent Jhi-box,
    A  : a by b'    uniform residues,
    F  : T by b'    B-box,
    N0 : a by M     Jn-box.

For **one fixed** i in 1,...,T let beta be the absolute Boolean
gap at enlarged polynomial size between the two laws, j=0,1, of

    ( V, R, C=V A + F - j S unit_i unit_1^tr,   D0=A R - N0 ).   (166.1)

All units are coordinate columns of the appropriate dimension.
Here the same A is used in both products. By row symmetry the
choice of i is immaterial for worst-case test size up to a row
permutation. Keep beta explicit at all sizes. The task is to
derive an adequate bound under just the allowed ordinary inputs
or avoid the change. The two **marginal** comparisons do not
supply this joint bound. In particular it would be incorrect to
supply an ordinary input on V and then ask for the hidden A
to make D0. Neither is R replaced by a uniform residue matrix.

The first margin we need from this comparison is only

    beta <= 1/(256 C0),        C0=2^100,                       (166.2)

uniformly for sufficiently large n at every relevant nonuniform
poly(N) size. The Q165 step concerns one designation in one
group and uses (166.1) twice. This is not a request for a
coordinatewise reader guarantee.

## 2. The actual issuer

Use the single extra packet, one control U and T+1 tracks of
Q165. Thus in the middle where all tracks are genuine the
coefficient change v* obeys

    Y0 v* = E* mod q,    E* = sum_j e_j f_j,

with the integer matrix products of (165.3) interpreted as one
M-column. In particular ||E*||_infty <= (T+1)d1 B^2 <= 2^(3 n^2)
eventually. Use Y=Y0, of size M by w, exactly as in Q164 with
the Q165 dimensions, with fixed lifts in [0,q). Use **no**
kernel or high extension. Take H to be the T by w coefficient
rows of Q165, with (165.2) in Sim. The common binary column U
and all raw tracks are included, as before.

In (166.1) use j=0. Take additional independent uniform mod Z
matrices P of size a by w and X of size b' by w. Sample an
independent q^4-box rho of size T by w. Publish besides the
tracks, packet control U and original public data **only**

    V, C,    O=X Y^tr + R,
    L=V P + C X + S H + rho,        K=P Y^tr - D0.             (166.3)

Do not publish A, X, R, P, F, rho or D0 separately. In
particular O is a collection of b' arbitrary residue tables,
not a tiny vector applied to a hidden reader. All five-state
programs are deterministic postprocessing. Read the interval
(Z/4,3Z/4) in the standard lift of the entry of

    L Y^tr - C O - V K
       = S H Y^tr + rho Y^tr - F R - V N0                     (166.4)

at the desired row and address. The cancellation uses exactly
the same A and R in the two products. In Real, (165.1)
gives the desired bit multiplied by Z/2 plus an error from
one product times S; in Sim use the sum over all other
products with the opposite sign at i. A bound on the total
absolute error in a lift is

    S (T+1) d1 B^2 + w q^5 + b' B (J + q Jhi) + a Jn < Z/8

eventually, on every tape, since log2(T d1 w)=O(n). This also
gives the simulator read for an arbitrary supplied answer.
There is no requirement on reads during a comparison. Even
the artificial j=1 version in (166.1) adds at most S J to
this bound since S q=Z.

The second part of R is important. Using just the small
part would require Y v* = E* over the **integers**, not a
congruence. Using just a wide ordinary integer box would
not give a small lift of S R. The split allows one to absorb
the two kinds of translations at very different scales.

## 3. Exact change of variables

Install the helper track before the middle change, and erase
the unused real track after it, exactly as in Q165. The added
matrices are independent of all track coins. The accessible Y,
H and ordinary data suffice for (166.3) at both changes, so
the total outside cost is still 4 Ebox(m W d1,B).

In the middle all tracks are genuine. Use (166.1) once going
from j=0 to j=1, constructing (166.3) by postprocessing and
keeping the supplied joint input context. This needs just
V,R,C,D0 from that comparison, not A or F. The other end
will return to j=0 by the reverse use of (166.1). Between
these two uses, generate the j=1 law directly. It is legitimate
to know all its independent coins at this step.

Let v be a centered lift of v* mod q. Define c in integers by

    Y v = E* + q c,     ||c||_infty <= w q + 1.

This bound follows entrywise by summing w products of size
at most q^2; the small remainder is eventually <q. Let
D=unit_1 v^tr of size b' by w. Change H to H'=H+unit_i v^tr.
After multiplication by S modulo Z this is (165.2). In the j=1 law
couple by the following reindexing, writing R=Rlo+q Rhi:

    X' = X + D,                       P' = P - A D,
    Rlo' = Rlo - unit_1 (E*)^tr,      Rhi' = Rhi - unit_1 c^tr,
    rho' = rho - F D.

All other coins stay put. Consequently R'=R-D Y^tr, so O
is unchanged, and the changes of P Y^tr and A R in K
cancel. In L the net difference is

    -V A D + C D + S unit_i v^tr - F D = 0

because C=V A+F-S unit_i unit_1^tr. This gives literal
equality of **all** public fields under the translated coins.
Neither R nor D0 is left in the publication. Given the tracks
and A,F, the two uniform matrices remain independent uniform;
the other three boxes have a product-translation cost at most

    tau = M 2^(3 n^2)/J + M (w q+1)/Jhi + T w B q/q^4.       (166.5)

Only the first row of each part of R changes. The norm on
the translation of rho uses the first column of F. The bound
is negligible in N. The argument does not condition box
samples or the ordinary matrix experiment on a favorable event.

The entire designated-slot Boolean comparison is thus at most

    4 Ebox(m W d1,B) + 2 beta + tau.                          (166.6)

In particular this reduction **does not** need public small
directions containing the integer product error, even in the
middle proof. The two sides of the residual product need not
be published. In fact (166.3)-(166.6) use only the displayed
small congruence, not the factorization itself. This is a
different target from (164.5); neither is taken as given.

## 4. Honest costs and the entire-word target

Here (166.1) is only a way of organizing a hybrid. The honest
algorithms draw their own fair coins at j=0 and form (166.3).
There is no oracle in either algorithm. Inactive erasure does
not call a constructor that needs its secret or its errors.
All matrix multiplications, including the dense X Y^tr and
P Y^tr, are polynomial time in N. Use public widths, bounded
fair-bit draws and fixed ties/off-input defaults. O and K
are actual public controls: a+b'=poly(n) length-M tables
of poly(n)-bit entries shared over T slots. No copy of D0 or
an unmasked R is needed in the reader.

At an address compute the three totals in (166.4) separately.
The O and K terms use only poly(n) group options: multiply each
selected table entry by the corresponding row coefficient, sum
by parallel binary arithmetic and use the fixed five-state
translation. Each bit operation above these poly(n) lookups
has depth O(log n) after parallel bit products, triple sums
and a parallel carry finish. Sums are on canonical residues
with guard bits and then truncation. No address-indexed branch
depends on a hidden coin. In L Y^tr the T+1 short tracks use
O(T poly(n)) terms, entirely selected by the two public
(tile,axis) scans, at the Q164 Section 5 price. The 2k_b global
columns of the original D take their distinct sum with
k_b^(23/5)<=2^(23 ceil(h/2)/30); handle U separately. No high
division is necessary in this version. All per-row constants,
after literal replication, fit the same schedule. This costs
poly(n) M/T global options and poly(n) T^2 subbank options at
r=T^3. There is only one R and one K bank **per group** in
the sampling computation, and only the latter and the masked
O in the publication.

Consequently, a proof of (166.2) with the previously allowed
inputs would give the Q165 one-row change below 1/(16 C0)
eventually by (166.5)-(166.6). The signed amplification,
array, frame, routing and shuffle steps of Q164 remain separate
dependencies, not new conclusions of this computation. In
particular do not telescope a constant leaf error directly
over all calls. Subject to those steps the scalar length is
<=2^(h-floor(ceil(h/2)/65536)+o(n)), the same conditional
xi=1/(4*65536), eps=xi/[144(8+xi)]. The target remains:
for every fixed polynomial n-wire positive NOT/CNOT/Toffoli
source bound (distinct wires, rightmost gate first), bounded
poly(N) generation, exact same permutation on all tapes, same
wires and fixed length Theta(N^(1-eps)), nonuniform poly(N)
complete-word tests given both equivalent inputs even at
unequal lengths, poly(N) fresh calls, gap negligible in N.
The generation and comparison in this note are at the group
level. No whole-word claim without the missing proof.

## 5. Two elementary simplifications

The cost calculation uses only that a and b' are polynomial in
n. The two distributions of V and the unshifted rows of R
need not be the same as those in Section 1. In particular R
rows other than the first can be iid **binary**. Only the
first row needs to absorb E* and c. One may also enlarge F
or N0 as long as (166.4) has the required bound and (166.5)
is adjusted: the third term uses just the first column of
F, and the second uses just the first row of Rhi. There is
no claim that smaller dimensions or a different law improve
the comparison gap. A quantitative proof for any honest law
with the same prices, translations and utility would do.

There is one useful interchange of experiments requiring no
security input. For fully independent uniform A, and fixed
V,R, the unshifted pair (C,D0) is uniform translation by the
image of the linear map

    A |-> (V A,A R).

The error law (F,-N0) is added independently afterwards.
Hence any fixed extra translation of the form (V L,L R)
does not change the law, by A -> A+L. This is also true
for L drawn using V,R and independent auxiliary coins, not
depending on A. It explains why just obtaining the correct
left offset is insufficient: the accompanying right change
must also be accounted for. The requested reduction must
include both outputs on their joint law. The goal here is
only constructive use of ordinary inputs, not an assessment
of any assumption.

[Internal review](constructive-resume/cross-forward.md)
Section 1 checks Sections 1-3. [Finite counts](
cross-masks-results.json) cover the forward coupling on
individual components and lifts, not either input comparison.
