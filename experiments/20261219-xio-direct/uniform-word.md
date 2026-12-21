# Q186. One weak output bit of an ordinary reversible word

21 December, direct drafts on 146675c. **Author transfer to the
full comparison B target. The weak producer is not known.**
[Plan](plan.md), [Q185](sparse-routes.md), [Q134](component-probes.md).
No cryptographic assumption in the transfer. Unlike [Q184](
uniform-shear.md), both the input and the response here can be
literal n-wire reversible words. The **true input itself** is
a perfect functional witness at the required response price.
Unlike [Q109](weak-reversible.md) and [Q183](slice-pairs.md), the
score is on uniform inputs; there is no marked set or rival label.

## 1. Sufficient task, not a premise

Fix rational 0<beta<=1/128. Set

    N=2^n, r=floor(beta n), d=floor(r/2^28), p=2^(-d),
    H=2^(3r), L=2^(floor(n/2)-5r).

All inequalities are eventual. Throughout, positive NOT, CNOT
and two-control Toffoli with distinct wires, rightmost gate first.
Give the algorithm a word U of length <=H whose only net change
is flipping the last bit by a Boolean function of the **first
n-r bits**. No initialized bits or external data. The response
is another n-wire word W of length <=L with a designated output
bit, or blank. No restrictions on the other outputs. Require:

1. Expected absolute signed correlation >=2p between the
   designated bit of W and the last output of U on **uniform
   n-bit inputs**. This is the absolute difference between the
   fractions correct and wrong, then averaged over responses;
   blank contributes zero.
2. Uniform negligible-in-N comparison of the whole response
   given both equivalent inputs, including unequal lengths, at
   all nonuniform poly(N) sizes. Generation is bounded poly(N).
   A table-only algorithm suffices.

In fact the first requirement is only needed on average
over Section 2's words for each fixed source. The raw input
passes (1) with score one since H<L, but not (2) in general.
There is no claim that H is polynomial in n. It can be an
arbitrarily small fixed power of N.

**Conclusion if supplied.** For every fixed polynomial source
bound full B: exact on every input and tape, same n wires,
bounded poly(N) generation, length 2^floor((1-beta/80000)n)
eventually, and negligible-in-N comparison of the complete
printed words given both spellings even at unequal lengths,
for all nonuniform poly(N) tests and poly(N) fresh calls.
The original source is still polynomial in n.

The point is to meet two *different* price bounds in Q185.
Guessing a few signs gives cheap maps including the right
answer at each typical point. A much larger reader with the
actual signs tells the compiler which answer to use. It is
not copied into the square-root enumeration.

## 2. A short query with many idle wires

For either orientation of the source permutation P, denote
the chosen table by R and use the forward or reversed word.
Draw a uniform affine bijection A and write

    x = A(u,t),    |u|=n-r, |t|=r.
    X_A(u) = (R(A(u,t))_b : t in {0,1}^r, 1<=b<=n).

This is a row of n 2^r bits. For a uniform mask M of that length
build an actual U on (u,t) flipping the last bit of t by

    B(A,M,u) = M dot X_A(u) over F_2.                             (186.1)

For each selected (t0,b), the map u -> A(u,t0) is an affine
injection. Use Q134 on the original or reversed spelling for
the indicated bit. For each of the 2^(r-1) swaps making up
a last-bit flip on the t register, pair it with another such
swap; realize each pair by two triples with that control.
All t settings are covered. Since r>=3 and there are at most
n 2^r selected entries, the cost is

    n 2^(2r) 2^o(n) <= H.

Only the original source has to be poly(n) here, and all
repetitions are charged. The resulting U depends functionally
only on R,A,M. Nothing in its net shift depends on t.

For each query orient the response to have nonnegative
correlation using the table, with a fixed tie. Read its bit
XOR the original last bit, with this polarity, so it predicts
B. For blank draw a fair constant instead. Call this oriented
bit function Z_(A,M)(u,t); include fresh response coins.
Let g(A,u) in [-1,1] be its expected signed correctness for
B over M, t and coins, for fixed A,u. By orientation

    mu = E_(A,u) g(A,u) >= 2p.

Importantly g need not be positive on each row, and no
polarity data depending on u was used.

## 3. Pointwise utility from uniform scoring

For each x let g0(x) be the expectation over A of g(A,u)
on the row containing x. That row is a uniform affine r-flat
through x. Conditional on the flat, the distribution of its
parameterization and of the rest of A does not depend on which
point of the flat named it. Thus g0 is the point average of a
bounded function on flats. In particular

    E_x (g0(x)-mu)^2 <= 2^(-r).                                  (186.2)

Indeed the operators averaging between points and incident
flats are adjoints for uniform measures. Averaging a point
function over a flat and then over flats through the point
retains that point with probability 2^(-r) and otherwise has
a uniform different point by affine symmetry. The eigenvalue
on mean-zero point functions is (N 2^(-r)-1)/(N-1).
Adjunction or Cauchy-Schwarz proves (186.2).

Except on <=N 2^(-r)/p^2 points, g0(x)>=p. Call these latter
points typical. For a typical x, the chance over A that its
row has g(A,u)>=p/2 is >=p/2, by the upper bound one.
No algorithm will need to estimate g on a specific row.

Here is a reusable read for mask M at a point x=A(u,t).
For each possible slot s and bit b obtain a fresh response at

    (A, M + e_(s,b)),

where e is the corresponding unit vector. Use the one for
s=t, evaluating Z on (u,t+delta) for a fresh uniform r-bit
shift delta. All shifts are public coins fixed when printing.
The true label of the selected response is

    B(A,M,u) + R(x)_b.

If M is uniform, XORing the actual B into this response gives
signed correctness of mean g(A,u) conditional on A and x.
The shift makes the queried slot uniform even for fixed x;
it does not change the e index. **Every call address remains
an invertible affine function of x** if its slot choice is
ignored. Only the choice of which answer to use depends on t.
Therefore each designated answer after any injective affine
substitution in Q185 is available by Q134. Gate each by t=s
and XOR all selected bits with common double swaps as in Q109.
The price per output bit of this read before supplying B is

    C <= 2^(r+o(n)) (L+1).                                       (186.3)

Literal controls, linear changes, polarity and the shift are
included. No repetition over the n-r other bits.

## 4. Small list from guessed signs

In one trial draw A. Draw l independent uniform masks M_i
with l minimal such that

    K=2^l-1 >= 128 n / p^2.

For each nonzero l-bit a form M(a)=sum a_i M_i. Perform
the read in Section 3 for all a, using independent response
coins and shifts even in case of an accidental repetition.
For every l-bit guess c define a map F_c by taking in bit b
the majority of the K read bits at x, each XORed with a dot c.
These maps are functions on the full domain. No proof they
are permutations is needed. There are K+1 maps in this trial.

Fix A,x and consider only in the proof the true guess

    c_i = B(A,M_i,u).

It can be different at every x. By linearity a dot c is the
actual B(A,M(a),u). Distinct nonzero binary a are pairwise
linearly independent, hence the corresponding masks are
pairwise independent and uniform. For each fixed x,b the
K signed correctness variables for the true guess are then
pairwise independent with mean g(A,u). **Do not condition
on the value of the true guess** in this step. If g>=p/2
the chance of an incorrect majority is <=4/(K p^2) by
the variance bound. Union over the n bits: the whole output
is correct with probability >=31/32. The guarantee is at
one point, not at every slot in a large row simultaneously.

Use T=ceil(64(n+1)^2/p) independent trials, including fresh
charts. At any typical x the chance a trial covers its whole
image by one of its maps is >=p/4. The chance of missing any
typical point after T trials is negligible by a union bound.
Construct this list separately for the forward and backward
orientations. Typicality sets need not correspond: by
bijectivity at most 2 N 2^(-r)/p^2 true pairs are exceptional.

For the price set alpha=beta/4 and h=floor(alpha n/2^18)
in Q185. The logarithm base two of the count T(K+1) is
<=3d+O(log n)<h eventually. A majority of K bits costs
depth <=100 log2(K+2)+O(1) over binary AND and unary NOT
by the carry-save and final binary addition in Q109 Section 4.
Use its commutator rules over the conditional triples already
obtained for (186.3). The price of a bit reader for F_c is

    poly(n) (K+2)^200 C
       <= 2^(n/2-4r+400d+o(n)) <= N^(1/2-2 alpha).               (186.4)

This includes all repetitions of the parity reads. In particular
there is no table of true guesses in these maps.

## 5. One expensive reader using actual signs

Build V separately on the forward orientation. Use
T'=ceil(256(n+1)^2/p^2) independent draws of A and **one**
uniform M per draw. Do the read of Section 3 and actually
supply B(A,M,u) from the table. The price of its conditional
triple is poly(n) 2^(n-r): enumerate u with true bit one,
using affine equalities, even after affine substitution of
the external context. XOR this bit **once after picking the
slot**, not once for every possible slot. For each b use a
majority across draws with fixed ties. At every typical x,
the signs are independent with expectation g0(x)>=p.
The independent bounded sum estimate and a union bound over
nN choices give all bits correct on all typical inputs except
with negligible probability. Each bit reader now costs

    poly(n) (T'+2)^200 (C + 2^(n-r))
       <= 2^(n-r+400d+o(n)) <= N^(1-alpha).                      (186.5)

Both exceptional budgets are <=N^(1-alpha/50) eventually.
Apply Q185. It only uses (186.4) inside the scans and only
uses (186.5) on original addresses during the final selection.
The distinction is essential: a factor 2^(n/2) multiplying
(186.5) would not fit. Its output length with alpha=beta/4
is exactly the stated public length.

## 6. Whole words and bounded computation

Everything here, including tables of true signs, empirical
orientation, and the choice of a list label at any input, is
computed from the common permutation table, public randomness
and the actual responses. The words U supplied to the procedure
are *not* passed through as data for any later step. For each
of polynomially many calls with publicly sampled charts and
masks, the two U formed on equivalent originals are equivalent
even when the source lengths differ. A single-switch hybrid
can fix all public choices, the two originals and the index as
polynomial advice, simulate all other calls at their prescribed
spellings and postprocess on the common table. The comparison
is uniform at this enlarged polynomial size. Correlated masks
do not require correlated private coins. This proves comparison
of the joint supplies, not just of their marginal bits. The
absolute-correlation orientation uses no private source data.

The generator never needs exact real-valued expectations.
All scores used for decisions are table counts; number of
trials and response lengths are bounded polynomials in N.
Sample chart bases as in Q185 with n^2 attempts per column
and count exhaustion as failure. The total change is negligible
also over all hybrids. Apply Q185's verified padding and exact
fallback on every tape, charging failure at the two honest
end experiments only. Hybridize fresh complete words for any
polynomial number of calls. This proves the claimed transfer.

**First open step.** For the actual short shears of Section 2,
produce a single literal word with the weak *uniform* utility
and the complete-response comparison. There are no adaptive
test sets, no challenge masks in the response interface, and
no formulas to discover if using a reversible construction.
Neither a promise of functionality nor a formula for the
scores removes the need to compare entire descriptions.

## 7. Check

The [same deterministic script as Q185](check_sparse_routes.py)
checks the parity-list arithmetic separately on three-bit rows
with three independent masks. Across all 4,096 (mask tuple,
row) settings and all 86,016 individual reads the true guess
recovers the specified bit from an exact response. Each of
the 21 pairs of nonzero combinations takes every ordered mask
value equally often. See [the record](sparse-routes-results.json).
This does not assume or check utility of an actual producer.
