# Centered projection votes and a matrix construction

20 December 2026. [Checkpoint](projection-votes-checkpoint.md).
[Q87](../projection-votes.md), [December B](../plan.md), N=2^n,
rightmost first, same wires. **Keep, conditional.** I find no
blocking error in the Q87 reduction. I get two extensions:

1. A centered fit permits rank M^(3/5-epsilon) at Q87 parameters,
   with the same explicit reader requirement. With [Q86](../vanishing-rate.md)
   parameters one can approach 5/8 instead.
2. A separate construction issues a weighted matrix vote from
   just one raw sign program. Its agreement with the actual sign
   table need only have enough energy in the largest M^(1/64)
   squared singular values on a balanced grid. No row or column
   directions or orientations need be supplied.

Neither result supplies the unrestricted raw release. No new
security premise, search for representations or external result
is used. The only underlying inputs are those of the cited
conditional transfers with their enlarged-size qualifications.

## 1. Audit of Q87

**Conditioning.** In [Q84](../protected-rows.md) use the full
permutation after masking. At fixed parent d0,z,f and fixed
forward transform except V, the map of the uniform parent
matrix fiber onto the child fiber is bijective. V makes the
neutral z' uniform independently. Conditional on the supplied
child d',f',A',z', bank and actual raw record, the posterior
over transforms is therefore the one given d',f' alone.
In particular, writing K=supp(f'), k=|K|, J=P I, the sets

    J intersect K,     J minus K

are independent uniform subsets of K and its complement of
sizes w1 and M/q-w1. This follows by the two independent
permutations matching the ones and the zeros, even conditional
on the pre-permutation pattern. It does **not** condition on
the parent matrix, V or parent bank. For TV, however, first
use a common draw of *all* fields including the parent fields;
only the noise-added coefficients change. Average this
pointwise cost using the preceding conditional subset law.
The actual observer can see the transform. The neutral fit
is then joint postprocessing of the raw comparison via Q84's
one-record sampler. Neither the sign of the comparison nor
any further input to the raw publisher is used.

**Bounds.** The one-step squared root-distance is exactly
2H/C_H including the two ends of the triangular root. Root
distance tensorizes as the stated upper bound, since one minus
a product of affinities is bounded by the sum of their deficits.
For uniform sampling of w1 of k, the second moment in Q87 is
the off-diagonal inclusion probability times the squared sum,
plus its difference from the diagonal probability (diagonal
minus off-diagonal) times the sum of squares. This works also
for signed summands. Bessel with the normalized inner product
does give M k and M R, not k and R. Thus the original two TV
terms apart from constants are n sqrt(Rmax) r and
n Rmax sqrt(q r/M), both o(1) at the stated rank. Empty
systems and w1=0 require no special convention beyond zero
vectors; the rare small k can be charged TV one.

**Gain.** In the different, ordinary experiment, J is uniform
independently of all child data. Given J the image of the
requested address is uniform within J, independent of the fit,
since the latter ignores ordering within J. In the first
moment use t, not t*, against the issued vector. In the
second moment it is valid to drop the address indicator after
squaring the difference, at cost q. The errors are bounded by
O(q/n^2+q^2 Rmax/M)=o(1) in mean square at that address.
The ideal t* is independent of J conditional on the child
fields, so its contribution has mean square u_n. Scaling the
per-bit approximation back by L costs L 2^(-n^2)=o(1).

**Price and handoff.** The class sizes, even when refined by
the raw product, can be computed during generation. A scan
per dyadic bit uses the public class indicators and the
private combined coefficients, with zero defaults for empty
classes. Select among the constantly many possible product
states by [Q47 Section 3](../redundant-frames.md). For the
overlap example precompute the padded active indices and
values as functions of public fields only. For each of
poly(n) entries, parity of disjoint equalities selects a
coefficient. The long parity uses the linear whole-product
rule of [Q80](../quadratic-blocks.md); index tests and the
remaining signed arithmetic have depth O(log n) over the
scans. Charge poly(n) Rmax plus poly(n) copies of the raw
sign. These examples do not price a general dense system.

Invoke [Q85](../weighted-parity.md) Sections 3-4 **after**
the bottom transform, with a constant lower bound strictly
between b0 and v0, and a fixed multiplicative margin. Each
retained address has the same two moments at every fixed
input, averaged over its uniform matrix. The one-copy lifts
square the conditional second moment before averaging, with
additive variance at most 2^(1-2D0); this is negligible even
relative to fixed powers of L^(-2). All dyadic bit programs
are one channel. The incident-edge simulation and fixed-mode
sibling telescopes are unchanged from the [Q84 audit](protected-rows.md)
Sections 1-2. Use q=O(n) here, not the polynomial-in-M q
of Q85 Section 2. The o(1) bottom loss precedes amplification.
The two-leg width is the revised D0=k_base^2+2k_base+2;
the original proof gives any strict option saving below
min(gamma,1/5), then the usual smaller scalar saving. The
pilot, exact verification, equal-length fallback and outer
comparisons are still those of the cited chain.

## 2. Remove the coherent shift

**Proved.** Use Q87 throughout except for this fit. Let R
denote a positive public upper bound on the width. Write
Pi(g)=(<g,h_i>)_i with inactive entries zero. Use

    lambda = r/c,       t* = Pi(Y),
    t = Pi( ((q 1_J - lambda)/(1-lambda)) Y ).                 (1)

In particular subtract the appropriate fraction of the
**whole** table, not a table restricted to changed addresses.
The issuer needs only its actual input and public data, as
before. Eventually lambda<1/2. Norms and entry magnitudes are
bounded by 2(sqrt(q)+1); the n^3 cap has slack. The weight
function has mean absolute value <=3, so double-precision
entry approximations and the same final rounding suffice.

In the ordinary experiment this is unbiased for t*, and the
sampling variance simply acquires a factor (1-lambda)^(-2).
The utility proof in Section 1 applies for q^2 R/M=o(1).

For comparison work at the same fixed typical parent data as
Q87, and put F=J intersect K. The difference of the two fits
on the **same raw directions**, up to a global sign, is

    2/(1-lambda) Pi( (q 1_F - lambda 1_K) Y^0 ).

On the event

    |k-Mc| <= C n sqrt(Mc),           Mc/2 <= k <= 2Mc,         (2)

let alpha=w1/k. The complement costs exp(-Omega(n^2)) for
a sufficiently large constant C by the independent Bernoulli
count in Q84 (including deterministic summands); its mean
differs from Mc by O(n sqrt(Mr)). By the two typical counts,

    alpha = O(r/(q c)),
    |q alpha - lambda|
       <= q |w1-Mr/q|/k + (r/c) |Mc-k|/k
       = O(n sqrt(q r/M)/c).                                  (3)

These are proof-only counts. The algorithm never uses w1 or k.
At fixed child data write the difference inside Pi as

    q (1_F-alpha 1_K) Y^0 + (q alpha-lambda) 1_K Y^0.

The first summand has conditional mean zero. For a vector g
on K, the variance of its sum on F is at most
2 alpha sum_K g^2, by the two inclusion probabilities.
Summing on the directions gives at most 2 q^2 alpha R/M
for the projected mean square of that summand. The other
summand costs at most (q alpha-lambda)^2 k/M by Bessel.
Hence

    E ||t-t^0||_2^2 <= O(q r (R+n^2)/(M c))                    (4)

conditionally on the child data in (2). Apply the pointwise
translation bound as in Section 1, with Q87's d=2^(-n^2).
The extra gap is at most

    O(n sqrt(R q r (R+n^2)/(M c)) + n R d)
        + exp(-Omega(n^2)).                                   (5)

The count centering removes the r^2 term, while the
without-replacement variance still has only one trace R.
For fixed c and Q87's q,r this is o(1) for
R<=M^(3/5-epsilon) at any fixed epsilon>0. No new control
options are used. In particular the class and sparse overlap
examples work at the new width. For H=0 one would not have
a noise distribution, but Q87's H grows exponentially in
n^2 even here. All rational arithmetic and fair-tape
approximations are as in Q87 and Q83.

### Smaller c or smaller energy

The same calculation works with Q86's two halves and
n^2 r/c=o(1). Use its typical threshold (at most n eventually)
in (3) and its multiplicative count-law transfer **after**
the neutral substitution. For c=1/n and r=M^(-kappa/2+o(1)),
any rank exponent below 1/2+kappa/4 works, approaching 5/8
as kappa approaches 1/2 from below. This changes the raw
dimension and comparison law as specified in Q86; it is not
a 5/8 claim at the original Q87 dimensions.

More generally in that two-half version let u>=M^(-a) be
the explicit energy lower bound in place of v0, with gap
<=(1-eta)u and fixed eta>0. Require Q85's a small enough
for Q86 with margin eta/2. Choose Q87's noise radius H d
within a factor two below sqrt(u)/(n sqrt(R)). Sufficient
conditions in addition to the reader price are

    R/M=o(u),       n sqrt(R r (R+n^2)/(M c)) = o(u^(3/2)).

Then (5) with the extra u^(-1/2) is o(u). At the ordinary
address the squared error of the rescaled vote relative
to the ideal projection is O(u/n^2+R/M)=o(u). For the
**first** moment use E[t dot Acoef], where Acoef denotes the
issued vector. Each differs from t* in mean square by o(u),
so the error is o(u_n) by Cauchy-Schwarz against t* and
u_n=E||t*||^2>=u. The second moment is u_n+o(u_n) by the
same relative estimate. One can thus use a slightly reduced
explicit lower bound, e.g. (1-eta/4)u with margin eta/2
(allow slack in the choice of a). This is a relative-error
version of the transfer, not a new raw comparison assumption.

## 3. Issue a vote without supplied directions

Return to Q87's fixed c, q=O(n) and r=M^(-1/5+o(1)).
Use a public grid of m by d addresses, md=M, m<=d<=2m.
Here d is a grid dimension, **not** the rounding mesh.
Matrix norms in this section are ordinary Frobenius and
operator norms, with no normalization in the inner product.

**Conditional transfer.** Require only **one** raw sign
program S at Q83's price and raw comparison gap b0. In
ordinary utility form the actual known agreement matrix

    X = mat(S Y)/sqrt(M),           ||X||_F=1.

Here mat just reshapes the address table. Write x_i for the
eigenvalues of X^T X in decreasing order, padding with zeros.
It suffices that for constants b0<v0,

    E sum_(i<=floor(M^(1/64))) x_i >= v0.                      (6)

No decomposition of X is used by the issuer. For example
an arbitrary row sign times an arbitrary column sign times
the raw sign gives unit energy if this is the actual truth.
More generally (6) tolerates a response-dependent low-rank
component changing its row and column spaces at every call.
The same energy condition works without any specified
approximation to X being provided. This is different from
calibrating in a space given by the raw record.

### Actual issuance

After the Q84 bottom transform and raw release, use the
issuer's own Y, the raw sign S and the weights from (1).
Form the matrix

    B = mat(((q 1_J-lambda)/(1-lambda)) S Y)/sqrt(M).

This B is a real weighted table, not Q84's binary mask.
On every input ||B||_F<=3 sqrt(q) eventually, since
||q 1_J|| in normalized table norm is sqrt(q). Set H to
the next power of two at or above n^2 M^(1/64), and set

    L=16 q H,             l=q^4 H,
    U(B)=Id-(Id-B^T B/(16q))^L,       V(B)=B U(B).

Draw l independent fair sign vectors g of length d. Per
draw take **both** lists

    p=V(B) g,                    t=U(B) g.                    (7)

Round to mesh delta=2^(-n^2) and add fresh independent
triangular-root noise as in Q87 per entry, radius within
a factor two below 1/(n sqrt(d)). Write the results as
p',t'. Do not print the samples g, unperturbed lists,
matrix products or noise tapes. Emit the following vote at
the child address (x,y), with the usual Q84 correction at
the retained address:

    S(x,y) 2^(-8n) l^(-1) sum_draws p'[x] t'[y].              (8)

The sum uses **private lists** selected by public address
bits. The common raw sign is applied once at the end.
In particular (7) is not a request for private lookup
tables to be added to the shared bank. Below we compare
the actual joint list law; no comparison of noiseless
matrix products is assumed.

### A concentration bound on the weighted tables

Here is an elementary estimate for the two uses of sampling
without replacement. For a matrix with independent centered
entries bounded by A in magnitude and with second moments
<=A^2 p, on a specified support, one has

    ||Z||_op <= C n^2 A sqrt(1+d p)                           (9)

except with probability exp(-Omega(n^2)). Indeed expand
tr((Z Z^T)^j), j=n^2. A contributing closed alternating
walk has each of its e distinct edges at least twice, so
e<=j and at most e+1 vertices occur. Its expected product
has magnitude at most A^(2j) p^e. There are at most
(2j)^(2j) abstract patterns, and at most (2d)^(e+1)
assignments per pattern. Summing over e gives an upper
bound

    2d(j+1)(2j)^(2j) A^(2j) max(1,2d p)^j.

Apply Markov to the trace bounding ||Z||_op^(2j), with
a large absolute C. For a uniform subset of a support of
size D with specified count w, use independent indicators
of mean p=w/D first, then condition on count w. That count
is a binomial mode with mass >=1/(D+1). The extra factor
<=M+1 is harmless. Empty, full and zero subsets are
deterministic. Multiplication by fixed signs preserves
the proof.

In ordinary utility condition on the child fields and
raw release. Applying (9) to the uniform J, with
A=O(q/sqrt(M)) and p=1/q, gives

    ||B-X||_op <= poly(n) M^(-1/4)                            (10)

except with probability exp(-Omega(n^2)). In comparison
hold the raw record fixed in mode one, as in Section 2.
Write B0 for the neutral fit on this same record. The
decomposition after (3) holds entry by entry with the
additional signs S. For its centered part use (9) on K
with p=alpha=O_c(r/q) and A=O(q/sqrt(M)). For its mean
part use the Frobenius bound from (3). Since d r/q grows
as a positive power of M, we obtain

    ||B-B0||_op <= poly_c(n) M^(-1/4) sqrt(r)                 (11)

off the same type of exceptional set, including (2).
The matrix support and signs are arbitrary after the child
conditioning. This does not claim that the entries are
independent after conditioning on their count.

### Whole comparison

For either matrix C=B0 or C=X, the matrices
Id-B^T B/(16q) and its C counterpart are contractions with
nonnegative spectrum. Telescoping their L-th powers and
using

    ||B^T B-C^T C||_F <= (||B||_F+||C||_F) ||B-C||_op

gives

    ||U(B)-U(C)||_F <= 6 H sqrt(q) ||B-C||_op.

Also 0<=U(B)<=Id and U(B)^2<=H B^T B in positive semidefinite
order by the scalar inequality 1-(1-x)^L<=L x on [0,1].
Thus ||U(B)||_F<=3 sqrt(q H), and

    ||V(B)-V(C)||_F + ||B U(B)^2-C U(C)^2||_F
        <= O(q H) ||B-C||_op.                                (12)

For example split the second difference at C U(B)^2; use the
operator norm of B-C on the first term and telescope the two
U factors on the second.

At fixed full data couple the g's for the two calculations.
Since E gg^T=Id, the mean squared Euclidean difference of
all the unrounded lists together is

    l (||V(B)-V(B0)||_F^2 + ||U(B)-U(B0)||_F^2).

The two lists of a draw use the same g, but the squared
length of a concatenation has no mixed term. Apply Q87's
root-distance bound with radius 1/(n sqrt(d)) **per entry**,
then Cauchy-Schwarz, (11) and (12). The joint TV charge for
changing the fit is at most

    poly_c(n) sqrt(d l) H M^(-1/4) sqrt(r) + negligible
       <= poly_c(n) H^(3/2) sqrt(r) + negligible = o(1).

Here the mesh contribution O(n sqrt(d) delta sqrt(l d))
is negligible, and 3/128<1/10. The indicated radius is
for one coordinate, not scaled down again by sqrt(l).
This is why the accuracy calculation must average over
the added noises as well. With the neutral fit the full
generation on the supplied raw record is exactly the
postprocessing in Section 1. Bottom gap <=b0+o(1).

### Gain and second moment

For either input matrix define the comparison table
P(B)=B U(B)^2. Write

    P_hat = l^(-1) sum_draws p' (t')^T.

Conditional on B, without rounding its expectation is P(B):
the two independent centered noise vectors add zero to the
expectation of the outer product, and the same g appears
on both sides. Rounding causes at most poly(N) delta
Frobenius bias by bounded vector lengths. For any fixed
matrix W and fair independent sign vector g,

    E ||W g||^4 <= 3 ||W||_F^4

by the scalar fourth-moment expansion on each row and
Cauchy-Schwarz on row pairs. Here ||V(B)||_F<=3 sqrt(q),
||U(B)||_F<=3 sqrt(q H), and each noise vector has norm
<=1/n. It follows that E ||p'||^2 ||t'||^2 = O(q^2 H),
including rounding. Independence between draws gives

    E ||P_hat-P(B)||_F^2 <= O(q^2 H/l) + poly(N) delta.

By (10), (12), and the all-tape bounds on P,

    q E ||P_hat-P(X)||_F^2
        <= O(q^3 H/l) + poly(n) H^2 M^(-1/2) + o(1) = o(1).

In the analysis rescale (8) by sqrt(M) 2^(8n). Conditional
on J and child data, the requested image is uniform within
J even given the issued lists. Dropping the J indicator
therefore bounds the mean square of the resulting error
at that address by the preceding display. The ideal P(X)
is independent of J conditional on the child data. Its
rescaled relative first moment and second moment, before
averaging over those data, are respectively

    <X,P(X)>_F = sum_i x_i w(x_i)^2,
    ||P(X)||_F^2 = sum_i x_i w(x_i)^4,
    w(x)=1-(1-x/(16q))^L.

The second is at most the first. On the first floor(M^(1/64))
terms the loss from replacing w^2 by one is at most
2 floor(M^(1/64))/(exp(1) H)=o(1), since
x(1-w^2)<=2x exp(-Hx). Thus (6) yields first moment
>=v0-o(1) and second moment at most the first plus o(1).
The latter is bounded below by the squared first moment.
Consequently the Q85 squared signal divided by second
moment is >=v0-o(1); rescaling cancels in this ratio.
Use Q85 after this step just as in Section 1.

### Printing and scope

The entries of B are rationals divided by sqrt(M); hence
the powered matrices for U have rational entries. A common
denominator raised to L has poly(N) bit length. Exact
integer operations and square comparisons implement the
rounded lists in bounded poly(N) time. Every p has norm
<=3 sqrt(q d), every t has norm <=sqrt(d), and rounding
and the bounded noises preserve ample slack for (8) in
[-1,1]. Integer numerators of O(n^2) bits, sign extension
and O(log l) sum guard bits suffice. The final division
is a fixed dyadic shift. Q87's interval sampling charge
is poly(N) 2^(-n^2) over the whole construction.

For each draw, select the two list entries by disjoint
parity scans on the respective address halves, then
multiply the selected numbers. This costs poly(n)(m+d)
options per draw. Apply Q85 Section 4's conservative
l^25 bound **including** the copies of all draws for the
signed sum. Apply the raw sign and shift correction outside
that sum by conditional negation. Including every output
bit gives total price at most

    2^o(n) ( M^(1-gamma) + M^(4/5) + M^(1/2+25/64) ).

There is no l^25 multiplier on the raw sign or correction.
Thus any strict saving below min(gamma,7/64) is retained
before the two-leg scalar conversion. Small n can use the
original finite fallback. For a zero-energy component the
corresponding matrix term contributes zero; tied eigenvalues
need no choices by the issuer. The construction evaluates
only fixed matrix polynomials of its own known signed table.

**First open step.** Produce a raw release with the stipulated
comparison and either Q87 energy at the enlarged rank of
Section 2 or (6) for one sign program. The new lists (7)
implement a joint private transformation under that interface,
not an unconditional full publisher.
