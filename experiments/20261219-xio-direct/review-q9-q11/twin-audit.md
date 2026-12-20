# Q77: simulation audit and two smaller reader tasks

20 December 2026. **Keep, conditional** at the internal proof level.
[Q77](../twin-sums.md) Sections 1-4 reduce [Q76](../independent-batches.md)
Section 1 to the stated reader. No blocking issue found. Section 5's
literature comparisons are not inputs and are outside this review.
Below I give alternative sufficient tasks, **not** an issuer assumption:

* A single modular sum on O(d log n) binary inputs with power-of-two
  modulus O(sqrt(d n) log n). The pair can be exactly iid before
  conditioning on the queries. The change to the original ordinary
  comparison is derived in Section 2 below.
* Alternatively just the high bit of an **unweighted intersection
  count**, no coefficient, constant or secret selection in the
  predicate. This costs O(p d log n) bits. Even the public query
  weight can be fixed. The all-tape version has near-iid keys as
  in Q77; there is also an exact-iid average variant.

Throughout use [December B](../plan.md), N=2^n, the Q76 packed price
and quantifiers, and [A](../binary-route/array.md) Section 2's supplied
ordinary comparison only. All claims are asymptotic, with any fixed
C>=3 there, nonuniform poly(N) sizes enlarged to run the indicated
postprocessing, and bounded poly(N) generation. The downstream use is
a comparison of equivalent positive same-wire NCT words, rightmost
first, not a uniform bridge. I am not re-certifying the outer
compiler or proving the missing compact comparison.

## 1. Audit of the current text

**Matrix and layout (Q77 Sections 1-3).** Choose the first M padded
addresses of A, for example; M=2^(b+o(n)) <= N^4 eventually. Mere
distinctness gives the array restriction comparison; specify simple
indexing for the stated shallow generator, or count an arbitrary
fixed address translation as global option tables. Per copy the
input uses L0=r(4u+1)D independent columns under **one** secret.
The NAND error is -x e_y - e_x Bits(C_y); the second term sums
at most D signed errors per entry. This lift argument needs neither
independent gate errors nor a fanout factor. The last gadget column
does give +Q/2 times the bit, since the last component of h is 1.
With L=O(log^2 n), log2 of the error bound is n^2+O(log^3 n),
less than ell-9 eventually. The mode is encrypted even when off.

For the forced dummy, z0 is uniform conditional on all pre-shift
data, and z0 XOR z1 is the concatenation of the two uniform blocks
and w. The map from (z0,difference) to the pair is bijective.
Moving the zero atom of w to a unit vector costs exactly 2^(-n^2)
in joint TV. Both marginals are uniform; this says nothing of
conditional independence given public fields. With one forced
dummy bit the corresponding TV would be 1/2, but the hybrid would
still work on that actual law. The b1-b0 term fires once. Precompose
by XOR, represent negatives canonically, then truncate **individual
bit** coefficients and the constant. At any binary input the turn
error is at most (k+1)/p < 1/256; adding 1/512 gives <3/512, so
no convention at a half-turn boundary is used.

Truncated carry-save matrix sums and final carries have depth
O(log n) per NAND, hence O(log^3 n) overall. With padded topology,
slot-specific constants take constant options per position; W is
batch-priced and a full row-varying query array is not free. The
resulting 2^O(log^3 n) literal cost gives no privacy implication.

**Comparison (Q77 Section 4).** The four changes have different
available data:

1. Given the original iid tuples and slot, generate the first three
   operands of fresh H(t) and use only a last-stream table. A uniform
   such table makes W independent uniform even given the originals.
   Neither t nor that challenge seed is required elsewhere in this
   change. Afterwards one may freshly realize this same endpoint
   including t for the next reduction.
2. With t known, copy one is used only via its matrix inputs and
   deterministic/public or freshly randomized postprocessing. In
   particular z0 needs no X1. Shift a single concatenated comparison
   by the old bit gadgets or the new ones; the stacked uniform
   intermediate has the same law. This costs 2 E(L0), not per row.
3. Now use exactly the mixed comparison. The entire preparing
   context, including both keys, can be sampled honestly here.
   The reader itself receives only the allowed public data and one
   key. Dropping extra context is postprocessing.
4. Only z1 is now used, so copy zero can change for 2 E(L0).
   The resulting sampler needs only the target table Y to set
   W=Y XOR H(t). Both copies use (t,1) there even on arbitrary Y,
   and hence agree also off the support of honest target tables.

The full mixed observer's extra data are **not** required in 1, 2
or 4. In particular a public transcript of unused input coins would
not be justified by this proof. Total loss eta+4 E(L0)+beta as in
(77.4), no TV charge for w. No conditioning on matching scores,
published schedules or other rows and no multiplication of marginal
success probabilities. Use total bounded publishers on intermediate
strings (clock and pad them if necessary); only the endpoints and
mixed comparison need the promises.

## 2. Short signed coordinates from the same ordinary term

Here and below keep the generator R, H, Q, ell, D, B0 and L0
unchanged. This step changes only the two matrix encoders.
Use local notation (in particular h here is **not** Q76's
address dimension, and l is distinct from ell):

    t = ceil(log2(4 d n^2)),    h = d t,    l = h+1,
    m = R0-d,    R0=(d+1)ell+4n^2.

Use independent signed t-bit coordinates distributed as A's original
integer error, truncated to [-2^(t-1),2^(t-1)) and rounded to a
bounded fair-bit sampler. Denote that law by S. It suffices that
the per-coordinate TV cost is at most

    nu = 10 exp(-pi n^4/2) + 2^(-2n^2).

Indeed the interval contains [-d n^2,d n^2] and A gives the tail.
For example with J=2^t, approximate each unnormalized weight to
absolute error 2^(-3n^2)/J and clip to [0,1], keeping the weight
at zero exactly 1. Normalizing costs at most 2^(-3n^2) in TV.
Round cumulative probabilities down on a grid with 3n^2+t fair
bits, final endpoint exactly 1. This costs at most another
2^(-3n^2). These are polynomial-time rational calculations: the
arguments have magnitude O(n^4), so Taylor expansion to polynomial
order with exact rational arithmetic suffices (pi, e.g., via
16 atan(1/5)-4 atan(1/239) and the geometric tail). None of this
enters the address circuit.

For L=L0 columns, the positive comparison of (A',s^t A'+e) to
stacked uniform, A' uniform d by L, s iid S, e iid B0-box,
all independent before forming the product, costs at most

    U(L) = 4 eps_d + d nu + 10 m exp(-pi n^4/2)
           + 3 L m d n^2/B0 + L (rho_d + rho_(d+1)),
    rho_a = (1/2) sqrt(Q^a 4^(-m) + 2^(a-m)).                  (T1)

**Proof.** Split A's single supplied array comparison at d columns,
writing its input matrix (A0,A1) and outputs (y0,y1). If A0 is
singular mod 2 return a common dummy. On success form

    F = -A0^(-1) A1,       g = y1 + y0 F.

As in A the success probability is >=1/4 on both sides. Conditional
on success, F is uniform; g is either independent uniform or
e1+e0 F for the original independent errors. These identities
are distributional, not data needed by the reduction. Use a fresh
m by L matrix T with iid entries uniform in {0,1,2,3}, and output

    (F T, g T + b),      b fresh iid B0-box.

The two-bit multipliers matter: reserving d columns can consume
more than A's 4n^2 slack for *binary* extraction. For a uniform
a by m matrix, two independent such multiplier columns coincide
with probability 4^(-m), have all differences even with probability
2^(-m), and otherwise some difference is a unit. In the nonzero
all-even case at least one difference is +/-2, giving image
collision probability (2/Q)^a; in the unit case it is Q^(-a).
Subtract uniform collision and apply Cauchy-Schwarz as in A to
get mean TV <=rho_a. Telescope L fresh columns conditional on
the matrix, then average; the bound is not asserted pointwise.

Use a=d+1 on the stacked uniform side (fresh b preserves uniform).
On the other side remove e1 T by box translation for the tail
and 3 L m d n^2/B0 terms. Now use a=d for F T independently of
e0, and pay d nu to replace the first error block by S. Only the
original comparison gap is divided by the success probability;
all statistical estimates above are for its successful conditional
law. This proves (T1). In particular 2m-(d+1)ell=(d+1)ell+
8n^2-2d, so both rho terms remain negligible even times poly(N).
No extra sample access or new premise is used. Each unused-copy
change now costs 2 U(L0). The NAND lift is unchanged for these
signed secrets; use two's-complement weights, top weight negative.

## 3. Shared offsets: two precision options

Work separately on each side b=0,1. Before masking or joining,
(77.2) plus Q/4 gives a Z/Q affine form on h bits X_b. There
are l=h+1 coefficients including the constant. We want a Z/p
form F_b with the same center promise at X_b at every entry.
All matrices, unrounded forms and keys here are generated by the
sampler, which knows both input strings. Use either option:

* **Public-only.** Take p the next power of two >=256 l. Floor
  each scaled coefficient. As in Q77 the deterministic error is
  <1/64 including the matrix error. Set rho=0.
* **Smaller.** Take p the least power of two satisfying

      p^2 >= 128^2 l n ceil(log2(n+2)).

  For each side and coefficient index, including the constant,
  choose one fresh uniform integer in [0,Q/p), shared across
  **all rM** entries. For coefficient A in [0,Q) round p A/Q
  up exactly if this integer is less than A mod (Q/p); reduce
  the resulting integer mod p. Both options have p | Q eventually.

For the smaller option condition on *all* data before drawing
offsets. At one fixed entry and one of the two supplied inputs,
the lift error in grid units is a sum of at most l independent
mean-zero variables, each in an interval of length <=1. A carry
to p is kept as p in this lift. Thus the probability any error
has magnitude >=p/128 is at most

    rho = 4 r M exp(-2 p^2/(128^2 l)).

This is the bounded-sum tail and a union bound, not independence
between addresses. Sharing one offset **across coefficients** too
would fail this calculation: equal fractional halves would round
together. Here rho is negligible in N even after any fixed
polynomial factor in N. On success 1/128+1/512 < 1/64.

For an all-tape promise, on failure only, replace the offsets by
the following guaranteed choice. This is a preprocessing step of
the honest joint data generator, not of the one-key reader.
Minimize the conditional expected number of failed inequalities
one offset at a time (first minimizer). At each step the old
expectation is an average of the candidate values. The initial
expectation is <=rho<1 eventually, so the final integer is zero.
It suffices to try zero and the distinct interior remainder
breakpoints for the selected coordinate across entries. For each
inequality the number of remaining up-rounds on its selected
coordinates has an exact distribution computed by multiplying
the linear probability polynomials for those coordinates, with
denominators dividing (Q/p)^l. Compare the resulting integer
counts with the fixed rational threshold after accounting for
the floors, already fixed rounds and exact scaled sum. This is
bounded poly(N) bit work even scanning all breakpoints; only
2l final offsets of <=ell bits are used as layout constants.

In each unused-copy comparison, **first return to the raw offsets**
at the starting distribution, and restore corrected offsets at
the ending distribution. Charge <=rho at each end. Only raw
offsets occur in the ordinary matrix reduction, hence it needs no
unused key and no success test. The reader comparison itself is
on the corrected honest mixed law, with raw tapes and final
offsets included in its context. This argument would not justify
running a secret-dependent optimization on typical draws for free.
For the public-only price option there is no optimization at all.

## 4. Joining without a uniform-coordinate requirement

The smaller modulus is O(sqrt(d n) log n). The following join
does not multiply its rounding error by the bit length of either
secret, or require the signed coordinates to be uniform.

Independently choose uniform h-bit masks R_b. Write

    U_b = X_b XOR R_b,
    F_b(u XOR R_b) = c_b + a_b u             over Z/p.

Compute this new intercept and row of coefficients publicly in
Z/p **after** rounding. For independent fair n^2-bit w set

    v0=(U_0,0,0),    v1=(0,U_1,w),    z_b=v_b XOR T,

with T an independent uniform (2h+n^2)-bit string. The public
affine form before the final XOR has intercept c_0 and slopes
(a_0,a_1,0). Add the coefficient c_1-c_0 at the first one of
w, then precompose by XOR with T. This exactly realizes F_b(X_b)
on z_b on the nonzero-w branch. **Both** offsets c_b are needed:
the mask for the inactive block must not introduce a contribution
there. The use of R_b is separate from the final common T.

For a completely public join force w nonzero as in Q77 and keep
its TV qualification. For an **exact iid pair** take w untouched.
If it is zero, use the first one of U_1 in the second block as
pivot instead, **adding** c_1-c_0 to its existing slope. If U_1
also vanishes, use just the constant c_1 at that entry: it is
F_1(X_1) and the two answers agree on all endpoint and mixed
laws, including Sim on arbitrary Y. This last rule need not
represent unequal answers on a mismatched batch. No such input
is used for a promised law.

Indeed the pre-translation difference (U_0,U_1,w) is uniform
even given the two original matrix secrets, by independence of
the fresh masks and w. Conditional on it z0 is uniform by T.
This proves the iid assertion before the public layout is given.
On the exceptional w=0 branch the honest generator can do the
pivot calculation; a reduction without that key can just pay
2^(-n^2) for the entire branch in each unused-copy change. The
event has the very same probability at both ends. On the other
branch masks, pivot and public form can all be calculated from
the matrices, public coins and raw offsets alone. Each issued
key needs only its active X_b. No joint marginal approximation
is substituted given public fields.

Thus for the corresponding reader gain and mixed comparison beta
on these new laws the Q76 batch loss is at most

    eta + 4 U(L0) + beta + 4 rho + 2 * 2^(-n^2).               (T2)

Omit the last term with forced w. In particular with flooring
and forced w the entire post-matrix query preparation is public
and has no correction event. The overhead for the exact iid
version is in generation and comparison only, not a new input
to the publisher. The public pivot or constant-mode flag, when
used, is included in the mixed context.

## 5. Alternative: one unweighted overlap, even at fixed query weight

This version **replaces** Section 4. Use Section 3 on each copy
and include a final private input bit equal to 1 in each X_b,
so X_b now has l bits. Write A_bj in [0,p) for the corresponding
coefficient of F_b (the last is the constant). The only test is

    B_z(y) = 1[ (sum_i y_i z_i mod p) >= p/2 ],    y_i,z_i bits.

The following expansion preserves a near-product pair instead of
simply repeating secret bits. Fix B=16p. For each of the 2l
copy-coordinate pairs allocate two disjoint B-position lists, a
data list and a filler list. Total K=4lB. At each position draw
independent public fair bits T_i,R_i. In a list owned by copy b
put

    z_(1-b),i = T_i,      z_b,i = T_i XOR R_i XOR x,

where x is X_bj in a data list, zero in a filler list. Before
any adjustment these are exactly two independent uniform K-bit
strings, even given the X's: at fixed x this is a bijection of
the two fresh coins at that position. Preparing one z requires
no bit of the other copy's X.

Call slots with T_i=R_i=0 eligible. If fewer than p occur in a
list, set both masks to zero throughout that list. This is purely
public preprocessing, independent of all X's. The pre-adjustment
count is binomial of mean 4p, so the probability of any adjustment
is at most

    tau = 4 l exp(-9p/8).

Thus the post-adjustment pair is within tau of iid before public
conditioning. In fact tau <= 2^(-n^2) eventually for the stated
parameters. Always compare on the actual adjusted law.

For each query select in its public y the first A_bj eligible
positions in that data list and the first p-A_bj eligible ones
in its filler list, for every b,j. The weight is exactly 2lp.
For each endpoint the data selected on its own side are all
copies of the specified bit; the other side and all filler
positions contribute zero. Therefore the count mod p is **exactly**
F_b(X_b), including when a coefficient is zero or p-1. No reader
adds an intercept, changes a sign or performs a weighted dot
product. The public selection lists can be precomputed once;
each query only uses comparisons against their fixed ranks.

Use the Q77 ordinary utility and full mixed comparison with this
new generator and overlap test. Both endpoint computations now
have the all-tape center property. In the proof each unused-copy
reduction can prepare its masks and the active z without the
other private input. In particular selection on eligibility
creates no conditioning on unknown data. By Section 1 with
(T1) and Section 3 the Q76 batch loss is

    eta + 4 U(L0) + beta_overlap + 4 rho.                       (T3)

There is no tau term here. With public-only rounding even rho
vanishes; all post-matrix preprocessing except making the actual
reader input is then public. The smaller p option saves on both
the count modulus and K.

**Optional exact-iid average variant.** If exact iid is preferable,
use the fixed test with p/4 added to the count, subtract that
amount from each F_b constant before taking its canonical residue
for expansion, and do not adjust any masks. On insufficient
eligibility set every query y to zero. This single exceptional
query weight is allowed in this variant. The two test inputs
then still have identical centers, namely 1/4 there, but may
not be the requested target bit. On the ordinary law the gain
against the actual H target is at least the gain against this
test minus 2 tau, hence >=delta/2 eventually when the latter
is >=delta. Use that explicit smaller gain throughout the
downstream choice of parameters (choose a common valid dyadic
gain bound in advance). The proof of (T3) is unchanged because
the fallback uses only public masks. This variant needs Q76's
average-utility interface, not pointwise target correctness of
the intermediate answers. It does not relax December B's final
all-tape check.

## 6. Alternative: one Hamming distance, uniform query marginals

There is a particularly simple symmetric version using a **single**
short correction block for the whole batch. Use the same l signed-bit
and constant positions and canonical A_bj of Section 5, but replace
that expansion. The reader now uses only

    1[ (dist_Hamming(z,y) mod 2p) >= p ].

Length is K=4lp+16p. Each private input is individually exactly
uniform, as is each individual query, even given the whole preparation
before a final common XOR. Neither joint independence of queries nor
independence from the keys is claimed.

For each b,j allocate 2p bits and draw an independent uniform vector
R there. Before the final XOR, put R XOR (x repeated 2p times) in
key b and zeros in key 1-b, where x=X_bj. At this query use

    V = first p-A_bj bits one, rest zero,      y = R XOR V.

The distance in this block for the owner is p-A_bj+2 A_bj x,
and for the other key it is the public weight of R XOR V.
Consequently, summed over these blocks the distances have form

    2 F_b(X_b) + C_b    mod 2p

where both C_b are public, **without** using either X. For C_b
sum p-A_bj over its own blocks and the weights over the opposite
blocks. The factor two is important: a complemented run changes
its distance in steps of two.

In the final 16p bits, before translation put zero in key zero
and a fresh fair string R* in key one. Let D* be its weight.
If either bit count is below 2p use a fixed balanced R* instead.
This alteration costs at most 2 exp(-9p/4) in TV by the same
binomial bound with mean 8p. The desired public corrections are
d_b=-C_b mod 2p. Put ones in u of the zero positions of R* and
v of the one positions, in canonical order, giving extra distances

    (u+v, u+D*-v).

Choose e in {0,1} so d_0+D*-d_1-e is even. Take

    v = ((d_0+D*-d_1-e)/2) mod p,      u = (d_0-v) mod 2p.

There is space even at v=p-1,u=2p-1. Thus the first residue is
exactly 2 F_0(X_0) and the second is 2 F_1(X_1)+e. In particular
the second high bit is unchanged even at F_1=p/2-1 or p-1,
and 1/512+1/128+1/(2p) < 1/64 eventually. Ignoring e could
require an impossible parity of the two distances.

XOR the same independent fair K-bit T onto both keys and every
query. Distances are invariant. Before modifying R*, the difference
of the keys is uniform even given the X's, by the independent R
blocks and R*. Thus the actual pair has joint TV <=2 exp(-9p/4)
from iid before public conditioning. T gives the exact individual
marginals even after the adjustment since it is drawn independently
last. Use the actual law in the reader comparison, giving (T3)
with the distance reader's own beta. Each endpoint still needs only
its own X to construct the issued input. All corrections are public:
computing weights and ranks, adding, choosing the parity bit and
dividing the even integer by two costs O(log n) extra depth. The
correction block is reused at **every** address, with no union or
independence argument across addresses.

## 7. Scope and price

These are different sufficient reader distributions, not a way to
apply a black-box guarantee for one law to a different one. In
each, the mixed test sees the full preparation, including offsets,
masks, both candidate keys and ordinary inputs, while the publisher
gets the public layout and **one** key. The comparison is of the
complete publication under that shared preparation. The two keys
are not asserted independent conditional on any of these masks.
No loss or success probability was raised to a power across
correlated queries.

All list lengths, coefficient widths, and shared offset and mask
arrays are polynomial in n. The weighted query and unweighted
membership bits have the same O(log^3 n) depth bound as Q77:
carry-save sums, shifts, rank comparisons, and reduction mod p
are O(log n) in addition to the matrix evaluator. In particular
the optimization of offsets is **not** unfolded in a reader.
Use padded row constants, literal address controls and one
batch W; no query-dependent lookup is a free global table.
Hence the nonprivate literal evaluator still uses 2^O(log^3 n)
whole-product options. The actual missing publisher must itself
obey Q76's summed batch M^alpha 2^o(n) and global M^omega 2^o(n)
option bounds, 0<=alpha<lambda<1/2 and omega<1. Take the trivial
gap bound before the asymptotic inequalities hold; the outer
finite conventions are unchanged. All new statistical terms are
negligible in N uniformly in the allowed address ranges and
survive the polynomially many downstream uses.

**Unresolved.** Construct such a packed reader with average
gain >=2^(-o(n)) at the stated parameters and negligible fully
contextual mixed gap. Neither the unit-weight representation nor
the smaller modulus proves this remaining comparison. No scheme
tests, new assumptions or inferences about primitive hardness
enter these arguments.
