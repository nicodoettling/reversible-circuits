# Q124. One inexpensive end suffices

20 December 2026. **Author proof of a restricted unconditional
construction.** [December B](plan.md), [Q123](omit-coordinates.md),
[overcomplete row routing](binary-route/row-route.md). We trade
the cost of fast prediction in the second orientation for
simultaneous verification of a longer list there. No program
for evaluating this second list on a given y is requested.

## 1. Statement

Use N=2^n, any fixed polynomial bound s on input length,
positive NOT/CNOT/Toffoli (distinct wires, rightmost acts
first). Use 0<lambda<gamma<1/2 rational, u=floor(gamma n),
r=floor(n/2). On the records x,y=P(x) suppose the following
are available deterministically from the common table in
bounded poly(N,s) work.

1. An exact whole-product graph test on (x,y) of price
   <=poly(n) 2^(lambda n/4), on formal independent inputs.
2. u independent linear functions C of y with exact
   whole-product readers C(P(x)) on x of price
   <=poly(n) 2^((gamma-lambda)n) per bit.
3. r independent linear functions E of x, with an exact
   whole-product membership test for the records
   (y,E(P^(-1)(y))) at price <=poly(n). In particular this
   can be a triangular description

       e_i = Q_i(y,e_1,...,e_(i-1)),           e=E(x),

   with fixed bounded degree and no depth bound: check the
   equations in parallel on a candidate row, not by substitution.

Use the whole-product conventions of the row note Section 5.
These tests can be verified on all their arguments. The
roles of the two ends may be exchanged throughout, inverting
the final word if necessary.

**Conclusion.** Write

    sigma = min(lambda/2, (1/2-gamma)/2),    b=floor(sigma n/65536).

The compiler uses bounded poly(N,s) work and produces exactly
P on the same wires with eventual length 2^floor((1-sigma/2^19)n).
Complete words are identical on every pair with the indicated
data, even at unequal lengths, given both spellings and any
number of fresh calls. On failure outside the class retain
correctness and length only.

**Concrete consequence.** For *any* single sweep of quadratic
target flips in hidden affine bases the first condition is
automatic by Q123 Section 2. So is the third. Greedily choose
independent masks of x which are quadratic in y and previously
chosen x masks, by linear elimination on the records. The
reverse sweep supplies a next candidate whenever the chosen
masks do not span all x masks: take the first hidden target
in reverse order outside the current span modulo constants.
Its predecessors are in the span, and affine renaming does
not increase quadratic degree. Thus a deterministic choice
gives r such equations; each equation uses only O(n^2)
monomials. They uniquely determine the chosen labels given y.
This proof gives a test, not a shallow evaluation algorithm.

Hence **one** end of the sweep with the layer bound in Q123
Section 1 now suffices. For example take gamma=1/10,
lambda=1/20. Only the first tenth must admit the layer
structure there; the other nine tenths can be an arbitrary
dense sequential sweep. Or use a single one of the other
actual readers of Q123, for instance the partial triangular
choice in Section 6 with 2 lambda<gamma. None of the input
spellings have to exhibit that order. This does not imply
that either end of every sweep must have a cheap reader.

## 2. A shared address by changing the complement

Complete C to an invertible linear map (C,B) on y with
n-u rows in B. For an (n-u) by u binary matrix T set
B'=B+TC. Consider two lists of the N records:

    S=(x,B'y),                    H=(E x,y).                      (124.1)

These are coordinates on ambient cubes of dimension 2n-u
and n+r respectively. They need not be independent as
functions on the record set. Each list's rows are distinct,
since one complete side is present.

The S membership test first computes C(P(x)), recovers y
by linear combinations with B'y and applies the graph test.
Thus it is exact with price

    poly(n) 2^((gamma-3 lambda/4)n).

Use the third test for H. Crucially, a common label

    L=(E x,B'y)

is affine on **both** cubes. For distinct records with E x
equal, the y difference is nonzero. If C annihilates it,
B' still separates them for all T. Otherwise the probability
of equal B'y on uniform T is 2^(-(n-u)), by independent rows.
There are <N 2^(n-r) ordered distinct pairs with E x equal
if r<n. Thus the expected number of coincident ordered
pairs under L is <=N 2^(u-r). Fix T greedily by conditional
expectation of this count. Each equality is a binary linear
system in the remaining entries, with probabilities computed
by elimination. One could also enumerate a Toeplitz family
as in Q121 Section 3: its product with a fixed nonzero
column is uniform. Both procedures take poly(N) work.

This selection uses the full table only offline. It is the
reason one can use *any* long verified reverse list, even
one initially badly aligned with the missing y masks. The
complement can be changed without increasing the price of
the S test. We do not try to find a common bijective frame.

## 3. Shared routing with sparse label coincidences

Use the row note Sections 3-5 with only two spaces (124.1).
Here are the changes to its hypotheses and proof. Uniform
affine forms are taken on the indicated formal cubes even
if the actual rows do not affinely span them. At the ends
use the usual first m=n-b bits of x and y as addresses with
their low b bits for the tags (pad to 4b). At the interface
take m independent random affine forms on L, with independent
4b tag bits also affine on L. In each space interpolate
through a fresh m-bit address on that full cube, replacing
one coordinate at a time, using independent 4b tags on
the full cube at internal positions.

Put M=2^b. At any position let W sum squared deviations of
address counts from M, and Z count ordered distinct pairs
with the same address and tag. In a mixture of common and
full-cube forms, a pair with different L has address collision
probability 2^(-m), and the exceptional pairs cost at most
one each. This gives E W<=N+N 2^(u-r). In a mix with fixed
end coordinates use the exact equal counts on their fixed
bits, giving E W<=N as in the row note. For Z, except for
pairs with common L values, the random tags contribute the
factor 2^(-4b) at all non-end positions, and the two ends
have no collisions. Thus

    E Z <= N/M^3 + N 2^(u-r) <= 2 N/M^3

eventually. Fix all bits by conditional expectation of
sum(W + M^3 Z) over the O(n) positions. Each probability
is computed by a system of linear equations as in Section 2.
Consequently sum W<=O(n)N and sum Z<=O(n) N/M^3.
Any affine dependence modulo constants among the m address
forms on an incident cube would leave at least half the
buckets empty, contributing >=N M/2 to W. Thus the full
rank needed in the row enumeration follows.

Use the same ideal ordering at the shared position on both
sides, breaking tag ties by x, and send overflow to empty
slots in the same fixed order. The ordering is defined on
records, not two potentially different coordinates. As in
(R4) the total overflow is <=poly(n) N/sqrt(M). Each pile
with a repeated address/tag pair can cost its entire 2M
slots; the total charge is <=poly(n) N/M^2. No degree bound
on a hidden inverse naming or point-separating tag assumption
is needed. No printer evaluates a tie-breaking x inside
a bad pile.

For a switch within S or H the m-1 fixed bits leave exactly
2^(n-u+b+1) or 2^(r+b+1) affine candidates, respectively,
at each common pile address. Apply (R5), taking the parity
of the membership and name tests, then use the two reserve
slots and even insertion sorts of the row note. The literal
price per parity, including repetitions inside the tests,
is bounded by

    poly(n) 2^(b+max(n-3 lambda n/4,r)).

The row note's depth, request counts and labels add at most
8200b+O(log(n+2)) to the exponent including enumeration
overhead; even charging b twice fits here. Each action is
on the n physical wires. Summing mismatches over the ideal
steps, the final even repair costs <=poly(n) N/sqrt(M)
including the reserves. Both terms fit the stated length.
Use deterministic padding, final verification and finite
conventions of Q123. Every successful choice is made from
the common data, so no additional comparison argument or
rating of the probability of a successful chart is needed.

**Direct test without changing a complement.** If the two
lists instead consist of a full side and any p,q independent
opposite labels respectively, the same proof works whenever
the actual coincidence count at their common label is
<=poly(n) N/M^3 and each list membership price times
2^(p+8201b) or 2^(q+8201b), respectively, fits the length
with polynomial slack. This includes taking two long lists
from the greedy quadratic rules and testing the overlap on
the actual table. Greedy growth alone gives no such overlap
estimate. Conditions 1-3 are a sufficient guarantee of it
by adjusting the first list, not an inference from the
existence of a polynomial spelling.
