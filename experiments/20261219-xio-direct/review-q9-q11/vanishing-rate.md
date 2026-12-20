# Q86: rate audit, sampling outside a protected part and private weights

20 December 2026. **Keep, conditional at internal proof level.**
[Checkpoint](vanishing-rate-checkpoint.md). [December B](../plan.md),
N=2^n, rightmost first, same wires, complete positive words and
enlarged nonuniform poly(N) comparisons. I find no blocking
issue in [Q86](../vanishing-rate.md). This checks compiler
reductions, not any underlying assumption. No security testing.

**Advance.** Sections 2-4 remove the separation n^2 r/c=o(1):
the comparison can be at **c=r itself**, or anywhere from r
to a fixed c_max<1/2. Use a polynomial-in-n ratio of parent
to leaf rows, leaving all exponents unchanged. Section 5
constructs an additional protected operation: select confidence
weights using the actual supplied input, for o(1/r^2) balanced
predetermined classes at fixed signal and slack. The raw leaf
still needs its own comparison and signal; neither is a new
premise.

## 1. Audit of Q86

**Width and rates (lines 16-47).** In [the two-leg proof](plain-iid.md)
the zero column with coefficient one gives L=k^2+k+1.
The mask has k free bits, and the final W adds one column, so
D0=k^2+2k+2. The two-leg argument only needs positive-power
k, the same stated width-k ordinary term at M samples, and the
price gap D0=o(M) by a fixed power. At fixed kappa the width
D=4^l D0 is M^(2 kappa+o(1)), with M,N polynomial in k
uniformly on the specified h range. This uses the ordinary
term at the indicated parameters, not a transfer between
different widths. Direct expansion gives t=3p+O(p^2) and
r=6p+O(p^2). Thus 2t=o(1) in the marked proxy and c=n^3 p
meets (86.1). Rounding M^(-sigma) within a constant factor
works when kappa/2>sigma. The endpoints kappa=0 and 1/2
are not covered by this argument.

**The tilt (49-123).** Write g=c/(n^2 r). Then L^2/n =
min(sqrt(n),g^(1/4)) tends to infinity and L^2 sqrt(r/c)
is at most g^(-1/4). Both Br and Mc are exponentially large
in n. At the two weights in the window, substitution gives

    mu-Mc = (w1-Br)+(1-2h)(w2-Br).

The shifted window is thus wide enough for a two-sided
Bernoulli tail exp(-Omega(L^2)) including at its edges.
This and the parent tails are negligible in N. The use of
a full permutation after masking makes the count sufficient
for the pattern law. In particular leaving a half untouched
does not impose a fixed set of child addresses.

Tilting gives Pr[J=j]=G(z) z^(-j) Pr_z[J=j] with the same
positive tilt on the two laws. Adding B-w1 deterministic
zero trials to (86.2) is essential for the stated M-term
Jensen bound. The exponential upper bound works also at
z<1 since its exponent is bounded in absolute value by
O(L^2 sqrt(r/c)). The comparison tilted binomial is at its
integer mean j. An upper bound on the other tilted mass
is the maximum atom of its independent B-w2 binomial
summand, not necessarily its own mass at j. Since w2/B=o(1),
h_z=(2+o(1))c and x=(1+o(1))c, the two relevant variances
are asymptotic. Both mode distances from the respective
means are <=1, so Stirling's relative error is uniform
as asserted. Only the upper ratio is needed. This calculation
does not require any lower bound on the central mass of J
at an individual count.

**Embedding (125-173).** Numerators, denominators and
convolutions have poly(N) bit descriptions. To implement
thresholds with radicals, comparisons to the equivalent
nonnegative integer-power inequalities suffice. At a fixed
mask and permutation the matrix transformation maps the
parent affine fiber bijectively to the child one. The
conditional sampler of [Q84](../protected-rows.md) therefore
needs no extra matrix likelihood. The gate on j affects
both endpoints the same way. Multiplying the acceptance
gap by A0 recovers the *central signed submeasure*, without
rejection loops, conditioning the leaf gap on a weight or
assuming anything about its sign. The omitted contribution
costs at most the tail for a [0,1] test. Apply the public-tape
rules of [Q83](../parity-reader.md) Section 6 also to the
conditional draws. The loss is (1+o(1)) beta plus negligible,
which is <=(1-eta)u+o(u) for the fixed eta of Q86. The
unconditional ordinary first and second moments in I are
unchanged because B has zero rows there before permutation.
[Q85](../weighted-parity.md)'s fixed K uses only polynomial
proof sizes. With two parts it suffices to have
25 K a < min(gamma,1-2 kappa). The stated smaller choice is
safe, and the scalar saving is any strict value below half
the remaining exponent before the separate outer handoff.
These are conditional claims for general sources.

## 2. A sampled bottom transformation

Here is a different sufficient parameter range for the **same**
weighted reader (with dimensions as qualified next):

    r <= c <= c_max < 1/2,       T=2^ceil(12 log2 n).

Use m leaf rows and H=m T parent rows, preserving the Q86
k,D_i,r, l and n. There are two ways to arrange the counts.

* To keep exactly M samples in the prescribed ordinary term,
  use H=M and m=M/T. Require the Q85 leaf task at m rows
  and width D, with m in the price and utility powers.
* To keep exactly the Q86 leaf dimensions use m=M and H=M T.
  This version explicitly uses the same ordinary width-k
  premise at **H samples**, still polynomial in k. It is
  not inferred from a bound restricted to M samples. Run
  the two-leg and Q80 construction with H rows: the original
  coverage lower bound only improves, all union counts use
  H, and H=2^(b+o(n)). All extra factors are polynomial in n.

The first version needs no extra samples at all; the second
keeps the original leaf task even at c=r. In either version
all dimensions below are integral eventually. Retain the
same proof elsewhere through the lifts of Q83-Q85 on H rows.
Replace only the last transformation. Take T^2 equal parts
of size x=m/T. For one such part I put

    y=H-x,        d=m-x,       s=(m c-x r)/d,
    h=(s-r)/(1-2r).

Here s>=r, h>=0, and h<1/2 eventually because c_max<1/2.
At c=r we have s=r and **no masks**. Use two parent weights
as in Q84:

    |w1-x r|<=n sqrt(x r),    |w2-y r|<=n sqrt(y r).             (V1)

All these means are exponentially large. The root violates
(V1) in any part with probability <=4 T^2 exp(-n^2/3).

Select all x rows of I and a uniform d-subset of its complement.
Let S be the restriction to these m rows in fixed order.
With A the H by D input matrix at this level, use

    A'=P(S A+B) Q^(-1),     z'=Q z + V.

Here B has zero rows on I and independent uniform mask rows
with probability 2h on the selected outside positions, zero
otherwise. P uniformly permutes all m selected positions,
Q is independently uniform invertible, and V is the usual
fresh released uniform shift. All choices of S,P,Q,B and
the bank are public, independent of z, and reusable. Invoke
the m-row leaf at A',z'. For j in I use its image and the
usual sign correction from A' V; never ask it to answer at
an omitted row. Precomposition into the parent bank can
totalize every unused address at a fixed index.

At an ordinary uniform A, A' is uniform independently of the
transform because S selects distinct rows. V uniformizes the
input. The uniform permutation gives the entire leaf address
law at each requested j. Hence the two ordinary moments are
preserved, as in Q86. No average is taken over omitted query
locations. In particular there is no x/H factor on utility.

## 3. Count domination by elementary binomial ratios

In the comparison keep the parent pattern f fixed subject
to (V1), as well as d0 nonzero and the neutral input. Let
D be used for width only; denote the number of selected
outside ones by U. With J the child weight we have

    U ~ Hypergeom(y,w2,d),
    J | U = w1 + Bin(U,1-h) + Bin(d-U,h).                        (V2)

The binomial summands are independent. For every function
0<=g<=1 on child counts the following bound is uniform:

    E g(J) <= (1+O(n^2/sqrt(T))) E g(Bin(m,c))
                         + exp(-Omega(n^2)).                     (V3)

Here is a proof retaining the **multiplicative** estimate also
when c=r. Write b_(l,p)(a) for the mass of Bin(l,p) at a.
For l p and l(1-p) exponentially large, p bounded away from
one, and |a-l p| <= C n sqrt(l p), the logarithm of the mass is

    -log(2 pi l p(1-p))/2 - (a-l p)^2/(2l p(1-p))
       + O_C((n+1)^3 / sqrt(l p)).                               (V4)

This follows by Stirling on the three factorials and Taylor
expansion of the binomial relative entropy at p. The third
derivative on the interval is O(1/p^2); the log prefactor
changes by O(n/sqrt(l p)). Every use below is on such an
interval, including the smallest permitted c.

**First change.** For |i-dr|<=n sqrt(dr) use the identity

    Pr[U=i] / b_(d,r)(i)
         = b_(y-d,r)(w2-i) / b_(y,r)(w2).

This is just conditioning a binomial sample on its total.
The centered deviations on the right are (w2-yr)-(i-dr)
and w2-yr. Their standardized values differ by O(n/sqrt(T))
since d/y<=1/T. The log ratio by (V4) is O(n^2/sqrt(T)),
including the O(1/T) change of normalization. The probability
outside this i-window under U is exp(-Omega(n^2)): in the
conditioning identity the binomial tail is divided by
b_(y,r)(w2), which alone could lose too much. Instead use
the **without-replacement** tail about d w2/y. For clarity,
the exponential moment at any real lambda of sampling d bits
without replacement is at most (1-w2/y+(w2/y) exp(lambda))^d.
The left side is the average d-fold product of distinct
population weights exp(lambda bit); replacing any two
weights by their mean at fixed sum increases this average
or leaves it unchanged, by expanding the terms containing
neither, one or both. Iterating pair averaging to the common
mean gives the inequality. The usual two binomial Chernoff
tails now apply; |d w2/y-dr|<=n sqrt(dr)/sqrt(T). Thus
one may replace U in this upper bound by Bin(d,r), paying
the indicated relative factor and an additive negligible
tail, also through any nonnegative kernel in (V2).

**Second change.** Under this replacement J has the law of
w1+Bin(d,s), since r+(1-2r)h=s. Denote its mean by mu.
Then

    |mu-m c|=|w1-x r|<=n sqrt(m c)/sqrt(T),
    d s (1-s) / (m c (1-c)) = 1+O(1/T).

Indeed s-c=x(c-r)/d. At |j-mc|<=4n sqrt(mc) the centered
standardized deviations for b_(d,s)(j-w1) and b_(m,c)(j)
again differ by O(n/sqrt(T)), so the log ratio has the
same bound by (V4). The shifted binomial has negligible
tail by its mean estimate. This proves (V3), including all
noncentral mass. The estimates use c>=r, not r/c=o(1).

## 4. Full context, not only count transfer

Given j from a supplied child record, first reconstruct the
public masks and injection, using only stipulated comparison
data. Draw U and the number of final ones from its U positions
with masses given by the hypergeometric probability and the
two binomial masses in (V2), constrained to the supplied total.
Pick the selected rows uniformly with that U from the parent
ones and zeros outside I. Pick the final ones uniformly in
each of these two selected classes. On I keep the fixed
values. This specifies the required mask parity. On an
outside flip mark with certainty, and on a nonflip mark
with probability h/(1-h); at marked rows sample uniformly
with the required parity against d0. For h=0 no flip has
positive mass. Use P uniformly sending this intermediate
pattern to the supplied one and Q uniformly taking d0 to
the supplied d'. Return a common test value on unsupported
counts.

Now set S A=P^(-1) A' Q+B. Fill all omitted rows independently
and uniformly at their prescribed parity against d0. At any
fixed public transform every admissible A' has exactly
2^((H-m)(D-1)) completions in the parent fiber. Thus there
is **no matrix likelihood correction**, including when
several other parts later need the completed A. Reconstruct
V from the supplied neutral z' and z, not from either selected
response. Use the actual supplied bank and all the conditional
public tape rules of Q83. Draw all other branches and other
uses on their proper matrices as in Q84. Every count table
and conditional draw above has polynomial description and
bounded generation in N. Use cumulative rounding and a total
poly(N) 2^(-n^2) charge.

For the comparison take g(j) to be the absolute conditional
acceptance difference of this completed test at count j.
Given the count, the pattern is uniform by the final P,
and the difference image d' and neutral input have their
usual laws. The average of g under Bin(m,c) is <=beta:
a nonuniform test may hardwire one orientation bit per
count and complement the completed Boolean observation
as needed. This is poly(N) advice on a disclosed variable,
not a bound at a fixed count. Alternatively, as in Q86
compute exact mass ratios and thin the dominated submeasure
in the two count changes above. Thus (V3) gives a bottom gap

    <= (1+O(n^(-4))) beta + exp(-Omega(n^2)).                     (V5)

All other lifts use the original two-weight labels on H
rows until this bottom change. In particular the incident
edge sampler of Q54 still receives a full parent of the
appropriate dimensions. Keep q=T^2 part copies in a fixed
telescope, not an independence product. At the root, fixed
data are hardwired before averaging the constrained matrix
and other calls use that same matrix. The number of parts
is poly(n); the resulting price and proof size retain the
Q86 bounds. This works also with the varying margin and
smaller carry cost of [the weighted review](weighted-parity.md)
Sections 4-5, substituting 1-2 kappa for 1/5. In that case
the initial relative error O(n^(-4)) multiplied by K=o(n)
is o(1), which suffices without little-o at order n^(-4).
There is no use of a decision premise at a selected matrix,
or of an issuer that knows the comparison pattern.

## 5. More private confidence weights from supplied answers

Here is a separate **implemented protected step** compatible
with either Q86 or the sampled transformation above. It
extends the class construction of [the Q84 review](../binary-route/protected-rows.md)
Section 6 for predetermined classes. In this section m is
the leaf row count and x the retained count, so x=m/2 in
Q86 or m/T in Section 2 above. Use fixed 0<eta<1 and a
positive public bound u>=m^(-a) as in Q85. Use slack for
eta/2 rather than eta when choosing the amplification K
and the allowed a. Alternatively use any smaller fixed
loss of margin by increasing the constant below.

**Sufficient raw release.** Suppose a single sign table S
is specified by a short raw program with the ordinary bank
and joint comparison beta<=(1-eta)u, but *without* any
orientation or weight. Split the leaf addresses into L
fixed balanced classes (sizes differing by at most one),
independent of the matrix, input, transformations and raw
program. For the ordinary iid leaf draw define

    X_i = S_i (-1)^(A' z')_i,
    g_l = average of X_i on class l,       p_l=class size/m.

Require only

    w = E sum_l p_l g_l^2 >= u,      L r^2=o(u^3),
    x r/L >= 2^(Omega(n)).                                      (V6)

Take all class indicators as public lookups at their full
price. Require L<=m^(1-gamma) up to subpower factors, or
adjust gamma to cover the L extra choices. This is a task
on the raw issuer, not a claim that the comparison alone
gives (V6). For u constant any L=o(1/r^2) fits the two
additional conditions of (V6), since r=m^(-kappa/2+o(1))
and kappa<1/2. For instance L of order r^(-3/2) works
with a positive price saving. For u=m^(-a), fixed powers
strictly below kappa-3a suffice where positive.

**Algorithm.** Let J be the image of the protected rows in
the final permutation. Compute each g'_l like g_l but over
the class intersection with J; use zero for an empty class.
Use the actual supplied input and raw table. Independently
for each l, with D_* the least power of two >=64/(eta u),
draw

    N_l ~ Bin(D_*, 1/2+g'_l/4),      H_l=2 N_l/D_*-1.

Release only the signed dyadic H_l's in addition to the raw
program. At a retained query use its class weight times the
raw sign and the usual shift correction. Do not release the
private calibration tapes, agreement strings or g'_l's.
The draws are finite rational, bounded by poly(N), with
interval rounding as before. Read each weight bit by one
parity over class indicators with private constant choices;
the sign correction uses the raw sign once up to poly(n)
copies. The cost over all bits is poly(n) times the raw
price plus poly(n) L. There is no copy per trial of the
binomial in the printed program.

**Moments.** At uniform parent matrix and fixed parent input,
J is uniform among x-subsets independent of the leaf matrix,
input, raw program and bank. The image of each fixed retained
query is uniform in J even after conditioning on J and these
leaf variables. This uses the fresh translation, uniform
permutation and the fact the raw leaf receives no protected
subset. The new weights use J but not the identity of this
query. For p'_l=|class l intersect J|/x put
w'=E sum_l p'_l (g'_l)^2. Cauchy-Schwarz at fixed full table
gives E_J p'_l (g'_l)^2 >= p_l g_l^2, so w'>=w. The relative
mean at each requested position equals w'/2 and the second
moment is at most w'/4+1/D_* by binomial variance. Thus

    squared mean / second moment
       >= w'/(1+4/(D_* w')) >= (1-eta/16)u.                      (V7)

The same calculation permits arbitrary raw private coins;
the square is inside their average in (V6). The moments are
ordinary input averages, not at a matrix selected by a pilot.

**Protecting the weights in the full comparison.** Under the
actual comparison transform, replace the parity references
of the second endpoint by the common **neutral** references,
using its actual raw response. At fixed raw record, class l
of protected size n_l has a change in its empirical mean of
magnitude at most 2 d_l/n_l, where d_l counts the protected
disagreements in that class. Use zero for 0/0. This bound
does not require any independence of S and the disagreements.

For Bernoulli parameters a,b in [1/4,3/4], the sum of the
two squared differences of square roots of probabilities is
at most 2(a-b)^2 by rationalizing. For independent products
these squared distances are subadditive by multiplication
of the affinities sum sqrt(P Q); TV is at most the square
root of the squared distance by Cauchy-Schwarz. Passing to
counts only contracts TV. Hence, conditionally, the complete
weight vector changes in TV by at most

    O(sqrt(D_* sum_l (d_l/n_l)^2)).                              (V8)

In the actual law, J is the uniform image of I, even in
the comparison, and given J its w1 protected disagreements
form a uniform w1-subset of J. This uses **predetermined**
classes. It is an unconditional statement before exposing
the matrix and raw response; (V8) was pointwise, so no
posterior uniformity given those data is needed. The chance
that some n_l < x/(3L) is negligible by the sampling tail
in Section 3 and a union bound (rounding of class sizes is
immaterial since m/L is exponentially large). Conditional on
such regular J each d_l is hypergeometric with mean n_l w1/x
and variance at most that mean by nonpositive covariance
of different draws. Both typical windows give w1/x<=2r.
Consequently

    E sum_l (d_l/n_l)^2
       <= O(L r^2 + L^2 r/x) + negligible = O(L r^2).

Taking expectations in (V8) costs O(sqrt(D_* L) r)=o(u)
by (V6). The known neutral parity signs are now sufficient
to produce all these additional fields on **either** supplied
raw record. Charge this change under the actual transform
first, then use the Q86 thinning or (V5) on the common
postprocessing kernel. No estimate of the disagreement set
is used by the issuer. All neutral coordinates are already
available to the comparison. The total bottom gap is
<=(1-eta)u+o(u). Using (V7), take u_*=(1-eta/8)u and
margin eta/2 eventually, allowing fixed slack for rounding
and strict price inequalities. The rest of Q85 applies to
this entire corrected vote. No iid comparison at the raw
level with extra private fields is postulated.

**Extension to adaptive partitions.** In fact the raw release
or its bank may designate a partition from a predetermined
family of balanced L-class partitions satisfying

    log(number of possible individual classes) = o(x r/L).

Use the chosen partition in (V6). Its designation and
evaluation must be determined by the raw comparison record
alone, without using J, the outside transformation, or
additional input-dependent choices. Charge its full reading
cost. The family need not be enumerated. The proof of (V7)
conditions on the leaf data first, so J is still uniform for
utility. In the comparison the image of the w1 disagreements
is marginally a uniform w1-subset of all m rows. For each
fixed possible class the protected size has mean asymptotic
to x/L and the disagreement count has mean asymptotic to
x r/L by the two-sided weight window. By the same
without-replacement tails, except with probability
exp(-Omega(x r/L)) **simultaneously** every such class has
size in J at least x/(3L) and at most 4 x r/L disagreements.
The family bound pays for the union. Thus (V8) has the same
cost even for a partition chosen using the raw response;
there is no independence assertion after that choice.

For example, with L a power of two, allow any surjective
affine map of the log2 m address bits to log2 L bits, selected
and specified in the raw record. All possible classes together
have log count O(n^2). Each indicator is a conjunction of
O(n) comparisons of affine parities. Charging all L scans
with row constants for matrix and bias choices costs
L poly(n) options, independent of how the raw procedure
selected the map. This does not allow unconstrained partitions
of a fixed cardinality with no bound on the possible classes.

**Scope.** Calibration uses every known truth bit in the
protected set offline, and only the noisy weights online.
An actual short raw release with the
required joint comparison and (V6), or an unrestricted
weighted issuer meeting the original task, remains open.
The separate ordinary scalar and outer terms, exact verification,
fallback and polynomial fresh-call requirements remain in force.
