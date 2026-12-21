# Q197. Learning one price trajectory at a time

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q186](uniform-word.md), [Q196](direction-flow.md), [bounded
prices](constructive-resume/direction-checkpoint.md).
**Author reduction and algorithm.** No premise. The unrestricted
success probability is not known. This is a way to use information
accumulated across unsuccessful fits even when the prices change
completely each time. It does not choose a likely hidden spelling.

## 1. Setting

Use Q196's N=2^n, r=floor(beta n) for fixed rational
0<beta<=1/128, d=floor(r/2^28), p=2^(-d), h=2^(3r),
M=2^(floor(n/4)-6r), K=2^(floor(n/2)-10r), and
L=2^(floor(n/2)-5r). All asymptotic claims are eventual.
Use normalized real inner products on N addresses, the same
positive distinct-wire NOT/CNOT/Toffoli alphabet G with no-op,
and isometries P_g transporting colors forward. Products act
rightmost first; paths are indexed in chronological order.
Use the balanced sign f on input and last-bit sign b at the end.
The unknown spelling supplies

    s_0=f, s_i=P_(g_i) s_(i-1), s_h=b.                           (197.1)

Actual queries can be tested using the full table f. No choices
made below use the spelling. In particular there is no feedback
telling us which price is best on an intermediate sign.

At each round t use the fit in Section 2 of the bounded-prices
note. The menus in Q196 are public rational vectors of norm <=1,
with just f,b at the endpoints. For clarity, optimize the sum of
residual norms, not its square: price each residual by its own
unit ball. Against a tuple of prices, minimizing over masses
takes one best edge per layer or zero. The averaged projected
updates in that note have additive error <p (initial squared
distance <=J, gradient norm <=2hM; use the stated inward rounding).
The dual objective is rho minus M times the sum of slacks.
If this is <=1-65p, the averaged masses give sum of norms
<=1-64p. Printing via Q196 gives squared error at most
(1-64p)^2+M^2/K <= 1-32p, hence a word of score >=4p
by Q193. Stop. Otherwise the tuple z satisfies

    ||z_(t,i,j)|| <= 1,  z_(t,h,1)=0,  rho_t=<z_(t,0,1),f> > 1-65p,
    sigma_(t,i) >= 0,     sum_i sigma_(t,i) < 65p/M.              (197.2)

Here Z_(t,i) is the set of both signs of all prices at cut i,
H_(t,i)(v) its support function (maximum inner product), and
the slack is Q196's sigma_i. On every **listed** v at cut i,

    <P_g u,v> - H_(t,i)(v) <= sigma_(t,i)
               for every u in Z_(t,i-1), g in G.                 (197.3)

The stronger lower bound on rho_t and the norm bounds do not
depend on how many menu entries we have already used.

## 2. A simultaneous guarantee for public selectors

At each cut i<h allow any polynomial number of deterministic
public selectors. Each outputs a member u_(t,i,a) of Z_(t,i)
after seeing the current prices and the entire preceding
history. A selector may also use any convex combination with
polynomial bit precision. At the root include the selector
z_(t,0,1). At other cuts include at least the zero mixture.
Take T=(128h)^2. For **each** i=1,...,h-1, selector a at
i-1 and g in G, maintain one accumulator A, initially zero.

1. Before pricing, insert A divided by the least power of two
   >=||A|| at cut i, or zero when A=0. Use squared comparisons.
   Include any other public directions desired. The older
   directions may be kept or discarded.
2. On price exit, obtain the selector outputs, choose
   q in Z_(t,i) maximizing <A,q>, and perform the update

       A <- A + P_g u_(t,i-1,a) - q.

Use a fixed tie rule. For exact arithmetic keep accumulators
on a fixed grid: round each increment towards zero in physical
coordinates with mesh <=1/T. Then its error in normalized
norm is <=1/T, and its norm is <=2. The normalized price
routine uses only fresh polynomial precision for each trial;
no iterated denominator blowup is necessary. For example
selectors returning a single current price need no state with
growing rational denominators. Require polynomial bit complexity
for all selector computations, including their stored history.

Suppose all T calls exit with prices. Let R_t be the norm of
an accumulator **before** its t-th step. By (197.3),

    R_(t+1)^2 <= R_t^2 + 4 + 2 R_t (2 sigma_(t,i)+1/T).

This includes A=0. Induction gives
R_(T+1) <= 2 sqrt(T) + sum_t (2 sigma_(t,i)+1/T):
sqrt((x+c)^2+4) <= sqrt(x^2+4)+c for x,c>=0. Undo the
rounding errors. Thus for **all** arguments s of norm <=1,

    sum_t <P_g u_(t,i-1,a),s> <= sum_t H_(t,i)(s)
               + 2 sqrt(T) + 2 + 2 sum_t sigma_(t,i).           (197.4)

This is simultaneous in s,a,g. Neither independence of the
prices nor external labels are needed: (197.3) applies to
every current selection, even one chosen to exploit the
accumulator. Geometrically, each transported average is close
to an average of points of the changing next-cut hulls. The
last cut needs no accumulator: at s=b, (197.3) already holds.

## 3. What a miss entails

Write

    E_i(s) = sum_t H_(t,i)(s) - max_a sum_t <u_(t,i,a),s>.

These losses are nonnegative, E_0(f)=0. Apply (197.4) to
the **same** physical g_i every round and to s_i in (197.1).
The best public selector can be chosen retrospectively and
independently at each cut. Sum and cancel consecutive support
functions. The last inequality uses b as above. The result is

    sum_(i=1 to h-1) E_i(s_i)/T
      >= 1 - 65p - 130p/M - (h-1)(2/sqrt(T)+2/T) > 3/4.          (197.5)

It holds on every true path, for the actual history of this
algorithm. For a table on which any one path would have had
total loss <=3/4, the algorithm must print a word. Formally
a sufficient condition can quantify over all allowed price
histories, or only the all-price executions. This is not an
algorithm for measuring E on the unknown path.

The missing statement is now about the changing **index of
a supporting price**, not about the transport of the selected
prices. In particular a selector need not know which outgoing
letter is correct; all letters are handled in parallel with
only one factor |G|. Inserting a separate accumulator for
every possible sequence of supporting indices would instead
be exponential. A pass probability >=1/2 on the actual Q186
query distribution suffices for expected score >=2p; return
blank on a miss. Everything is table-only and polynomial in N
for fixed polynomial menu and selector caps. There is no
proof of that probability here.

## 4. Two explicit selector families

These can be included together. Their losses take a **minimum**
per cut. Bounds below are on an arbitrary history, not on
nonadaptive prices.

**Moving prices in a small span.** Fix a constant k>=1.
For each i, as the prices are disclosed, extend a rational
orthogonal list e_1,...,e_k greedily from the new price
vectors (both signs are unnecessary) up to k nonzero
residuals. Divide by the next power of two as above, so
1/2<||e_j||<=1. Retain the current span V_(t,i) including
the additions from round t. For every vector of k
coefficients in [-2,2] on a grid of step 1/(64hk), run
the selector maximizing inner product with the indicated
combination of available basis elements. This is feasible:
a selector may use the current prices in its reply, but its
accumulator was inserted *before* they were disclosed.
Constant k and the rounding of trial directions bound the bit
length (equivalently, recompute orthogonal directions from
the selected original vectors by elimination). There are
(256hk+1)^k selectors, polynomial in N.

For each fixed s, ||s||<=1, one fixed grid choice rounds
all the coefficients <s,e_j>/||e_j||^2, including those
introduced only later. Its per-round loss is at most

    1/(32h) + 2 max_(u in Z_(t,i)) |<s,(I-Pi_(t,i))u>|,          (197.6)

where Pi denotes orthogonal projection to V. Indeed the
grid error in the projected vector is <=1/(64h), and the
maximizer and its rival each contribute this error plus a
tail. In particular k is a bound only on the span needed
to explain the price comparisons, not on the number of
actual signs at that cut. The first k independent vectors
can be replaced with a thresholded admission test, charging
the actual tails. One may also work modulo a public
subspace perpendicular to all possible s, using the
projected prices for computing the selector only.

**Moving prices near anchors.** Before the T rounds, do a
single preliminary fit with any public polynomial lists. If
not successful, keep both signs of all its prices as anchors.
Include any other polynomial lists of unit-ball anchors
before training. Each anchor w selects a nearest current
price to w, with deterministic ties. For any s of norm <=1,

    E_i(s)/T <= min_w [ mean_t H_(t,i)(s) - <w,s>
                         + mean_t dist(w,Z_(t,i)) ].             (197.7)

For example, if the anchors are a finite set W_i and the
symmetric price sets are within Hausdorff distances e_(t,i)
of W_i, this costs <=2 mean_t e_(t,i): choose an anchor
maximizing on s. No bound on span dimension is required.
One can also take a known sequence of isometries of the
anchor list, paying the displayed differences separately
with w replaced by its trajectory and choosing one index.
Refreshing anchors and restarting learners in blocks of T
rounds gives the same test in each block. Do not initialize
a fresh selector per price **every round** without a size
bound: appending accumulators indexed by the expanded list
recursively can exceed polynomial time.

Thus, for example, if on any true path the total mean
maximum absolute tail in (197.6) over the interior cuts is
<=1/4, all-price exit is impossible. The same holds for
total mean Hausdorff distance <=1/4 in (197.7). These
are sufficient conditions, not claims about the ranks or
distances on general inputs.

## 5. Arithmetic check

[Check](check_price_history.py), [record](price-history-results.json).
From the root on 146675c plus direct drafts, Python 3.14.4,
standard library, no randomness:

    python3 -B experiments/20261219-xio-direct/check_price_history.py

The initial price in the two-step Q196 example leads to a
passing fit on the next call. Separately, a 64-round single
accumulator with two different replies depending on the
current vector gives maximum cumulative difference 1 on
256 sign arguments. A two-dimensional changing-span example
with deliberately coarse grid 1/19 exercises the retrospective
selector with maximum one-round loss 1/200 in 1,024 checks.
These are checks of the individual inequalities and small
unfolding, not full runs of the asymptotic solver.
