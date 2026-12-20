# Simultaneous affine releases and a two-axis batch reduction

2026-12-20. **Keep, partial.** Independent author calculation under
[December B](../plan.md). The first construction is a short joint
issuer with a full statistical comparison for a class of **batch**
changes. A different reindexing puts the actual [Q17](../rectangle.md)
slot into a useful form for this issuer. It uses both axes at once,
without going through individual [Q18](../plain-linear.md) counters
or [Q20](../binary-phase.md) bit calls. One common carry-table
obligation remains open. No new assumption is made.

Use Q17 parameters throughout: N=2^n, l=n^2, C=2^(n^4), q=2 C^2,
Delta=C^2, m=2 floor(ceil(h/2)/(2^21(d+1))) with n/4<=h<=n and
fixed d, L=2^(m/2), D=2^floor(m/1024), p=D+1, B=L^2, Rj=2^((2j+1)l).
All matrix equalities are mod q, with signed lifts for size bounds.
A box of width F is uniform on the integers in [-F/2,F/2).
Use the large branch with all divisibilities and inequalities below;
the existing finite exception convention is unchanged.

## 1. An actual batched Plain issuer

Let Z=[A | y] be the Q18 public matrix, and let K have L columns
(u_j,a_j), with a_j a bit. The task is all of Z K. Fix a common
r by L integer table H, r<=L^(1/256), entries bounded by
2^floor(l/8). It can depend on common data; it must be identical
in the two compared experiments. Sample an independent uniform
p by r matrix M, and independent L by r box entries E of width
F=C 2^floor(15l/2). Issue only

    K0=K-M H,              P=Z M+E.                               (B1)

Return Z K0+P H. This is Z K+E H, within Q18's J'=C 2^(8l)
at every address on every tape, since r F 2^floor(l/8)/2 < J'.
No distributional hypothesis on the input keys is needed.

**Proved comparison.** On Q18 programming Z v=e*, v=(-theta*,1),
let K'=K+v c H with a signed integer row c of length r,
|c_i|<=2^floor(l/8), and valid endpoint bits. Keep Z, v, e*,
both keys and H in the context. Reindex M'=M+v c. The K0 field
is fixed, and translating E by -e* c would also keep P fixed.
By overlap of integer intervals and a union bound the statistical
distance of the entire release is at most

    L r J 2^floor(l/8)/F,             J=C 2^(7l),                  (B2)

negligible in N. This is conditional on the common data; neither
c nor the other key is required at issuance. Works also in reverse,
for arbitrary dense simultaneous activations in this class and for
fresh batches with the usual sum of losses. For example take H the
indicators of a partition into r blocks. One can flip all-zero to
all-one controls on any blocks, in both directions on different
blocks, while translating every affected key. The group need not
be a singleton. This result is **not** (18.2) for independent
changes at arbitrary single calls.

The printed cost on the two local L-axes is poly(n) L^(3/2):
per summand each operand is a lookup on just one axis. A dot
product with r or p terms, including multiplication, uses depth
<=64 log2(r+p+2)+O(log n) over those lookups by the Q10
carry-save bound; 4^depth <=poly(n) L^(1/2). Each lookup uses
poly(n) L instructions, including its address predicates. The
same bound works when H is supplied explicitly. This is a joint
price, not a length-L table per call in disguise.

## 2. A change to the actual rectangular shifts

Use Q17's public V,W^T of shape L by p, programmed in the proof
at s,t with

    Vv=C p_s+e,             wW=C p_t^T+f,

where p_s,p_t are unit columns, v a column, w a row, and e,f
have R0-box entries. Denote by T_j,U_j the two rank-coordinate
masks, with j indexing the Q9 rank coordinates (count r0).
The following change needs **no new public field**. In the proof
of a one-row change, for an integer coefficient difference delta_j
use instead of (17.6)

    T'_j = T_j - delta_j v w W,        U'_j=U_j,
    F'_j = F_j + delta_j [(Vv)(wW)-Delta p_s p_t^T].              (B3)

This fixes each Y_j in (17.4). The bracket is
C p_s f + C e p_t^T + e f, of entrywise size <=2 C R0
eventually. T_j stays uniform by translation. The final refresh
of all F_j therefore costs at most 2 r0 L^2 R0/R1, negligible
even charging every entry. This replaces the old sparse refresh
bound. The outside public-matrix changes and the actual issuance
of these tables are unmodified. Keep F'_j translated until the
column comparisons are complete, just as in Q17.

The slot insertion now has T'=T+sigma v w W, U'=U, sigma=+1
or -1. This is the correct new share translation because the
aggregate moves by the integer coefficient sum times -v w W.
The same insertion/deletion rule on unused slots and the same
share-fiber bijection apply. In particular the other slots can
still be held fixed on each step. No claim that positive and
negative insertions are interchangeable is needed.

Write Q17's zero-slot coins as x,y,M0,d,g (d here is the slot
column, not the fixed locality) and its released vectors as r,h:

    r=Vx+d,                     h=yW+g,
    X=T-x h+M0 W,              Z=U-r y+V(x y-M0).

Use the same code for a marked slot, with C p_s and C p_t^T
added to r and h as in Q17. Couple the marked coins as

    x'=x-v,       y'=y-w,       M0'=M0-v(y-w),
    d'=d+e,       g'=g+f.

This keeps r,h fixed. Direct subtraction now gives

    X'-X = v g + (1+sigma) v w W,        Z'-Z = d w.              (B4)

Indeed subtracting the first formula gives
v [sigma wW+h-(y-w)W], and the second gives (r-Vx)w.
Both dense multipliers g and d are now the **unmarked** small
offsets, even for the first axis; neither contains the additional
programming error f or e. What remains for positive insertion is
a single even matrix term, independent of all the slot coins.
This rearrangement is useful because r-Vx and h-yW have *given*
small lifts on the unmarked side. As in Q17, refresh the d,g boxes
at cost <=2 L R0/R1 after comparison, recomputing the output.

## 3. Simultaneous issuer and its exact sufficient conditions

Choose common tables H of shape r1 by L and G of shape L by r2,
where r1,r2<=L^(1/256), with signed entries <=2^(16l) in absolute
value. Use a total bounded poly(N) rule from V,W, **only the low
8l bits of r,h**, and fresh common coins. No dependence on the
placement or private coefficients. Draw independent box matrices
E1,E2 of shapes L by r1 and r2 by L, width F0=C 2^(32l).
Define the common linear map on four coefficient arrays

    Phi(X,Z,P,Q)=V X + Z W + P H + G Q.                            (B5)

Release r,h, the common tables and

    (X0,Z0,P0,Q0)=(X,Z,E1,E2)+uniform element of ker Phi.          (B6)

All four arrays are masked **together**. Each slot uses fresh
independent tapes. The kernel is of a public homogeneous linear
map only. To sample it over the power-of-two ring, choose a nonzero
entry of least 2-adic valuation, permute it into a pivot, scale by
an odd unit to make the pivot a power of two, then clear the rest
of its column and row by additions since it divides every entry.
Recurse on the remaining submatrix. For a pivot 2^j take a uniform
multiple of q/2^j in that variable; take independent uniform free
variables and undo the variable changes. This includes a zero
matrix or a trivial kernel. Generation and elimination are bounded
poly(N); no solution of an inhomogeneous system is requested.

The reader adds Phi(X0,Z0,P0,Q0)+r h. This is the Q17 answer
plus E1 H+G E2. Each added error is <=C 2^(49l) eventually.
The Q17 final bound can be replaced by

    r0 C R1 + n^2 ( 2 C 2^(49l) + 2 C R1 + R1^2 ) < q/4

eventually, since log r0=O(n) at the Q9 parameters. There is no
union over entries in the deterministic error estimate.

**Sufficient batch condition (not established generally).** On
the unmarked draw in (B4), require except with negligible probability

    g = c H,               d = G b,                                (B7)

for some signed integer row c and column b with magnitudes
<=2^(8l). Only existence in the coupling is needed. The issuer
does not compute c or b and does not ask for any representation
of a private key. A direct sufficient identity using supplied
operands is given in Section 4 with one carry term left.

**Conditional comparison, both signs.** Let nu bound failure of
(B7), on the programmed unmarked draw uniformly in the chosen
point. Consider a second *unmarked* draw in the proof, with coins

    x-v, y-w, d+e, g+f

instead of x,y,d,g. This changes their law by at most
2 L R0/R1: conditional on the programmed axes and witnesses, the
first two translations preserve uniformity and the box shifts
give the latter cost. Its unmarked vectors are r-C p_s and
h-C p_t^T. Since 2^(8l) divides C, the common rule with the same
coins gives **exactly the same G,H** as before. Thus except with
probability <=2 nu+2 L R0/R1 both (B7) and the corresponding
identities for g+f,d+e hold on these same tables. Subtracting
the identities gives, only for use in the coupling,

    f=c_f H,       e=G b_e,       |c_f|,|b_e|<=2^(8l+1).

No separate table property on a marked law is needed.

Put lambda=1+sigma in {0,2}. By (B4) the unmasked change in
V X+Z W is (Vv)g+d(wW)+lambda (Vv)(wW). Since lambda Delta=0
in the ring, the last summand is precisely
lambda [ C p_s f + e(wW) ]. Therefore the total change equals

    D1 H + G D2,    D1=(Vv)c + lambda C p_s c_f,
                    D2=(b+lambda b_e)(wW).                         (B8)

In particular there is no separate positive-sign comparison. Keep
the image in (B5) unchanged by translating E1,E2 by -D1,-D2.
Each translating entry has magnitude <=12 C 2^(8l) by the signed
lifts of Vv and wW. Translation costs at most

    L (r1+r2) 12 C 2^(8l) / F0.                                   (B9)

The two unmasked tuples now have exactly the same Phi image.
Translate the uniform kernel masks by the difference of these
tuples to couple **all four published arrays** identically.
The comparison is statistical and these choices of coefficients
are only in the proof. A fixed deterministic choice given the
two draws before E1,E2 suffices for the interval bound. There is
no tape dependent on a computed decomposition at issuance.

Refresh the actual d,g boxes as in Q17, recomputing the output
at a further 2 L R0/R1 cost. Thus per insertion or its inverse
charge at most 2 nu + 4 L R0/R1 + (B9). The other shares are
filled with the Q17 aggregate minus this share, using the
unmodified conditional uniform law. Other slots, Y tables and
untouched buckets can be coupled identically. The same polynomial
multiplicities of rank, columns, buckets and fresh comparisons as
Q17 apply, replacing its rank refresh by the bound following (B3).
Only the ordinary outside changes of public matrices would invoke
the surrounding premises; these need no programmed witnesses.

**Price.** All released entries are vectors or thin
tables on a single local axis, even the new masks. For each
fixed slot use row or column lookups on (bucket, Q9 column,
one local index). No full L by L error table is printed per
column. The total (B6) contribution is at most

    poly(n) ((I/B) M_outer L + I) L^(1/2),

by the same dot-product and fixed group expansion as (B1),
where I and M_outer are Q17's full row and column counts.
This includes all residue bits and selectors. All arithmetic
is on known inputs and bounded; the public list on any tape
uses the prescribed five-cycle or identity on all five states,
rightmost acting first. The ordinary endpoint still uses verification
and fallback as in Q17. No claim of independent accuracy of
different slot addresses is made.

## 4. A concrete public basis: the remaining integers are carries

Here is an unconditional part of (B7) for **the actual offsets**.
Put U=2^(8l). For a residue let [.]_U be its least nonnegative
residue mod U. Build H_low from [h]_U and all

    [2^i W_j]_U,     1<=j<=p,    0<=i<8l

where W_j is row j. Use G_low from [r]_U and shifted V columns
in exactly the transposed convention. Each has t=1+8l p
directions, well below L^(1/256). These are common tables and
can be computed directly by truncation. For the unmarked draw
the supplied low binary digits of y give a row c0: first entry
one, then the negatives of those digits. The low digits of x
give b0 by transposition. Since U divides q, exactly

    c0 H_low = g + U k,       G_low b0 = d + U j,                  (B10)

now as signed **integer** equalities. Here k,j are componentwise
nearest integers to (c0 H_low)/U and (G_low b0)/U respectively.
Indeed |g|,|d|<=R1/2<U/2, hence there are no ties. Each carry
has magnitude <=t+1 and the fractional distance to an integer
in either product is <=2^(-5l-1). This works also at negative
offsets and across the mod-q cut.

Thus on negative insertion (B8) with just the low blocks and
c0,b0 already absorbs the whole low window. Its uncanceled
image change is exactly

    -U (Vv) k - U j (wW).

This does not permit treating a carry as zero. For example one
nonzero coefficient equal to one, W entry 1 and g=-2 give
h=-1 and [h]_U-[1]_U=U-2. The carry is one even though the
offset is tiny. At zero carries the release works without an
extra block. More generally, suppose common bounded tables H1,G1
of remaining allowed widths and entries <=2^(8l) in magnitude
admit integer combinations k=c1 H1 and j=G1 b1 with coefficients
of magnitude <=2^(8l) on the required draws. Then append U H1
and U G1 to the low tables and use the existential translations
(c0,-c1) and (b0,-b1). This proves (B7) with the stated prices.
For instance fixed public classes on which the carries are
constant need just their class indicators and the bounded class
values. No such restriction on the carries is supplied by Q17.

The substantive open step for this batching method is an explicit
common low-bit small-table identity for those carries (or a way
to absorb the displayed residual directly). The carry task concerns jointly rounding
short products already specified on the unmarked input, not
finding any private operand. Neither a low-dimensional real
approximation in (B10) nor a single successful sign proves full
privacy. This is not a solution of unrestricted Plain or Q20.
