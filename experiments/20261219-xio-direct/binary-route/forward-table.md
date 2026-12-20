# Ordinary response switch before a public column table

20 December 2026. [Checkpoint](forward-table-checkpoint.md),
[Q100](../small-bank.md), [Q101](../direct-small.md),
[Q99](../slot-batching.md), [Q29](../shift-bit.md).
December B, N=2^n, rightmost first. **Partial, keep the forward
simulation.** No new premise. The original small-bank comparisons
are neither used nor bounded.

The change from the checkpoint is to use independent **fair bits**
as the logical row coefficients. They need no box smudging. The
actual one-unit operation is now on a uniform column x, *before*
forming its short numerical table A x + E. The entire change by
u times the raw error and carry is implemented by reindexing x
and translating fresh E, including on the marked row. The left
switch on these records is an ordinary comparison, without a
joint column input. What remains is a printing step on known
plain binary sums. A literal implementation gives both full
comparisons and exact reading but misses the length target.

## 1. The printing interface and result

Use Q100's raw (100.7) and conventions, I,J,N,h,d,ell,
p=2^ell, Q=p^4, M=p^3, D=p^2, B=2^(n^2), F=p^(7/2),
k=(d+1)4 ell, r=d ell. Put

    m=65536 k log2 Q,     t0=n^2,
    b=ceil(log2(128 t0)),   P=least power of two >=1024 J (m+1) 2^b.

Eventually P divides Q. The following finite calculation uses
*given* binary rows R_i of length m, given m by J residues Y
modulo P and given column offsets d_j modulo P. Print b whole
five-state bit products for

    top_b( R_i Y_j + d_j mod P )                               (1)

at (i,j). All tapes must compute these bits. Allow fresh coins
and bounded poly(N) generation. The proof uses a comparison of
the whole output at **one row change** R_a to R'_a, only with:

* all of R,R',Y and the offsets supplied for the comparison;
* an optional supplied common binary m by k matrix A with
  R_a A=R'_a A over the integers;
* the two sums before adding d_j differing by <=m+1 in
  circular P-units at every column, and all b-bit outputs
  agreeing exactly. All other rows are unchanged.

The issuer may also read A. It gets neither opening data of a
primitive nor an alternative row. Write beta for the **actual**
worst-case Boolean gap of the procedure on these pairs, at the
enlargements used below. A deterministic table-only function
of the output array is one implementation with beta=0.

**Proved implication.** For any such implementation (including
the literal one), the following scalar generation is all-tape
exact. If beta<=1/4 at each enlarged poly(N) size, the scalar
gap is negligible in N under only Q29's raw terms and the ordinary
selector term of Q90 at m samples. For total printing length L
the price is

    2^o(n) [ I+J+L ].                                           (2)

Thus a fixed positive scalar saving in L would suffice. The
construction does not supply that saving. A second version in
Section 5 accepts a gap near one for a batch of strip programs.

Compared with Q29 this is a restricted *pair condition*, not
a restriction on the input class of the scalar compiler. The
near equality is to O(poly(n)) **least** units of a modulus
with log2 J+O(log n) bits. The extra output bits are important:
we use them in one numerical sum rather than voting and
conditioning on the answers of other calls.

## 2. Honest publication

Make t0 independent banks. In the honest bank draw an iid bit
matrix A of size m by k. Draw R of size I by m with zero first
column, all other entries iid bits, and put Z=R A. Draw
independent uniform k-columns x_j over Q and fresh independent
F-box m-columns E_j. Form

    Y^0_j=A x_j+E_j mod Q,         Y_j=floor(P Y^0_j/Q)

using standard lifts componentwise. Draw independent uniform
P-residues d_j. Run (1) on this R,A,Y,d. Retain the block

    (Z, x, A, Y, d, printed products).                           (3)

This is an intermediate proof record. R and E are not fields.
The eventual reader needs neither A nor Y except as part of the
printing convention. In particular there is **no** standalone
publication of x in the scalar program.

Use the common unencoded raw record with public T,Araw and
binary X as in (100.7). Independently of the banks draw D0
of shape I by r with D-box entries and for each bank a uniform
k by r matrix S_l over Q. Use only these additional arrays:

    R0=M X + D0 - sum_l Z_l S_l,
    C_l=S_l Araw - x_l.

The final program uses the raw record, R0 and for each bank
Z_l, C_l, d_l and the products of (1). For their returned
integer y in [0,2^b), put

    est_l=(Q/2^b) y - (Q/P) d_l(j).

Use [Q/4,3Q/4) on the standard residue of

    M T - R0 Araw - sum_l ( Z_l C_l + est_l ).                  (4)

All such expressions are read at the requested entry. Each
est_l differs from (Z_l x_l) there by a lift of size at most

    m F + m Q/P + Q/2^b.

Indeed R is binary, so no inverse or large coefficient occurs
in either rounding error. The common S terms cancel, leaving
total error from the bit center at most

    M B^2 + r D p + t0 (m F + m Q/P + Q/2^b) < Q/4

eventually. The proof covers *every* tape, arbitrary boundaries,
and any binary R used in the proof. Only the honest issuer
is compiled.

## 3. Forward comparison of complete blocks

For logical row a change just R[a,1] from zero to one in the
sampling rule, still using independent bits elsewhere. Denote
the two unmarked-input block laws by U and V0. Couple their
row-a draws as follows, **only for analyzing expectations**.
At fixed A let P_A be the law of the fair sum of its final
m-1 rows. Since the m rows are iid and exchangeable, Q100
(100.2), applied to sums in (Z/Q)^k, gives

    E_A TV(P_A,P_A+A_1) <= sqrt(2 ln(2) k log2(Q)/m) < 1/128.

Take a maximal coupling of the sums, then their corresponding
conditional row patterns. No such coupling is sampled by the
issuer or the ordinary reduction. With failure at most 1/128
the two rows satisfy R_a A=R'_a A, also over the integers
since m<Q. Use the same other rows, x,E and offsets. On
equality the signed row difference h has h A=0. Consequently

    |h Y_j|_P <= m + m F P/Q <= m+1,                            (5)

by taking the difference before flooring; discarded wraps
are multiples of P. Thus all of (1) agree, except with
probability <=J 2^b(m+1)/P<=1/1024 over the column offsets:
crossing a bin boundary costs at most the shift in integer
units per boundary. There is only one changing row.

For fixed successful data, Z,x,A,Y,d are identical in (3).
Every use of the printer output can be simulated with fixed
side information, including both given rows. Averaging this
pointwise comparison gives

    gap(U,V0) <= beta + 1/128 + 1/1024.                          (6)

In particular (6) charges the complete printed product, not
just its evaluation. It does not give out R as an extra field
in (3). No pointwise comparison on a conditioned LWE input
is needed here: A is simply independent fair bits.

Now change A, using the ordinary Q90 selector with m rows.
Generate A_i as the bits of (a_i,a_i t+eta_i-M 1[i=1]),
where t is a uniform d-column and eta the B-box errors. Call
the resulting block law V1. This entire change costs at most
b_sel(m): subtract the public offset from the supplied
responses, take bits and perform the rest of (3) directly
with fresh coins including x,E. The uniform branch gives V0.
No extra column field depending on t is supplied or computed.
Thus the right side of (6) plus b_sel(m) bounds gap(U,V1).

## 4. The useful unit change at fixed prefix

Fix one bank drawn from V1 and average over its fresh x,E,
offsets and printing coins. More precisely fix only the
selector-generating tape and R of this bank, all other
blocks (3) arbitrarily, and draw the raw and attachment coins
as in Section 2. The latent selector satisfies

    A u=M e_1-eta,   Z u=M e_a-R eta,     |R eta|<=m B,

where u is Q90's gadget column. In this calculation one uses
the actual joint generator, not the ordinary comparison with
auxiliary secret data.

Consider a spelling change of raw row a. At each genuine
endpoint write

    Ystar_j=T_a(j)-(p/2) truth_a(j),
    delta_j=Ystar_j-X_a Araw_j=error_j+p carry_j,
    |error_j|<=B^2,        |carry_j|<=r+3.

Do the following two uniform translations in the chosen bank:

    S=S_*+u X_a,                 x'_j=x_j+u delta_j.

Conditional on the raw tape and the fixed data the new S_*
and x' are independent uniform. The corresponding terms in
the issued fields become

    C_j=S_* Araw_j + u Ystar_j - x'_j,
    M X - Z S = M (X-e_a X_a) - Z S_* + (R eta) X_a.

Remove the last summand by translating D0 at cost
I r m B/D. For the input to the printer the only change
still needed is

    A x_j+E_j = A x'_j + E_j - (M e_1-eta) delta_j.

Since M p=Q, the displacement in **each** coordinate has
a lift bounded by W=M B^2 + B(B^2+p(r+3)). Translate the
fresh boxes before doing any truncation or printing, at cost
m J W/F. This includes the distinguished position and every
use of the printed record. In particular no correctness or
stability property of the printer was used for this change.
It would not suffice to condition on x or give out the old x
outside C. This is why the conditional-mean formulation matters.

At this point no selected X_a remains. Run the unencoded
comparison (29.3), generating the other rows on the supplied
public matrices, computing Ystar from the common truth row and
P on both sides, and keeping all numerical postprocessing total
on intermediate raw inputs. Reverse the translations on the
other endpoint. The absolute signed-mean cost is

    alpha = b_raw + 2 ( I r m B/D + m J W/F ).                 (7)

This is negligible in N under the ordinary raw terms. For
this step alone the printer can be *any* bounded function of
its indicated inputs. Its row-change requirement is used
only in (6). The unit comparison therefore no longer asks
for an auxiliary property of a publisher on x and x+u.

## 5. From a weak row comparison to the scalar gap

For the single-print case use the prefix argument of Q99
with a mean bound. Let g be the signed acceptance difference
as a map of t0 blocks (3), averaging over the two scalar
postprocessings with fresh raw and attachment coins. Let
g_j be its mean for a prefix followed by an independent U
suffix and M_j the maximum absolute value over prefixes.
These are bounded by one. For each fixed prefix of length
j-1, the V1 expectation of g_j is at most alpha in absolute
value by (7). The input (3) includes x for this argument,
but the two scalar postprocessings use x only via C.

For any inverse power z=N^(-c), if M_(j-1)>max(z,3 M_j/4)
choose a maximizing prefix and sign. The normalized signed
score s g_j/M_j lies in [-1,1]. Its mean gap between U and
V1 exceeds 3/4-alpha/z. The corresponding acceptance gap
after mapping to [0,1] exceeds 3/8-alpha/(2z). It is enough
to approximate this map to mean absolute error 1/64 on each
law. Indeed (6) plus b_sel(m) is then strictly too small
when beta<=1/4. Use dyadic nonuniform advice for M_j within
z/1024, average O(2^24/z^2) independent bounded forward
trials at the fixed prefix to estimate g_j, normalize and
clip, and use a sufficiently fine dyadic acceptance coin.
The expected absolute sampling error before normalization
is <=z/4096 using 2^24/z^2 trials. These are polynomial sizes
in N for each c; independent coins can be fixed for a signed
expectation gap. No maximization is an issuer operation.

Thus |g_0|<=max(z,(3/4)^t0) eventually for every c, and
the I changes and polynomially many fresh calls preserve
negligibility. Only the ordinary terms already named and
the actual comparison bound for a constructed printer enter
this implication.

**Batched alternative.** Split J into s=2^ceil(log2(n^2))
strips, using the independent real-strip convention of Q99
Section 2 (including separate raw records). In the extension
used by the proof generate one A,R but fresh x,E,d and
independent printers on the strips. The change (6) now needs
the comparison for the **joint** strip outputs at the same
single row change, not separate marginal bounds; the cost
for disagreement still sums over just J columns. The
ordinary comparison is on A once. Under V1, given the latent
selector tape and R, these views are independent, and (7)
holds for each using J/s. Q99 (99.1)-(99.3) applies with
no bad labels, e.g. lambda=1/16, using 16 n^2 banks instead
of n^2 (enlarge the constant in b accordingly). Even a
joint printer gap <=7/8 suffices, since 7/8+1/128+1/1024
plus the negligible ordinary term is below 1-1/16. This
alternative is not used for the single-print implication.

## 6. Price and boundary

Only the programs of (1) incur an unknown price. All other
printed fields cost (I+J) 2^o(n) bits, and the complete (3)
except the printer is also this short. The per-address
lookups have price (I+J) poly(n); treat the printer's whole
bit products as input subprograms. Multiplication and
carry-save summation take O(log^2 n) depth above lookups,
besides the o(n) raw reading. Unfolding and the whole-product
rules give (2), also with polynomially many strips, provided
each strip meets the same length budget. Use fixed padding,
rightmost-first whole products and the finite convention of
Q90. Generation and exhaustive evaluation are poly(N).

The literal table of (1) gives beta=0, including in the
joint version. It supplies a complete ordinary forward proof
but takes I J b bits before five-state conversion. Conversely
the direct arithmetic circuit on the given R,Y prints short
programs with the right answers; (6) needs the additional
row comparison. No general short compared printer is proved.
The first open step is therefore on **given binary sums**
with the low-unit promise of Section 1. This is not an
assumption about any primitive and does not settle December B.
