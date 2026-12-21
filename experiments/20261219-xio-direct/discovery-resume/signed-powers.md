# Direct signed response by moving powers

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](failure-diagram-checkpoint.md), [moving charts](
moving-diagrams.md), [one-pool rule](pooled-transport.md),
[update](pooled-search.md). **Unconditional algorithm
and certificate alternative. No cap-free proof.**

There is a shorter route than building a counter
verifier. The key is that a large **negative** price
on a permutation works just as well as a large positive
one, with the sign reversed. Thus we can square, and
pay for the whole description space only once in the
exponent of a moment. We need charts at logarithmically
many degrees, on unrelated trees, and none for the
final power. The test does not require the initial
average price or any low-order moment to be large.

## 1. One number to amplify

Keep the full T=max(1,s(n)) independent slot alphabet
of size l=1+n+n(n-1)+n binom(n-1,2), including blanks.
Use N=2^n, K=2^floor((1-3 eta)n/2) for fixed rational
0<eta<=1/32, r the first power of two >=n+1. Use just
pool a=1 in (P1). A round chooses **one** full-domain
permutation Q_w and a constant sign sigma at weight K,
or nothing. Total and mean budgets K are automatic.
Use the true and wrong gains of pooled search Section 3
with signed f=sigma K, or zero. Thus normalized question
weights give C, true mass mu, wrong mass nu, and

    b=2 mu-nu/(128r),     c(w)=sum_x C_(x,Q_w(x)).

For b<=0 choose nothing. Else mu>0 and it suffices to find

    |c(w)| >= 2 mu/K,                                        (S)

since the sign of c then gives gain K |c|-b>=0.
The true padded witness w* satisfies c(w*)=mu.
Use tolerance e=1/(256r), gain bound A a power of
two >=K+4 and <2(K+4), and the unchanged bounded
price update. After averaging, true scores are >=2-e
and wrong scores <=1/(128r)+e. There is only one
pool so no signed cancellation between different
scales. Each selected word has at most T nonblanks,
eventually below the price 2^floor(eta n/4); the
domain and sign are trivial. Thus these scores
give (P1) directly. Do **not** substitute a negative
amplitude into the nonnegative superlevel argument.

## 2. Moment depth and the general algorithm

Let B=T ceil(log2 l), a0=log2 K-1>0 eventually,
and choose p the least power of two >=2 satisfying
p a0>B. Thus p=O(1+T log(n+1)/n), and the number
of squarings is O(log(n+T)). Define the scalar

    u_j(w)=(c(w)/mu)^(2^j).

Obtain u_0 as a chronological product diagram:
carry the N by N letter permutation matrices in
execution order and contract the endpoint against
C/mu. Start with any interval tree. From a chart
for u_j, its synchronized tensor square on the same
tree gives u_(j+1). The instantaneous width is at
most the square of the old width, up to constants.
The operations on matrices are ordered; the scalar
squaring reuses exactly the same assignment.

**If the new degree is p, stop compressing.** Its
average over all words is at least l^(-T) by the
one witness and even parity. This is strictly greater
than (2/K)^p. Sum exactly by placing the average
letter vector at each leaf, *after* forming the
synchronized product. Fix each slot to maximize the
remaining conditional average. The final word passes
(S). Any earlier even moment with average at least
(2/K)^(2^j) also gives an immediate exit. One can
test (S) itself on every assignment encountered.

Otherwise reparse the new scalar (and a constant tag)
by [failure interpolation](failure-diagram.md)
Section 3. Success now means (S). On a failure
give the exact rational power computed from the
actual endpoint. Implement the equivalence test by
the formal multilinear comparison of [moving charts](
moving-diagrams.md) Section 2 between the just formed
square and the candidate chart. They need no common
cut. Keep a passing chart and discard the square.
Use a polynomial menu and cap D in N,s independently
at every degree. For p=2 no reparse is needed.

Hence unless a true response is produced, up to
the stated identity-test error there is a **single**
degree 2^j with 1<=j<log2 p and an explicit set
of cuts meeting every parse at that degree. At each
such cut the tagged table (1,u_j) has a (D+1)-square
nonsingular rational minor wholly on

    |c(w)| < 2 mu/K.

One can actually test the weaker threshold b/K
throughout, making the failed rectangles smaller.
No chart of the target sign, the set of good words,
the counter states, or the reciprocal error count
is used. The minors depend on the round price.

All powers have polynomial-bit rational entries:
the exponent p is polynomial and prices come from
the bounded update. Use original power samples in
the matrices; only one tensor square separates
successive rebuilds. The same polynomial root
bound as in moving charts, with trials counted over
these stages, gives error <=2^(-n^2) per search.
Always verify (S) or the corresponding weaker test
directly. The finite conventions, all-tape verification
and conditional full-word transfer of moving charts
Section 3 apply. In particular failure probability
is negligible for the full polynomially many rounds
and calls **if** at every reached price there is an
uncertified parse (no such minors) at every needed
degree. There is no assumed favorable distribution
on short words.

## 3. A freedom in which powers to keep

The same degree accounting permits adaptive lower
terms from **any earlier chart**. Here is an explicit
rule. Begin with v_0=c/mu and for d=2^j use

    v_(j+1) = v_j^2 + sum_(i=0)^j a_ji v_i + a_j,
    a_j + sum_i a_ji = 0,
    |a_j| + sum_i |a_ji| <= (2/K)^(2d).

Take public polynomial-bit rational coefficients,
chosen before the next identity trials, possibly
by trying a polynomial list of choices. The first
constraint preserves v_j(w*)=1. On failures of (S)
one has |v_j| <= 2^(d-1) (2/K)^d by induction:
the next factor is at most 2^(2d-2)+1<=2^(2d-1).
For this version choose p with p(log2 K-2)>B,
and use the *unmodified* final square of v at
degree p/2. Every failure gives a final value
<=(4/K)^p whereas the average exceeds it. All
intermediate identities can be checked by adding
the separate formal evaluations, not forming their
pointwise products across trees. Actual samples
use the scalar recurrence; bit lengths grow at
most by repeated doubling plus the sums of the
fixed coefficient bit lengths, hence polynomial.
This freedom permits cancellation in fitting;
it proves no general reduction in rank.

**First gap.** What is missing is a way to cross
an expensive power. Even a very small absolute
entry on each failed word does not bound the
rank of those entries. No such certificate has
been excluded for general short endpoints and
this does not solve unrestricted B.
