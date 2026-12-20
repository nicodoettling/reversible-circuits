# Q52. A canonical program on incomplete lists via two tuple projections

20 December 2026. **Author proof, unconditional at the stated
scope.** [December B](plan.md), [Q51 Section 2](erased-translation.md).
Rightmost acts first. This strictly improves the r-1 projection
count as a sufficient exponent for large r. It does not establish
the requisite sizes for the arbitrary local rules in Q48-Q51.

## 1. Statement

A list of at most M public addresses specifies pairs (a_i,b_i) in
two disjoint public sets of total size D. The pairs need not fill a
rectangle and can repeat. The two indices are available via public
column controls. Assume D<=poly(M), M>=2. Write t_i in {-1,1} for
the desired signs. Suppose there exist real vectors p_a,q_b, in
any dimension, such that for a given positive integer B=poly(log M)

    ||p_a||^2, ||q_b||^2 <= B,     t_i <p_(a_i),q_(b_i)> >= 1.     (52.1)

There is a deterministic bounded poly(M) algorithm from the signs
and public list alone giving all those readings **exactly** with
O((D+1) poly(log M)) whole-product letters of the Q48 format. It
needs no vectors, margin oracle, hidden assignment or missing
entries. The issued length and syntax can be fixed from public
bounds and the list. Use a fixed padded default on a failed check.
When the hypothesis holds, every check passes. This includes an
empty list, handled separately by a constant program.

**Application to Q51.** Split the r parts in any two groups. Let
D be the sum of their numbers of distinct projected tuples on
the actual list. Use these two projections as the indices. Every
fixed Boolean predicate f works at price D poly(log M) for the
realizable tables: if the first group has u parts, associate to
a left tuple the unit vector for its u-bit label, and to a right
tuple the vector of all 2^u corresponding signs of f with the
right labels held fixed. This witnesses (52.1) with B=2^u. One
can minimize D over splits, in public tie order. Compute the
requested table T=f_E(X)+aV and run the algorithm only on T.
This gives exact ordinary utility and identical complete programs
on the two sides of the comparison. All tuple lists, indices and
selection controls are independent of T and shared across rows.

In particular, K=O(M^alpha) with alpha ceil(r/2)<1 suffices on
**all** lists, since D<=2K^ceil(r/2). On specific lists the size
may be much smaller. An arbitrary sparse list is not the same
as a complete array with missing values supplied by the compiler's
private labels: using those extra values could change the program.
Only the supplied addresses participate in the following proof.

## 2. A small rational matrix found from the signs

Number all D vertices. A Gram matrix X for (52.1) is positive
semidefinite, has diagonal <=B, and has Frobenius norm <=DB.
Take a symmetric A initially zero. Test the following conditions:

    A_jj <= B+1,          t_i A_(a_i,b_i) >= 1/2,       A+I >= 0,   (52.2)

where the last inequality means positive semidefinite. If a
condition fails, choose the first failure in a fixed order.
In the Frobenius inner product find a symmetric rational H of
norm <=1 with <H,X-A> >= 1/2:

* For a large diagonal entry use minus its coordinate matrix.
* For a listed pair use t_i/2 in both symmetric positions,
  zero elsewhere. The two index sets are disjoint.
* For a negative direction v of A+I use vv^T/(v^T v), whose
  inner product with A is less than -1 and with X is nonnegative.

For the third test, eliminate positive diagonal pivots of A+I in
index order by completing squares, checking for a negative diagonal
first at each step. If all diagonals remaining are zero, any
nonzero off-diagonal entry supplies a negative direction on the
two involved coordinates, by choosing their relative sign. Otherwise
the zero remainder passes. In a negative case set the eliminated
squares to zero by back substitution. This is rational arithmetic.
The successive Schur complement entries are ratios of minors of
the original rational matrix, by the block determinant identity.
The back substitution solves the eliminated principal block with a
specified right side, so the same determinant bound applies. With
the common grid below these bit lengths are polynomial by the
determinant expansion. Reduce fractions throughout.

Replace A by A+H/2, rounded symmetrically to the nearest multiple
of 1/(128 D^2 (B+1)), ties in fixed order. Before rounding the
squared distance to X decreases by at least 1/2-1/4=1/4.
The Frobenius norm of the rounding error is <=1/(128D(B+1)).
Inductively the pre-rounding distance is <=DB, so rounding adds
<1/8 to its square. Thus at most 8D^2 B^2 updates suffice, with
a final check; cap there even when X does not exist. During a
capped run each entry grows by at most one per iteration, so
the arithmetic bound also holds outside the promise.

At success, A+I has diagonal <=B+2 and the listed off-diagonal
margins of (52.2). Compute a factorization by the same positive
pivot algorithm, taking one square root per positive pivot.
Equivalently use L diag(d) L^T with permutation restored and
zero pivots omitted. Round every coordinate of L diag(sqrt(d))
to dyadic error <=1/(128D(B+2)). The sign and square of each
coordinate are rational, so comparisons with dyadic candidates
use rational squaring and a fixed tie rule. Start with interval
[-(B+2), B+2] and use a common number of bisections. This gives
rational vectors z_j of at most D coordinates, each of squared
norm <=B+3. By the triangle inequality and Cauchy-Schwarz, any
dot product changed by at most

    2 sqrt(B+2)/(128(B+2)) + 1/(128(B+2))^2 < 1/16.

The listed signed dot products are therefore >=7/16. Printing
the z_j themselves would still be too costly.

## 3. Deterministic short projections

Use a polynomial-size family of sign vectors e in dimension D,
whose signs are four-wise independent and unbiased under uniform
choice of a family index. To construct one, greedily choose D
binary vectors in dimension ceil(log2(2(D+1)^3)), avoiding every
sum of at most three earlier vectors, including the empty sum.
There are fewer forbidden vectors than choices and no nonempty
subset of size <=4 can sum to zero. Take signs from inner products
modulo two against one common uniform index. Pad z_j with zeros.

One projection stores the D numbers <z_j,e>. At a pair the
product of the two stored numbers has mean the dot product, and
second moment <=3(B+3)^2: for one vector z the fourth moment of
<z,e> is 3||z||^4-2 sum z_l^4 by direct expansion, then apply
Cauchy-Schwarz to the two squares. Let Q=256(B+3)^2. A vote
uses the sign of the sum of Q such products, ties fixed.
For Q independent choices the mean squared error of the average
from its expectation is <=3/256. An incorrect vote has squared
error >=(7/16)^2, so the expected weighted fraction of errors is
<=3/49<1/8, for **any** prescribed nonnegative weights of total
one. The probability calculation here is only for existence.

Given integer address weights, choose the Q projections in
sequence to minimize the conditional expectation of the sum
of weighted squared errors. Use the same tie order everywhere.
For each address the conditional mean square is the current
squared sum of centered products plus the remaining count times
the one-sample variance, divided by Q^2. Compute the moments by
enumerating the sign family. Thus a deterministic vote of
weighted error <=1/8 is found in polynomial time, even when
Q grows polynomially in log M. Only the rational z_j enter.

Start with unit weights. After each vote double the weights of
the incorrect addresses. Use the least odd T>=8 log2(2M) votes
(or round the logarithm up first). Total weight at the end is
<=M(9/8)^T. An address with at least half the votes incorrect
would have weight >=2^(T/2), which is larger by the choice of T.
Hence strict majority is correct at every listed address.
Weights have O(log M) bits. The fixed dyadic denominator and
all moments can be processed using polynomially many bits.

## 4. Representation and range of the result

Print the Q T projected values per vertex, not the Gram matrix.
Each value has O(log M) bits including its fixed scale: it sums
at most D dyadics of the stated precision and magnitude. The
address program reads the desired bits by public vertex-index
equality flags and XOR of disjoint hits. This costs D poly(log M)
letters per bit, with only poly(log M) many public index bits
and the ordinary public list preprocessing. Signed products,
sums over Q, sign tests and majority have bounded-fan-in Boolean
depth O(log log M) above these lookups: use parallel partial
products and three-to-two carry-save stages, then parallel
prefix carries. Enough high bits for the exact sums take only
O(log M) space. Conversion by the constant-state whole-product
rules in Q48 thus incurs only poly(log M) expansion. Bit order,
thresholds and padding are public. This proves Section 1.

The same argument permits an arbitrary *fixed public map* from
each address to a pair, not necessarily tuple projection. For
Q51 with K of order sqrt(M) the worst-case count for a balanced
four-part split can already be linear. No sublinear D or
low-cost substitute for these two index sets is proved in the
unrestricted case. The bound also does not extend by splitting
into three lists and assuming their trilinear products have a
positive semidefinite completion. That would be a different
premise, not part of this proof.

## 5. Varying the index maps, and a direct reversible application

There is a useful further result when **no single index pair**
has to suffice. This part is independent of the cryptographic
route. It uses [Q32](fixed-subcubes.md) and two-table sign votes
in the spirit of [the cylinder argument](review-q9-q11/cylinders.md).
Here each index can depend on all input bits. There need not be
coordinate blocks omitted by it.

**Scalar lemma.** Let a public list of M addresses have desired
signs t_i. Take a bank of poly(M) pairs of maps (a,b), computable
in poly(M) work from the public instance, with total range size
at most D per pair. Require a dyadic tau in (0,1] with
1/tau=poly(log M). Suppose for **every** probability distribution
w on the addresses some bank pair admits unit-ball vectors with

    sum_i w_i t_i <p_(a_i),q_(b_i)> >= tau.                        (52.3)

The pair and the vectors can both depend on w. Then one can
deterministically compute poly(log M) votes of the form

    A(a_i) B(b_i),                A,B sign tables,

with strict majority t_i at every address. Only given indices,
the bank and the desired signs are used. In particular (52.3)
holds if t has signed margin >=1 under a real sum of two-table
products of total absolute coefficient weight <=1/tau, since
one summand gives the correlation under w, absorbing its sign.

**Constructing a vote.** Try each pair. Use the same matrix
algorithm as Section 2 with B=1, replacing the pairwise tests
by the single requirement

    sum_i w_i t_i A_(a_i,b_i) >= tau/2.

Here A is the working matrix, not the sign table. The weighted
sum of the former symmetric test directions has norm <=1 and
progress inner product >=tau/2 on a failure for a feasible pair.
The diagonal and semidefinite directions still work. Take step
tau/2, multiply the grid spacing by tau^2 and the update cap by
1/tau^2, rounding the cap up. The same proof gives squared
decrease >=tau^2/8. Scale the dyadic precision error of each
factor entry in Section 2 by tau as well. Thus the rational z
have squared norm <=4 and weighted signed dot product >=tau/4.

For e of Section 3 write g_j=<z_j,e>. The expected signed weighted
product between the two lookup sides is >=tau/4. Clip both sides
at H=256/tau in absolute value. For each pair the change in
expected product is at most 32/H: one tail, for example, costs

    E |g_a g_b| 1[|g_a|>H]
      <= sqrt( E[g_a^4] E[g_b^2] ) / H <= 16/H,

and clipping both preserves signs and decreases magnitudes.
Thus some e has clipped correlation >=tau/8. After dividing both
sides by H the values are in [-1,1]. Each side is an average of
sign tables by thresholding at a common uniform point of [-1,1].
Use independent thresholds for the two sides. Enumerate the sign
family and the finitely many threshold intervals on each side.
One pair of tables therefore has correlation at least

    nu = tau/(8 H^2).

Keep the best actual correlation over all trials. Neither the
vectors from (52.3) nor real random thresholds are required.

**Combining votes.** Starting at unit weights, normalize them
for the next vote, then multiply each unnormalized weight by
1-(nu/2) t_i A(a_i) B(b_i). The total decreases by a factor
<=1-nu^2/2 per round. After T votes, an address with at least
half incorrect has weight >=(1-nu^2/4)^(T/2). Since this is
>=exp(-T nu^2/4), whereas the total is <=M exp(-T nu^2/2),
any odd T>=8 ceil(log2(2M))/nu^2 suffices. Use the first such
odd integer. Rational bit lengths remain polynomial. This
proves the lemma. The weighted objective and clipping need only
the two-table case; there is no trilinear inference.

**Direct comparison B.** Fix rational 0<eta<1/8 and use the
cosets of [Q32 Section 1](fixed-subcubes.md), with
z=floor((1/2-eta)n), M=2^z. Allow a poly(N) publicly enumerable
list of choices of live spaces and coordinates in each direction,
including for example one prescribed choice. They and the bank
may depend on the endpoint table, not a particular spelling.
Assume for some choice in each direction, in each coset and for
each output bit separately:

1. Each bank pair used has total range size D<=2^(z-eta n);
   indices in [D] have known whole-product bit programs of
   length poly(n). The bank can have poly(N) pairs.
2. The sign of this bit satisfies (52.3) at inverse-polynomial
   tau in n (take a fixed common lower bound).

Then a deterministic bounded poly(N,s(n)) sampler gives the
**identical full positive NCT word** on any spelling of a
qualifying permutation, public eventual length
2^floor((1-eta/64)n), no additional wires, exact on every
tape. It has zero comparison gap including unequal spellings
and any number of fresh calls. No claim for general endpoints.

Indeed M=N^Omega(1), so all bank searches are polynomial in M
at fixed eta. The scalar lemma gives poly(n) lookups per bit per
coset. To test an index against a fixed entry use a balanced
AND of its O(n) known bit programs and negations. A lookup
is the parity of disjoint hits. Multiplying two signs and taking
majority of poly(n) votes above those lookups costs poly(n)
overhead under the same five-state conversion. The combined
length plus count in each direction is bounded by

    poly(n) 2^(n-z) (1+D) <= poly(n) 2^((1-eta)n).

Try the stated choices with common tie rules, verifying on
every address, so (32.1) applies. Q32 Sections 2-4 now give
the assertion, including the small-n and fallback conventions.

For example, inverse-polynomial signed margin of a polynomial
average of products of two hidden lookup tables suffices. Each
term can use a different pair of known nonlinear index maps,
each reading all the z bits. More generally, if the maps split
a public query into two indices and the answer depends on only
O(log n) unknown bits attached to each index, the two-index
witness of Section 1 has squared norms polynomial in n, hence
after scaling meets (52.3) for that query rule. It is the
**number of distinct indices** and the price of implementing
the maps, not a need to infer these unknown bits, that limits
this application.
