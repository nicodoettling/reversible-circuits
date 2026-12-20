# Q104. One bit of compression in place of a comparison guarantee

20 December 2026. **Author proof of a quantitative transfer;
the required compressor is not constructed.** [December B](plan.md),
[forward table](binary-route/forward-table.md), [Q103](
one-bit-print.md). This is an alternative scalar issuer for the
unrestricted raw formulas. Its new construction task has **no
indistinguishability requirement**, no given neighboring row and
no special distribution on the binary matrix in its success test.

Give a compressor a uniform m-bit row, an independent fair bit
matrix A, and a public table of low-precision readings. Ask it
to save one bit on the row, while still giving its integer sum
against A and approximate answers on all the columns. The
decoder may read the same public table. No observer has to be
fooled by the compressor. Indeed a successful code might reveal
nearly every input bit. In the proof any equal-code pair can
make a unit contribution to a fresh random sum. Many independent
such contributions hide an extra unit in **one ordinary integer
counter per row**. A separate ordinary selector change turns
that unit into exactly the change required in the spelling proof.

## 1. Precise sufficient problem

Use [Q103](one-bit-print.md) with the balanced address split:
N=2^n, n/4<=h<=n-3, I=2^floor(h/2), J=2^ceil(h/2),
ell=2 ceil(n^4/2), p=2^ell, Q=p^4, M=p^3, D=p^2,
B=2^(n^2), d=n^C sufficiently large as in Q29,
k=(d+1)4 ell, r=d ell. Reset m to any fixed polynomial
in n with m>=2. Fix an integer c>=1. Define

    t0=n^2, T=least power of two >= 1+ceil(log2 m),
    s=2^20 T n^c,  l=ceil(log2(s m+2)),
    V=least power of two >= 4096 t0 (s+1)(m+l),
    L=Q/V,         eps=1/(2048 t0 (s+1)).                         (104.1)

These are polynomial in n except the original high-precision
moduli and L; V divides Q eventually. A sample consists of:

* A an m by k matrix of iid fair bits, x independent uniform
  k by J modulo Q. Take the public table Y of m by J residues
  modulo V by independently rounding each coordinate of A x
  as in Q103 with step L: add a fresh integer uniform on
  [0,L), reduce modulo Q and divide by L rounding down.
* An independent uniform m-bit row b. The compressor receives
  **only A,Y,b**, not x. It returns a code of m-a bits, for
  some fixed public saving 1<=a<=m. Its decoder sees A,Y
  and this code, not b. Independent compressor coins are
  allowed. The decoder must be deterministic given the
  indicated data and any fixed public preprocessing on A,Y.

Success means that the decoded k-row is **exactly** b A over
the integers, and the decoded V-residues d_j for every j obey

    |d_j - b Y_j|_V <= eps V.                                    (104.2)

The bars are circular distance. Test all these equalities and
inequalities in generation, never on a hidden value. Require
only that on the stated distribution the success probability be

    rho >= 2^(-a) + n^(-c).                                      (104.3)

In particular **one bit** with success probability at least
1/2+n^(-c) suffices. When a is larger the required probability
can be inverse polynomial in n. A code can include b A as
part of its bits, but all such private fields count. There
is no requirement on what an incorrect code decodes to.
Fallback on a failed check prints a flag and the original b;
on success print the other flag and the code, padded with
fixed zeros. It is the number of possible successful messages,
not the padded length or an expected saving in storage, that
is used below.

Take bounded poly(N) generation, including public preprocessing,
verification and all fallback branches. For a concrete sufficient
price take per-row code and public data lookups followed by a
fixed uniform fan-in-two Boolean decoder of depth o(n), with
the public table addressing the current j and total independent
public tables of (I+J)2^o(n) bits per block, accessible by
fixed row or column scans. In particular A and Y themselves
suffice for the access format. Do not separately output private
compressor tapes or input-dependent advice. Shorter prices are
allowed; the important bound is on the compiled product.
No assumption about the existence of this algorithm is made.

**Conclusion of the transfer.** Such a compressor, with the
ordinary Q29 and Q90 inputs at the specified enlarged sizes,
would give the general scalar comparison with all-tape exact
reading and 2^(h/2+o(n)) five-state letters. The proof uses
a statistical overlap only for a counter in the honest-input
experiment, before introducing the ordinary selector. No
overlap in the final circuit law is presumed.

## 2. A counting lemma with side information

For one block, besides the above data, choose a length-m
column w of bits independently: choose t uniformly from
0,...,T-1 and give each coordinate an independent one with
probability 2^(-t). This takes bounded fair bits, including
the case t=0. Never use w in generating a code.

At fixed A,x,Y and fixed compressor tape partition the
**successful** b's by identical code and pair them disjointly
inside each class, discarding at most one b per class. This
is a counting argument, not an algorithm used by the issuer
or any comparison. The fraction of the full cube paired is
at least the conditional success fraction minus 2^(-a).
Within each pair both b A and every public output of the
decoder agree. For any distinct pair b,b' with Hamming
distance h0 choose t=ceil(log2 h0). At this t, w hits
exactly one differing position with probability

    h0 2^(-t) (1-2^(-t))^(h0-1) >= 1/8,

using the deterministic case h0=1 separately and
(1-1/h0)^(h0-1)>=1/4 otherwise. On such a hit the two
integers b w,b' w differ by one, of either sign. Averaging
over t and all data, a uniform row belongs to such a good
pair with probability at least

    (rho-2^(-a))/(8 T) >= 1/(8 T n^c).                            (104.4)

This is valid even for a code and a partition very sensitive
to the public table. No need to compute another representative
of a class.

For one fixed logical row use s independent such blocks.
The expected count of good pairs containing that row's
respective inputs is mu>=2^17, with variance <=mu. Except
with probability <=4/mu at least mu/2 blocks are good.
Condition on the A,x,Y, code tapes and w's (not the target
counter or anything downstream of it), the full data
of all other logical rows, and in the target row on the
unordered good pairs or the actual inputs at other positions.
Inside each good pair the unreported choice of b is an
independent fair bit, since the original row inputs were
independent uniform and membership in the conditioned pair
does not depend on that choice. Its code and contribution
to b A are fixed. Thus

    sum_{j=1}^s b_j w_j

conditionally has a fixed translate of Bin(g,1/2) for g
good blocks. The variation cost of increasing this counter
by one equals the largest binomial atom, by telescoping the
increasing and decreasing masses. This is <=2/sqrt(g) for
g>=1 (for even g=2u use the product of 1-1/(2i) through u
bounded by 1/sqrt(u+1); for odd g convolve once). In all
the cost is at most

    delta = 4/2^17 + 2/sqrt(2^16) < 1/64.                         (104.5)

The comparison remains valid when publishing the counter
and **any** functions of it and of the fixed fields. This
includes a common set of column tables and the other rows'
counters using the same w's. It does not include separately
publishing the target inputs of successful codes.

## 3. Actual blocks and all-tape reading

One bank consists of s independent blocks of Section 1
with own A_j,x_j,Y_j,w_j (here j is the block index), each
shared across all I rows. Draw independent fair input rows
b_ij for every row and block and use the verified code
procedure with fresh coins. Set Z_j[i,:]=b_ij A_j, which
is the decoded row on success, and explicit on fallback.
For each i take

    q_i=sum_{j=1}^s b_ij w_j,       b_i*=bits_l(q_i).              (104.6)

The proof bank will increase q_a0 by one on a specified
logical row a0. The width l covers even this case. Use one
additional independent block * of l rows, with A_*,x_*,Y_*
as before but no code, and Z_*[i,:]=b_i* A_*. This block
uses the actual counter bits, no new independent b_*. Let
g=(1,2,...,2^(l-1))^T be the decoding column.

For each ordinary block the V-residue estimate is d from
(104.2) or b_ij Y_j directly on failure. In the * block
use b_i* Y_* directly. Multiplying each answer by L gives
an estimate est_j of the corresponding entry of Z_j x_j
with error at most

    eps Q + m L   (ordinary),             l L   (counter).         (104.7)

This uses the deterministic per-coordinate error <L of
rounding, and only binary coefficients. The proof record
contains A_j,x_j,Y_j,w_j,Z_j and the padded row messages,
plus the counter and corresponding * data. No separate
successful row or random tape is retained. The final output
will not use x_j except in forming the following C_j.

Take t0 independent banks. In the formulas below j runs over
**all** the blocks, including the counter blocks, of all
banks. With the raw Q100 binary source X, matrices Araw,
T_raw as in (100.7), choose independent uniform k by r
matrices S_j modulo Q, and one fresh I by r D-box D0. Form

    R0=M X + D0 - sum_j Z_j S_j,   C_j=S_j Araw-x_j.

Print the raw record, R0, and sufficient fields to access
Z_j,C_j and the estimates (104.7). Use [Q/4,3Q/4) on the
standard residue of the addressed entry of

    M T_raw - R0 Araw - sum_j (Z_j C_j + est_j).                   (104.8)

The S_j terms cancel, leaving lift error at most

    M B^2 + r D p + t0 [s eps Q+(s m+l)L] < Q/4.

This is deterministic by (104.1), including incorrect,
repeated or blank candidate codes, and even on the proof
bank. It is not necessary to recognize good pairs in (104.4)
or obtain any successes on a specific tape.

## 4. Turning the hidden unit into the raw-row change

Fix the row a0. On iid fair A the proof change increasing
q_a0 by one costs <=delta for a **whole bank**, by (104.5).
The * block and all its products are postprocessing of the
counter and independent variables. Next for each of the s+1
matrices independently use [Q90](plain-pivot.md), Section 1:
form its rows from bit decompositions of

    (a_i, a_i t + eta_i - M v_j[i]),

where v_j is a prescribed column of offset coefficients,
equal to -w_j in an ordinary block and g in the counter
block. The independent secret t is a uniform d-column in
the dimension notation of Q90. With gadget column u_j one has

    A_j u_j=M v_j-eta_j,       v_j=-w_j or g.

This costs at most s b_sel(m)+b_sel(l), using the actual
sizes. Each offset is known before the change and independent
of the ordinary samples. All the remaining computation,
including the compressor and verifier on these possibly
different inputs, uses the supplied bits, known offsets and
fresh independent coins only. In particular it uses no
u_j. No success guarantee on these matrices is required.

Now in the resulting bank

    sum_{j in bank} Z_j u_j = M e_a0 - rho0,
    |rho0_i| <= (s m+l) B.                                      (104.9)

Indeed the positive contribution of g is exactly M times
the counter, and all s original summands enter negatively.
This is the only use of the hidden unit. One gets (104.9)
on every generating tape without an exact selector premise.

For the comparison fix the selector tapes, w's, b's and
all other banks, but leave the selected bank's x's and
roundings fresh. For raw-column index t put

    Ystar_t=T_raw[a0,t]-(p/2) f(a0,t),
    delta_t=Ystar_t-X_a0 Araw_t=error_t+p carry_t,

with |error_t|<=B^2, |carry_t|<=r+3. In **every** block
of just this bank reindex independently

    S_j=S'_j+u_j X_a0,         x'_jt=x_jt+u_j delta_t.

Here x_jt is the t-th query column. Conditional on the
raw data these are uniform translations, and one obtains

    C_j=S'_j Araw + u_j Ystar - x'_j.

In R0, (104.9) cancels the sole copy of M X_a0. Translate
D0 to absorb rho0 X_a0 at cost <=I r (s m+l) B/D. For the
tables the change in each unrounded A_j x_j entry has a lift
bounded by

    W=M 2^l B^2+B (B^2+p(r+3)),

because M p=Q. By [Q103](one-bit-print.md) Section 2 all
rounded Y can therefore be generated from the translated
queries at total variation cost <=(s m+l) J W/L. Keep the
very same row inputs and code coins. Success, fallback and
all uses of the public matrices now follow from the changed
tables. There is no need to test whether a tape stays good
under a spelling change.

Nothing now requires X_a0 outside the raw record. Apply
[Q29 (29.3)](shift-bit.md) with the common truth row and
total public computations on intermediate transcripts and
undo at the other endpoint. At fixed other banks the signed
mean is bounded in absolute value by

    alpha = b_raw + 2 [ I r (s m+l) B/D + (s m+l) J W/L ].         (104.10)

This is negligible in N under those ordinary inputs at the
actual enlarged nonuniform sizes. In particular x in the
proof block is used only via C by the final postprocessing;
it is not fixed in (104.10). The average over x in (104.5)
poses no problem since that change is on the unmarked side.

## 5. Amplification, cost and scope

Apply [the forward-table prefix argument](
binary-route/forward-table.md), Section 5, to the t0 banks.
At a fixed prefix the next whole-bank gap is at most
delta+s b_sel(m)+b_sel(l), eventually less than 1/16.
In the marked law the corresponding signed mean is bounded
by (104.10). For each fixed z=N^(-c') a violating step for
the maxima with factor 3/4 would give a Boolean gap of at
least 3/8-alpha/(2z)-1/32 at polynomial size in N and 1/z,
by estimating and clipping that step's normalized signed
score. This contradicts the preceding bound eventually.
Hence the single raw-row change has gap at most
max(z,(3/4)^t0) eventually for every fixed positive integer
c'. I row changes and polynomially many fresh calls preserve
negligibility. The raw matrices can be shared across rows;
all other raw rows are regenerated on the supplied data.

For polynomial m,n^c the descriptor price under Section 1
is (I+J)2^o(n). All sums, products and rounding in the final
reader have fan-in-two depth o(n) above the lookups, using
the same carry-save and whole-product conversion as Q99.
The length is 2^(h/2+o(n)) five-state letters with the same
padding and finite convention. The generation-only tests of
all columns, table evaluation, bit counters and exhaustive
address checks fit bounded poly(N) time.

**Open step.** Give a uniform compressor and decoder meeting
(104.2)-(104.3) at that price. In particular saving bits
only on the representation of b A does not by itself give
the approximate answers. Conversely returning b with one
independent bit omitted and then guessing it for all outputs
would have no certified excess over the threshold in (104.3).
The new sufficiency proof does not claim that such excess
has been attained. There is no new security premise, and
the general comparison B question is still open.
