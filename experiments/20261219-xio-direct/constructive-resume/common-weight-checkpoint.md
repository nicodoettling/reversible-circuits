# Q204 checkpoint: simultaneous dispersion and rival updates

Role 2 on 146675c with direct drafts. [Q204](../common-weight.md)
Sections 1-3 as of the ranking paragraph, [contract](../plan.md).
**Keep** the chart and the reduction to a block list, conditional
on the common-weight vote. No new premise, no claim of the vote
or the downstream whole-word assembly from those sections alone.
The optional implementation in Section 4 below changes the reached
weight laws; it is not needed for this verdict.

## 1. Conventions and result under review

Use n wires, N=2^n, a fixed polynomial source bound, rightmost
acts first, positive NOT/CNOT/Toffoli with distinct wires and
unordered controls. K=2^16, d=floor(n/K) or ceil(n/K),
M=2^d, B=2^floor(d/2), q=2^20, gamma=1/64. All claims are
eventual, in particular M>4(q+2), B>24 with many spares outside
the block. The input to a vote is the **table** with the label
chart applied on the left, its specified d wires and one rational
weight law. The parity u and the prediction need not be determined
until *after* this change. A polarity reversal is legitimate and
can also be printed with a NOT. The source promise is enlarged
by a polynomial independent of the answers; the rounds use
different charts on the original output, not on the preceding
chart.

The conclusion checked here is a table-only ranking with the
truth among q labels except O_q(n) N/B rows per block, whenever
all required votes succeed. This is not a literal menu of q
permutations. For K blocks the product list has at most q^K
entries and misses at most O_q(K n) N / min B inputs by union
bound. In particular with alpha=1/(8K), the raw error count is
<=N^(1-3 alpha) eventually. The Q112 application still needs
the prescribed physical readers, precompositions and genuine
candidate permutations. No inference from functional coverage
alone to deterministic B is used here.

## 2. Chart audit

For active rows write c_ab=sum_x v_x D_x(a)D_x(b) off diagonal,
zero on diagonal. The diagonal total A is <=1/q by taking
the maximum entry in each D_x. The off-diagonal mass is 1-A;
both marginals at z are <=p_z<=1/B. Consider the 12th moment
of W=sum_ab c_ab b_a b_b for independent symmetric signs. Group
the 24 endpoint slots by equal label. Each contributing partition
has only positive even degrees and no loops. In particular each
component uses at least two edges, **including** the case of two
oppositely oriented copies of a pair. With r components the mass
is <=B^(-(12-r)): in each component first expose one edge for
free, then each new edge with one fixed end, summing over the
other and ignoring any additional constraints. The choice of
which end to fix depends only on the partition. Equivalently
use backwards summation in that exposure order. Since r<=6,
24^24/B^6 suffices including the pattern count.

For each fixed nonzero u, composition with a uniform permutation
gives independent fair signs conditioned on exactly M/2 pluses.
The nonnegative **whole** 12th power permits division by the
probability of balance, >=1/(M+1). This does not require that
individual signed monomials have nonnegative expectation after
conditioning. In comparison with the actual chart use the
monomials instead: a product involves at most 24 distinct
images and has absolute value one. Total absolute coefficient
mass <=(1-A)^12<=1, hence TV M^-5 adds at most 2 M^-5 per u.
Since B^2>=M/2, the sum over u is O(1/M). No independence
across u is used. At the selected potential every |W_u| is
eventually <=gamma^2/32, and 1/q=gamma^2/256. Thus the
square-mean bound is even <=9 gamma^2/256. Taking the square
root **after** the v average gives (204.2), sufficient against
an arbitrary post-chart choice of the predictor H.

### Ordered tuples and cost

With k<=24 distinct arguments, k degree <=k-1 point indicators
on that set are obtained by multiplying separating coordinate
literals. Squaring a Boolean variable can be reduced to the
variable. Hence uniform squarefree polynomial coefficients
including constants induce independent evaluations on that
set. In the first shear pairs with equal second halves cannot
collide in the first half, and any remaining pair collides
there with probability 1/B. On no collision the second shear
supplies iid uniform second halves, not merely individually
uniform ones. Couple these to the ideal iid halves and, when
distinct, use the third shear for the iid first halves.
On failed steps generate the missing ideal samples separately.
Charging the two failures, then iid duplicate labels, bounds
one row's TV to uniform distinct tuples by

    r_k <= binom(k,2) (1/B + 1/(M/B) + 1/M).

Uniform distinct tuples are stationary even if a chart ranges
over only a proper subgroup. Maximal row-to-row TV <=2 r_k;
removing the common part of two starting laws bounds the output
TV by this times the starting TV. Thus after 16 triples TV
is <=(2 r_k)^16=O(M^-8), eventually <=M^-5. This includes
k=1 and odd d; independence of the *three functions* within a
triple and of the triples matters.

There are L<=48 d sum_(i=0)^23 binom(d,i)=O((d+1)^24)
coefficient bits. A block monomial toggle of bounded control
size has constant cost: for control count m>2 split off m-2
controls leaving two; use a borrowed bit with the m-2 controls
and use that bit together with the last two to toggle the target,
each twice. For m=3 instead split 2+1. Both resulting control
counts are <m and a temporarily unused wire is available for
each recursive call. Constant monomials use NOT. Thus the
chart is literal, positive and fixes the outside register
for every value of the borrowed wire. Read the shear order
chronologically, reversing it in the printed product.

For an explicit work bound, precompute c in O(N M^2)
rational operations. For each of <=2L conditional potentials
one can loop over <=M^24 ordered edge terms and <M parities,
and use 48 transfers with <=M^48 ordered state pairs per
transfer. For a state pair check the untouched half and
reduce the affine binary system on the remaining coefficients
of that shear. Inconsistent means probability zero, otherwise
2^(-rank). This includes repeated arguments within the shear.
Fixing a prefix of coefficient bits (not of evaluated tuple
images) preserves the inter-shear product structure. Thus
O(N M^2 + (L+1) M^73 poly(d+1)) operations suffice. One
can save a factor M by doing all parity readouts at the end.
The conditional mean before each fixing is the average of its
two conditional means, so fixed ties yield a deterministic F.

For bit costs take D the product of denominators of the
listed v and D_x entries on occupied rows. Then c has common
denominator dividing D^3, and a common denominator for all
conditional potentials divides D^36 2^L. For partial transfers
allocate the dyadic budget once per **shear**, since the
probabilities are conditional on fixed coefficient bits and
use disjoint randomness. Numerators of nonnegative masses
are bounded by their denominators; allowing signed terminal
sums and unnormalized term accumulation costs at most another
O(log M) bits in the exponent count of the enumerations.
All integers have polynomial bit length in N. This construction
does not enumerate 2^L words. It uses no random approximation.

## 3. Multiplicative weights

Let y_x be the original label, v the trimmed row marginal and
D_x the conditional law of a uniform member of the rival set S.
At a positive row,

    D_x(z)=Pr[z in S | x]/q <=1/q,
    Pr[z in S]=q p_z.

Thus a ban removes at least the claimed fraction of surviving
mass even before deleting rows with y_x=z. A row deletion
at v_x>B/N removes more than B/N. Renormalize for the tests,
but use the original unnormalized weights in the mass proof.
After a updates of the deletion count (rows), c bans and t
payoff rounds, while some expert survives, total mass L_t obeys

    (1-eta)^t <= L_t
       <= exp((q+1)n-a B/N-c/B) (1+eta)^t.

This holds at intermediate deletions. At the first crossing of
either quarter threshold the number of lost rows is at most
N/4+1+(M/4+1)N/M<N, by balanced y_x. Some row still has all
q-subsets of its unbanned nontruth labels, so the lower bound
is valid *at* that putative crossing. Since t<=T=O_q(n),
a B/N+c/B=O_q(n) contradicts either crossing eventually.
Each deletion is permanent and there are at most N+M.
The row loss is <=a+c N/M=O_q(n) N/B, using B^2<=M.

Let delta=gamma/4, eta=delta/4 and
T=ceil(64(q+1)(n+1)/delta^2). The query weight
w=(1-gamma/16)v+(gamma/16)Uniform is in the Section 1 interval
including v_x=0. Changing w to v loses at most gamma/8 in
a signed mean. Thus E g >= (7 gamma/8-gamma/4)/2
=5 gamma/16 >=delta. In this calculation H depends on x
but is fixed across all S at x; taking an absolute value
*inside* the v average in (204.2) is crucial. A surviving
expert has had all T updates since none were reintroduced.
Its mass if sum g<=0 is >=exp(-eta^2 T), whereas the total
is <=exp((q+1)n-eta delta T). The strict contradiction uses

    (eta delta-eta^2) T >= 12(q+1)(n+1).

There cannot be q distinct never-banned rivals of score at
least the truth, even by equality. This proves the claimed
ranking with any deterministic order within ties. No claim
about a rank-one answer is implied.

With common denominator (2 q den(eta))^t all per-expert
weights are positive integers after scaling, with O_q(n)
bits. Summing over <=N M^q choices, conditioning, dividing
by q and mixing with the floor still use O_q(n) bits per
entry. Trimming tests use the current sums, not products of
successive normalized weights. Even naive finite scans are
polynomial in N at fixed q. None of the experts is a gate.

## 4. Optional product version with fewer arithmetic operations

For a vote guaranteed on *all* Section 1 laws, the following
variation replaces explicit q-subsets by per-label factors.
Let a_z=H(x)(b(y_x)-b(z))/2 in {-1,0,1} at the given row.
For each surviving expert multiply instead by

    product_(z in S) (1-eta a_z/q).

Its logarithm lies between -eta g - eta^2/q and -eta g,
since g=sum_(z in S) a_z/q. Its mean multiplier is at most
1-eta delta+eta^2 by exp(-eta g)<=1-eta g+eta^2 for
|eta g|<=1/2. For the deletion proof use exp(eta) as an
upper multiplier and exp(-eta-eta^2/q) as a lower. The same
O_q(n) conclusion follows. For ranking replace the exponent
gap by eta delta-eta^2-eta^2/q >=delta^2/8, still sufficient.
This proves the same statement with the same T.

Store t_xz, the product of the individual rational factors
for an unbanned z other than y_x. On an active row form

    E_x(X)=product_z (1+t_xz X) mod X^(q+1).

The X^q coefficient is row mass. For participation of z
use t_xz times the X^(q-1) coefficient after division by
1+t_xz X, possible by a length-q recurrence at constant
coefficient one. Normalize as before. This is exact because
a label ban simply drops that factor for all surviving rows.
Rebuilding costs O(N M q) arithmetic per trim or round,
hence O((N+M+T) N M q) besides charts and votes. If the
factor denominator after t rounds is D_t=(q den(eta))^t,
the degree-j coefficient denominator divides D_t^j;
the additional count costs <=j log2 M bits. Thus even the
new query laws have O_q(n)-bit entries. This implementation
does not in general visit the *same* calls as the original
linear update. Do not use it to transfer a vote guaranteed
only on the original trajectory.

**First open step here:** positively construct a literal H
and nonzero u on each necessary common-weight block call.
The dispersion proof gives no predictor by itself. See
[one exclusion](common-exclusion.md) for a sufficient
one-sided predictor and a table construction on a subclass.
