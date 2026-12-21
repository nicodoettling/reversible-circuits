# Polarized publication for Q160: two ordinary changes and a sparse middle

Role 2, 21 December 2026 on 146675c with shared drafts.
[Plan](../plan.md), [Q160](../fair-tiles.md) Section 4,
[balanced audit](balanced-audit.md), [checkpoint](polarized-checkpoint.md).
Author argument. **Actual short positive issuer, proved accuracy
on the unrestricted law, incomplete comparison.** Not a B solution.

The main calculation is to hide **both first-order errors** in
the forward coefficients. No projection is applied to an
approximate table. The exception term is one product of sparse
masks, not a combination of unknown true factors with sparse
masks. At the two-input middle the *whole literal law*, not just
one reading, is a public linear function of that term and common
data. I give a version with a further exact erasure cancellation
and a version using public probes of products. I do not have a
justification for the required joint change of the remaining
mask products at the target price.

## 1. Exact task and parameters

Keep comparison B of the plan: every fixed polynomial source bound
s(n), N=2^n, equivalent positive n-wire NOT/CNOT/Toffoli words
(distinct wires, unordered controls, rightmost acts first), same
wires exact on every bounded fair tape, poly(N,s(n)) time, no setup.
Include all public fields, labels and padding at common length
Theta(N^(1-eps)). Give both spellings including unequal lengths
and poly(N) fresh whole words to nonuniform poly(N) tests,
negligible-in-N gap uniformly. No uniformity on a fiber.

Use Q160 with n/4<=h<=n-3, b=ceil(h/2), I=2^(h-b), J=2^b,
M=EL=2^(b+o(n)), W=2^floor(b/64), m=M/W^2 tiles,
k_b=2^(2 floor(b/8)), h0=n^2,

    v=floor(b/65536), T=2^v, r=T^3, g=T^2, C=2^100,
    t0=ceil(log2(log2(n+4))), K=2^(2 t0+1)-1,
    m0=ceil(log2(12n)), R2=(14+K-1+2(m0-1)) n,
    d=T(R2+2h0), k=T^32, p=1/sqrt(k)=T^(-16).

All arithmetic is binary. On each tile of a supplied X form
A=[L0 | L1 diag(c)] and B by stacking R0,R1. Thus F(X)=AB
tilewise, of inner dimension d. Keep **all** original data
including zeroed columns and gate bits in the comparison.
There is no distributional requirement on A,B for the forward
calculation; the Q160 data give the required balanced input
law. D is the uniform M by 2k_b matrix, z uniform of length
2k_b, H=[D | U] with U=F(X0)+F(X1)+Dz. Use the public linear
section c_H of [Q159](../balanced-quotient.md). Write

    Y=P_H(F(X0))=P_H(F(X1)),    P_H(w)=w+H c_H(w).

The algorithm gets D,U and **one** X. It can compute the
normalizing term from its own actual product at generation.
All claims of comparison include D,U,z,X0,X1. The target
Boolean gap is <=1/(128 C) and probability of >M/T errors
<=1/(512 C). Only the latter threshold is proved here.

## 2. Two public tracks and their short space

A track has one public pair (G,P) on the left and (J0,Q)
on the right. G,J0 are independent uniform m W d by k binary
matrices. Reshape each column into the shape of the respective
factor array. P,Q are arrays of those shapes. An unused track
has independent uniform P,Q. A populated track for input X uses

    P = A + G s + e,         Q = B + J0 t + f,                 (1)

with independent uniform s,t of length k and independent rate-p
bits in e,f. In products below write

    a=P+G s=A+e,             b'=Q+J0 t=B+f.

Use independent draws for different tracks. Draw a fair position
for the populated track and use a dummy in the other. The
position, s,t,e,f, a,b' and private argument arrays are **not**
returned as extra fields. Entire tracks, even unused ones, are
published in the same fixed format. The letters P,Q here are
not the section operator P_H.

At each tile form the public list L of all the columns of the
two P's and of every reshaped column of both G's (each gives
d length-W vectors). Likewise form the list R of rows of the two
Q's and both J0's. Each list has a_len=2d(k+1) entries.
Define a public binary linear map Bpub to M-bit tables by

    (l,r',c') |-> L l + r' R + H c',                          (2)

using separate coefficient matrices l of size a_len by W and
r' of size W by a_len in each tile. H c' is global. Its input
length is

    u = 4 m W d(k+1) + 2k_b+1.                               (3)

The notation L l, r' R denotes actual list-matrix products.
Do not enumerate a separate M-bit control for every coefficient.
Only the factor arrays and row data in (3) are needed.

Use a fixed **coefficient normalizer** N_B computed solely from
the public map. On the abstract coefficient space, take the
first independent columns of the map in fixed order; express
each generating column on these columns and record that
expression padded by zeros. Use these expressions as the columns
of N_B. This is preprocessing of formal public generators. It
does not take any answer to analyze or any unknown private input.
For every coefficient vector w,

    Bpub N_B w = Bpub w,       ker N_B = ker Bpub.              (4)

Indeed the images of the retained columns are independent.
Nonunits are irrelevant over F2; dependent or zero columns
need no special promise. The matrix of this preprocessing is
private working storage. Apply it **forward** to known
coefficients. In particular no choice of pivots depends on a
secret designation, unavailable packet or computed read error.

## 3. Actual issuance

From the populated track form an explicit coefficient vector
w in (2) for the value

    a (B+b') + A b' + H c_H(F(X)).                             (5)

To do this put the d rows of B+b' on the P block of l, and
s_j times those rows on each G column block j. Put the d
columns of A in the Q block of r', and t_j times those columns
on each J0 column block j. Use zero in the other track's
blocks and c_H(F(X)) at the end. Use the actual known input
factors in these assignments. Nothing here needs a second
private input. Return the public tracks and N_B w, including
the fixed deterministic reader of (2). In particular do **not**
return w, a row of w, which track was used, or a decomposition
of the normalization into the two summands of (5).

The polarization is

    (A+e) f + A (B+f) = A B + e f.

Thus the entire read is

    Y + E,            E[tile,x,y]=sum_j e[tile,x,j] f[tile,j,y].
                                                                  (6)

There is no term in e B or A f. This uses precisely one copy of
the *unprojected* residual E, and never P_H(E). In particular
there is no amplification of errors by pivot rows. The
normalizer acts on the known coefficients of the complete
expression, not on an approximate product before adding the
public correction.

At each address the d products are independent with probability
p^2 of a one, so

    Pr[E(m')=1] = (1-(1-2p^2)^d)/2 <= d/k,
    Pr[weight(E)>M/T] <= T d/k = (R2+2h0) T^(-30).             (7)

This holds at every fixed X,H. No address independence is
needed for the second bound. The expected number of uncorrected
bits before the Q159 fallback is at most M d/k. All input tapes
produce legal fixed-shape programs. Equation (7) suffices for
Q160 accuracy eventually; with Q159 verification and clear
fallback it suffices for exact Real readings on every tape.

## 4. Literal comparison through the ordinary changes

Let eps_L be the Boolean gap for the independent uniform binary
decision input of [omission Section 1](omission.md), at k bits of
secret, m W d samples and rate k^(-1/2), at enlarged nonuniform
polynomial sizes. These parameters are all polynomial in k, with
k=N^Omega(1). No assumption is made on correlated noises or
the matrices after conditioning. The following claims keep
both full X's, D,U,z throughout.

Draw a fair permutation of {0,1} for the proof, assigning one
position to each input. For input X0 put its actual track in
the assigned position. Change the other track from a dummy into
one for X1 by two independent ordinary changes. At the left use
the supplied matrix and translate its response by the given A1;
at the right do the same with B1. In both changes the active
track and its private information are generated by the proof.
All of (2), (4) and the literal printing can be generated with
the supplied fields. The active w uses zero in the changed
track's blocks. Neither the tape nor the noise of a supplied
ordinary response is used. On this path the cost is <=2 eps_L.
At the other end use exactly the reverse two changes to leave
X1 in its assigned position. This is the same one-input
algorithm because the assigned position is fair and never
printed separately.

Only the middle is not accounted for. There both tracks are
genuine, with independent tapes. Fix the two populated draws.
For the two candidate coefficients w0,w1,

    Bpub(w0+w1) = E0+E1.                                      (8)

Indeed the two F terms and the normalizing terms cancel by
H's definition. By (4) the difference between **all** emitted
coefficient bits is the image under N_B of this change, in
the following precise sense. There is a unique linear map
j_B on im Bpub taking Bpub w to N_B w. The two coefficient
strings are j_B(Y+E0) and j_B(Y+E1); the actual algorithm only
uses (5) and (4). The public tracks and entire map are identical
at this stage. All subsequent controls are deterministic functions
of these fields. This is an exact reduction of the full
comparison to a sparse translation on a common coefficient
space, not a product of address comparisons.

For example, writing beta_mid for the as-yet **unproved**
gap of these very two bounded algorithms on the joint draws,
one gets beta<=4 eps_L+beta_mid. The equality coupling at
fixed draws gives the unconditional upper bound
Pr[E0!=E1] on beta_mid. A bound on their *relative weights*
such as (7) is insufficient to deduce a small probability of
a nonzero translation. I use neither a new black box for
beta_mid nor a claim based on the identical marginal laws of
the two noise products.

## 5. Two actual extensions and their limits

**Public erasure subspace.** Choose any prescribed list S of
at most M/(4T) addresses using public fields and independent
coins before normalizing. A concrete layout takes the first
W/(4T) rows per tile. Adjoin their point columns to (2).
Put zero in the new positions of w. Then either add a uniform
linear combination of those points before normalizing, or
apply the public erasure map (set those positions to zero)
to every generator before computing N_B. In the first case
the two issued coefficient laws at fixed paired draws are
uniform on the same coset whenever

    support(E0+E1) subset S.                                  (9)

This is because the difference of the two w's is then in the
span of the new generators modulo the kernel, and N_B takes
uniform inputs on that span to uniform inputs on its image.
In the second case the two strings coincide literally on (9).
The probability of overflow at M/T is <=(4/3) T d/k, since
at most M/(4T) additional errors are possible. Even using
a randomized choice of S the ordinary changes above still
work if S is computed without either track's private data.
The additional address equalities cost poly(n) M/T global
choices. This proves an exact sufficient bound 4 eps_L plus
the probability of failure of (9) in the *paired genuine* law,
not a bound on that probability for the fixed layout.

For scale, just the union of rows with a left hit in either
genuine track would have expected total size as a set of
addresses <=2 M d p. This would fit except with probability
<=8 T d p=o(1) by Markov. But producing this union would use
the other track's private error data. No such union is given
in (1) on an unused track. That calculation is explicitly
**not** a choice of S for the ordinary changes.

**Probes of known products.** Here is a different completely
specified issuer, with the opposite proved endpoint. It uses
the same two published tracks and map, but the emitted data
in place of N_B w are selected bits of the common Y. Choose
the first independent *rows* I0 of Bpub in a public order.
Let i0 select them. On the span of the public columns,
evaluation on I0 is injective. Precompute the linear extension
J of these evaluations via the fixed independent columns of
Bpub. Thus J i0 Bpub=Bpub and Bpub applied to the fixed
column-coordinate extension reads J of the supplied bits.
This is a fixed map of public generators; the supplied probe
bits are computed *forward* by summing products of the known
input and the actual public normalization. No extra response
or target private labels are obtained. One can equivalently
compose the fixed public linear map into generation of the
reader's coefficients, without printing I0 or J.

The literal comparison is now <=4 eps_L: in one populated
track change both fields to fair from X0, then to the X1
fields. No private projection coefficient is used here.
One can also use a single stacked projection per track. In that version take one uniform k-bit
secret for both arrays using independent left and right
matrix rows, 2 m W d samples in one ordinary call. Use the
gap at that larger sample count. Both (5) and (7) still hold
since the error bits are independent. In this probes-only
issuer all postprocessing is a function of public fields
and common Y. No equality of the two full private arguments
was used.

In the genuine law the probe read error is exactly

    Y + J i0 Y = E + J i0 E.                                  (10)

Thus the signal of interest is the sign of a public linear
transformation of the **double error**, not the original
two unknown products. Probe agreement on the common target
is exact. Accuracy after extension is not established by
(7): a bound on the number of input flips is not a bound on
the weight of J i0 E. The transfer from (6) to (10) is an
actual trade between the two target estimates, not a proof
that either algorithm attains both. Neither procedure inspects
a response to estimate any secret, factor or error.

## 6. Price, dependencies and first gap

There are exactly 4 m W d(k+1) bits of track data including
matrix entries. Together with (3), the optional erasure list
and all normalization choices the row bill is at most
poly(n)(M d(k+1)/W + k_b + M/T) bits. For the physical read
of (2), per list entry scan a vector on (tile,x) and its
coefficient vector on (tile,y), or conversely. Use equality
against public indices and row-specific bit choices, AND the
two selected bits, and use the five-state parity operation.
Both axes cost O(m W) choices up to poly(n), not m W^2.
Use the 2k_b global D columns with per-row choices and one
group U control. The arity of each Boolean operation before
the long parity is bounded. Equality and the constant-copy
group tests are those of [bilinear bottom Section 7](
bilinear-bottom.md). Optional erasure on a fixed set of
positions uses one more mask; a variable list uses polynomial
cost per equality. I0 has at most u entries. The fixed
extension in the probe version acts at generation, not as
a matrix printed at every address.

Because 33v < b/64 - v eventually and R2,h0 are polynomial
in n, even the uncompressed list prices fit poly(n) M/T
global options and poly(n) group options. All computations
including public coefficient preprocessing are polynomial
in N with bounded fair bits. Verification and Q159's exact
fallback cover every tape, not just the accuracy event.
A proof of the required comparison and accuracy together
would use the separate [rank transfer](rank-transfer.md),
array, frame and outer inputs there, with conditional
xi=1/(4*65536), eps=xi/[144(8+xi)], all printed labels,
finite conventions and fresh-call telescope unchanged.

**First gap.** For (5) the paired sparse shift (8) needs a
positive comparison that survives both inactive changes. For
the probes-only version (10) needs a quantitative signal bound.
Neither condition is adopted as a premise. The reliable
new gain is the exact polarized factor cancellation and its
pointwise error bound together with the inactive changes on
the full unrestricted law. No inference or security testing
was used.
