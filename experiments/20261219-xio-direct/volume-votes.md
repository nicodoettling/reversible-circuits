# Q71. Overlapping signed votes charged by volume

20 December 2026. **Author proof of an unconditional restricted
compiler**, [December B](plan.md). Use [Q70](abstaining-votes.md)
with a deterministic weighted choice instead of the random set T.
The rules below need not be supplied. Unlike the OR in [Q33
Section 4](adaptive-trees.md), they can disagree, signs may cancel
and the threshold need not be given. Unlike the total coefficient
budget in [Q52](tuple-margin.md), the coefficient here is charged
only where the rule participates. This does not show that every
polynomial-size computation has such a representation.

## 1. Endpoint criterion

Fix a rational 0<delta<=1, a=delta/8, tau=a/40000. As usual
N=2^n, arbitrary polynomial bound on n-wire positive NCT inputs,
rightmost first. For each of the 2n scalar signs t(x)=(-1)^f(x)
of P and its inverse independently, suppose some finite sum

    L(x) = sum_i c_i 1[x in U_i] A_i(x on J_i) B_i(x on K_i)

has

    sum_i |c_i| |U_i| <= N 2^(tau n/8),
    sum_x max(0, 1-t(x)L(x)) <= N 2^(-8 tau n).                  (71.1)

Here U_i is a coordinate subcube with arbitrary fixed bits. Among
its free positions, **each** of J_i, K_i omits at least delta n
positions. The two sets of omitted variables can be disjoint;
their union need not have any relation across rules. The two
tables are arbitrary signs, and c_i arbitrary real numbers.
A constant threshold may use a signed full-domain rule. One
can even use inner products of unit-ball vectors on the two
lists in place of products of signs. No bound on the number of
summands, no positivity, and no small worst-point overlap are
needed. The second bound is on *hinge loss*, not merely the
number of errors of a score of unbounded magnitude.

For example, each point may belong to as many as
floor(2^(tau n/8)) active subcube rules, each casting one
unweighted vote given by XOR of two arbitrary bits depending on
different proper subsets as above. Strict majority everywhere
suffices. A bound on **average** participation suffices as well.
Rules with many fixed positions can have very large *total*
coefficient mass: partitioning by the first n-ceil(delta n)
bits already gives that many independent choices in the exponent
with volume sum N. No such partition needs to be found.

**Conclusion.** An endpoint-only deterministic algorithm computes
a common positive word of eventual length 2^floor((1-eta/64)n)
for eta=tau/32 on the same n wires in bounded poly(N) work.
Its gap is zero on this class for both unequal and equal lengths,
both sources given, and any number of fresh calls.

## 2. Restricting the rules

Use the h=floor(3n/8) live variables and D=2^h of Q70; put
z=floor(a n), d=floor(tau n), r=2^(-d), theta=2^z/D.
In one orientation try all h-subsets as live coordinates.
For the proof only take fixed witnesses of (71.1). On a
uniform h-subset drop each term unless both omitted sets
retain at least z live positions. The probability of dropping
a fixed term is <=2(n+1) exp(-delta n/32) eventually. Indeed
select independently at rate h/n, then condition on the size
(a mode). For a set of size s>=delta n, the probability of
<=s/8 hits is at most
exp(s/8) (1-(h/n)(1-exp(-1)))^s by exponential Markov.

Removing a term increases total hinge loss by at most
|c_i| |U_i|, also for the vector option. Some common h-subset
therefore has total loss over the n signs <=N 2^(-6d) eventually.
Total absolute volume is still <=n N 2^(tau n/8). Restrict to
each setting of all nonlive variables. Both sums are additive
over settings. In any surviving term the residual subcube has
at least z free positions omitted on each side. Choose z of its
free positions with at least floor(z/2) omitted by each: select
floor(z/2) in one omitted set, then that many unused in the
other and fill any last position. Pin the remaining free variables
in all possible ways. This preserves the score and total volume,
with each new term supported on exactly 2^z points. Each of its
two tables now sees at most ceil(z/2) bits.

Call a scalar problem good if on it the remaining loss is at most
D 2^(-2d) and the volume at most D 2^(d/4). Count the bad ones
including the whole D points in each: their total charge is at most

    N 2^(-4d) + n N 2^(tau n/8-d/4) <= poly(n) N 2^(-d/8).

We never identify the good problems using the witness. The algorithm
below attempts each scalar problem with a fixed price cap and
verifies the entire output. On failure it uses a literal table.

## 3. Finding an active vote

At any Q70 weighting w (cap 1/(r D)), weighted signed score
on a good problem is at least 1-2^(-d)>=1/2 by the loss bound.
As every term has volume 2^z, total coefficient mass is at
most 2^(d/4)/theta. Absorbing coefficient signs, one individual
term has weighted correlation including its activity flag at least

    theta 2^(-d/4)/2.

Enumerate coordinate z-subcubes on the h bits, and two subsets
of at most ceil(z/2) of their free positions. This has only
2^O(n) choices. On any such support U, use weights

    w'_x = w_x r/theta     for x in U.

Their sum is <=1 by the cap. On the promised choice there are
unit-ball vectors with weighted signed inner product at least
2^(-5d/4)/2 >= nu=2^(-ceil(3d/2)) eventually. For the ordinary
two-table case these are one-dimensional signs.

Use the rational Gram calculation of [Q52 Section 2 and its
weighted extension](tuple-margin.md). More explicitly, on two
disjoint lists of the table indices use diagonal budget 1,
relax it to 2, test A+I positive semidefinite and require
sum_(x in U) w'_x t(x) A_(j(x),k(x)) >= nu/2.
The weighted symmetric test direction has norm <=1 even for
this subprobability. Use update step nu/2 and the grid there
refined by nu^2. The squared distance to a feasible Gram matrix
decreases by at least nu^2/8 each failed iteration after rounding.
Use the fixed cap 8 times the squared matrix dimension divided
by nu^2, testing once more at the end. Q52's projection to
dyadic vectors with precision refined by nu gives vectors y_j
of squared norm <=4 and weighted signed dot product >=nu/4.
Here 1/nu is polynomial in N, sufficient for this **offline**
operation; we will not print Q52's large majority on these vectors.

## 4. Deterministic rounding with only polynomial loss in n

Independent fair signs e on the vector coordinates give
g_j=<y_j,e> and E[g_j g_k]=<y_j,y_k>. Write m for the total
number of indices and pad the vectors to m entries. Consider

    sum_(x in U) w'_x t(x) g_(j(x)) g_(k(x))
             - 8m sum_j (g_j/n)^(2n).

This has expectation >=nu/8 eventually. Indeed
E[g_j^(2n)] <= (2n-1)!! ||y_j||^(2n) <= (8n)^n:
every surviving index tuple in the expansion has paired equal
indices, all such terms nonnegative; overcount by all pairings.
Thus the expected subtraction is <=8m^2 (8/n)^n=o(nu).
Fix the signs preserving or increasing the objective by
conditional expectation. The first term needs only second
moments. For the other terms compute the moments through 2n
of each partial sum, adjoining each unfixed signed dyadic
entry by binomial expansion and averaging over its sign.
The dimensions, iteration counts and dyadic bit lengths are
polynomial in N. The final first term is at most 4m by
Cauchy-Schwarz, so every |g_j|<n.

Divide by n, and threshold each side using one uniform threshold
in [-1,1] per side, independently. The sign (+ above threshold)
has mean g_j/n. Thus some pair of thresholds gives correlation
>=nu/(8 n^2) at weights w'. Enumerate the finitely many intervals
on each side and keep the best actual sign tables; use fixed
ties throughout. In the original weights this gives

    (theta/r) nu/(8 n^2) >= r theta/2

eventually, as required in Q70 Section 3. The two tables and
membership can be read by whole-product programs of length
poly(n) 2^ceil(z/2), using disjoint equality tests for lookup.
This fits gamma=1/3. The Gram vectors and thresholds themselves
are never evaluated in the printed word.

## 5. Deterministic completion

Use Q70 Sections 3-4 with this direct weighted choice, skipping
its rounding to a set T and the proposal comparison. If a
choice fails the true score requirement use the literal fallback
for that scalar problem. On good problems there is no such
failure. Make even the parity count masks deterministic as follows.
Take as objective the number of inputs and sides whose empirical
parity mean deviates from its specified b(m) by >1/(32B).
Its initial expectation is <1. Set each Bernoulli slot in the
masks one at a time without increasing the conditional expectation.
On any given input its single-mask distribution is the fixed
partial parity toggled with probability b(k), k the number of
still unfixed votes for that answer. Counts across masks have
independent increments for this input and side. Convolve these
two-term polynomials to compute the exact bad probability there.
All denominators are powers of two of polynomial bit length
in N, and the number of masks, slots, and inputs are polynomial
in N. At the end no error events occur. The exception corrections
of Q70 are still needed.

The total trial cost of printing on good problems is
poly(n) N 2^(-d) by Q70's bounds; cap each attempt accordingly
(or use 2^(h-d/2) for simple slack). Charge full tables for all
bad problems using Section 2. Try every h-subset and choose
minimum total cost with fixed ties in each orientation. This
gives (32.1) of [Q32](fixed-subcubes.md) with eta=tau/32,
including the counts of programs. Q32 Sections 2-4 give the
claimed compilation, verification, exact fallback and finite
conventions. At n=1 the common length has the endpoint parity
exception, and at n=0 emit the empty word. All dimensions below
a fixed cutoff can use canonical enumeration. For example
constant rules, duplicate votes with opposite coefficients,
coincident indexing sets, and a zero weight on a whole subcube
need no special promise: an all-zero score cannot supply the
positive weighted gain and is simply not chosen.

**Remaining gap.** There is no proof of (71.1) for all short
reversible words. The argument allows a large number of
localized rules precisely when the volume cost and margin
both hold. An arbitrary circuit decomposed into singleton
responses fails the free-position requirement.

## 6. Stronger tradeoff after the two audits

The [counting improvement](review-q9-q11/abstaining-audit.md)
and [volume improvement](binary-route/volume-audit.md) combine.
Here is a separate choice of parameters, replacing (71.1). For
a=delta/8 and fixed rationals

    0 < sigma < tau <= delta/400,

the same deterministic conclusion holds with eta=sigma provided

    sum_i |c_i| |U_i| <= N 2^((tau-sigma)n),
    sum_x max(0, 1-t(x)L(x)) <= N 2^(-(tau+sigma)n).              (71.2)

In particular sigma=tau/2, tau=delta/400 gives allowed average
absolute participation 2^(delta n/800), total hinge loss at most
N 2^(-3 delta n/800), and final exponent saving delta/51200.
No requirement of a common partition, supplied representation
or favorable spelling is added.

**Proof.** Set gamma=49/100, d=floor(tau n), r=2^(-d), and
keep the other dimensions. Then 24 tau<a gamma, even at the
upper endpoint. Retaining free positions as in Section 2 adds
at most poly(n) N exp(-delta n/32) 2^((tau-sigma)n) to the
joint loss for an appropriate live set. This is bounded by
poly(n) N 2^(-(tau+sigma)n) since 2 tau ln 2 < delta/32.
Use loss cutoff D r/2 and volume cutoff D/(16 n^2 r) per
scalar problem. The full charge of bad problems, at literal
price up to polynomial factors, is now at most

    poly(n) N [2^(-(tau+sigma)n)/r + 2^((tau-sigma)n) r]
        <= poly(n) N 2^(-sigma n).

Weighted loss on a good problem is at most 1/2. Total coefficient
mass is at most 1/(16 n^2 r theta). Hence the normalized correlation
of some term is >=8 n^2 r^2 as in the volume audit. Use its
nu=2^(ceil(log2(4 n^2))-2d), between 4 n^2 r^2 and 8 n^2 r^2.
The moment argument still works since 8m^2(8/n)^n=o(nu).
The resulting actual weighted gain is at least r theta/2.
Table costs poly(n) 2^ceil(z/2) fit this larger gamma.

Replace the two count estimates of Q70 by the ternary majority
tree in the counting audit. Use H as there; except on fewer than
E points the signed margin is >H r theta/8 by (70.2). At most
E further points have activity above the least power of two
B>=H theta/r. At every remaining point one leaf has correctness
bias at least r^2/256 by the parity difference. The audit's
independent children give final error <exp(-4 n^2) at each such
point with 4d+O(log n) levels, since 3x/2-2x^3 expands bias by
at least sqrt(2) until 1/8, then error contracts quadratically
after a constant further depth.

For deterministic selection, consider just the number of incorrect
root answers at these nonexceptional points. Its expectation is
less than one. At each leaf first fix the fair answer index and
then the mask inclusions one by one. For each point, pending
inclusions have the parity law in Q70, toggled by the fixed part;
before fixing the index take the average of the two cases.
Compute the conditional root probability recursively, using
independence between the **three child subtrees**, not between
multiple physical uses of one child. For child correctness
probabilities u,v,w the parent probability is
uv+uw+vw-2uvw. There are polynomially many random bits in N,
all dyadic choices of O(n) bits each, so all probabilities have
polynomial bit length. Keep the branch not increasing the sum
of failure probabilities. At the end correct the exceptional
points explicitly.

The audit charges 28 copies per level and H positions per leaf.
The price 2^(h-gamma z+23d+o(n)) + poly(n) 2^(h-d) fits
poly(n) 2^(h-d). Charge that cap for successful problems, not
the looser cap in Section 5. Even on a bad problem the weighted
checks either succeed through H rounds (giving the same bound)
or revert to a literal table. Summing and applying Q32 proves
the stated eta. As with (71.1), no unrestricted witness is known.
