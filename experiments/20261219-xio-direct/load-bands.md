# Q158. Only an average load and a square-root margin

21 December 2026 on 146675c with the direct drafts.
[Contract](plan.md), [local pieces](discovery-resume/local-load.md),
[Q142](frequency-transport.md), [Q144](local-winners.md).
**Unconditional constructive transfer. Discovery still open.**

## 1. Sufficient public data

Take the partial signed pieces of local-load Section 1 with all
its public production and implementation requirements. In short:
on N=2^n points we are given the table of a short positive
n-wire NOT/CNOT/Toffoli word with endpoint P, distinct involved
wires and rightmost acting first. Only the table and public
parameters may be used for discovery. A polynomial list of
pieces consists of a domain A_j, a sign s_j(x) on the domain,
and a same-wire positive word Q_j of length <=L. As there,
use any rational 0<eta<=1/32, m=floor(eta n), D=2^m, rho=1/D,
L=2^floor(eta n/4), and require conditional triples for the
domain and sign on x=(c,z), c a fixed m-bit prefix, of price
(L+1) 2^o(n). All generation is deterministic poly(N,s)
for source bound s(n). With nonnegative rational weights of
polynomial bit length define

    h_x = sum_(j:x in A_j) w_j,      R_x = max(1,h_x),
    b_y = sum_(j:y in Q_j(A_j)) w_j,
    F_xy = sum_(j:x in A_j,Q_j(x)=y) w_j s_j(x).

For dyadic powers of two B,W>=1 assume

    sum_j w_j <= B,     B W^2 <= N^(1-6 eta),     sum_x h_x <= N,
    F_(x,P(x)) >= sqrt(R_x)/W,
    F_xy <= sqrt(R_x)/(16W)   when y != P(x).                  (158.1)

These tests need only signs and rational squares. There is
**no maximum load hypothesis on either side**. The square-root
threshold is to pay for sampling variation, not a rowwise
normalization by total absolute weight. In the case h_x<=1
throughout, the threshold is exactly that of local-load (2)
and we have removed its entire output-load condition.

The output is a deterministic n-wire positive word of eventual
common length 2^floor((1-eta/400)n) and zero comparison gap
on passing endpoints, also for unequal source lengths, known
inputs and all fresh calls. Use the same padding, finite
conventions and exact fallback without a comparison guarantee
on failed discovery as Q142. No inference is made that every
short input has discoverable pieces.

## 2. A cheap predicate selecting the rate

Let H range over 1,4,16,... up to the first power of four
>=2B. At H, in a pilot draw independently activate each
piece with odds w_j/H. The chance no activated domain contains
x is

    product_(j:x in A_j) (1+w_j/H)^(-1).

For h_x<=H/2 it is >=exp(-1/2)>3/5 by log(1+t)<=t;
for h_x>=H it is <=1/2 by expanding the product. With
K0=16384(n+1) draws declare a pass if the empty fraction
is at least 11/20. Demand passes in the first case and
failures in the second, for every x,H. The moment estimate
in Q142 Section 2 applied to the indicator with parameter
+/-1/40 bounds each failure by exp(-K0/1600). Their total
expectation is o(1).

Let J_H be the number of literal activated occurrences in
all pilot draws at that scale. Its expectation is at most
K0 B/H. If there are d0 scales, add to the number of failed
requirements the quantity

    sum_H J_H / (4 d0 K0 (1+B/H)).

Its expectation is <=1/4. Fix every coin by minimizing the
conditional expectation, using elementary products and count
convolutions for each empty-test event. This takes polynomial
bit cost as in Q142. It produces every required answer and
J_H<=4 d0 K0 (1+B/H) at every scale.

For each x at most one scale lies in H/2<h_x<H. Therefore
a pass is followed by all passes, regardless of ties in the
ambiguous case; the last test passes. Route x to H exactly
when H passes and its predecessor fails, with the predecessor
of 1 taken to fail. The routed set X_H satisfies

    H/8 <= R_x <= H     (x in X_H).                             (158.2)

Indeed for H>1 the failed predecessor implies h_x>H/8.
When H=1 the upper inequality uses the pass and R_x>=1.
The price for this predicate on a fixed prefix c is

    (L+1)(1+B/H) 2^o(n).                                       (158.3)

Use Q141 Section 3 on the domain flags to test zero, then
on the empty flags to test the count. The preceding scale
costs at most a constant factor more. Testing *all* smaller
scales at each large H could lose the saving below. No truth
table of pilot labels is installed in the word.

## 3. Fresh votes

At each H separately activate pieces independently with odds
rho w_j/H. Report a signed image on x exactly for a unique
active domain there. At x in X_H the multiplier on F_xy for
the signed probability is

    (rho/H) product_(j:x in A_j) (1+rho w_j/H)^(-1)
         in [(rho/H)(1-rho), rho/H].

Set W_H=4 D W sqrt(H), a power of two. By (158.1)-(158.2),
eventually the true signed probability is >=1/W_H and every
wrong one is <=1/(4 W_H). In particular one need not know
the pilot estimate of h_x within finer than a constant factor.
Impose Q142 Sections 2-3 on x in X_H only with parameter W_H.
The estimates there need only independent draws for each
pair, with values -1,0,1. An abstention contributes zero,
and an occurrence is required to be a report. Thus once
fixed the list selects exactly the first true report for
each routed input. Attach the pilot predicate to each final
acceptance, **not to each piece inside the draw**.

For conflicts count an input x only at its first true report,
if any. Conditional on the reporting piece j being unique
at x, every other domain through x is inactive; the remaining
activation indicators have their original independent laws.
The chance of an additional active piece covering the output
P(x) is thus <=rho b_(P(x))/H. The same bound holds at the
first occurrence since it only requires earlier absences.
Consequently the mean total conflict count U_H there is at most

    (rho/H) sum_(x in X_H) b_(P(x)) <= rho N/H.                 (158.4)

This uses bijectivity of P and sum_y b_y=sum_x h_x by
injectivity of the pieces. Neither cancellation of signs
nor near-uniformity of the load at a destination is needed.
In particular even if one point lies under every piece we
may charge that point by the same aggregate calculation.

## 4. Counting all copies and fixing the lists

At H use K=4096(n+1), the scales r of Q142 with W_H,
q_r=K/r and t_r=K r W_H^2. For draw i write J_i for
its number of active pieces. Use both charges of local-load
Sections 4-5 from the start:

    Z = sum_r [ q_r sum_(i<=t_r)(1+J_i)
                + t_r sum_(i<=q_r)(1+J_i) ],
    Z0 = 2(1+log2 W_H) K^2 W_H^2 (1+rho B/H).

The mean of Z is <=Z0. Fix the list by the conditional
expectation of the number of Q142 frequency violations
plus U_H H/(4 rho N) plus Z/(4 Z0). Initially this is <1.
The pair probabilities are sums over mutually exclusive unique
reporters, using products on the remaining activation coins.
For each reporter subtract the term in which all other pieces
through the intended destination are inactive to retain just
its conflict event. Multiply by earlier absence probabilities
for the first report calculation. This works also after some
coins have been assigned. Counts at different draws use the
same polynomial rational convolutions as above. Thus no
frequency requirements fail, U_H<=4 rho N/H and Z<=4 Z0.

For a fixed prefix c the price of reporting the bits, validity
and sign at draw i is (L+1)(1+J_i) 2^o(n), via a zero or one
test and masked XORs. The two charges in Z pay for both sides
of every comparison in the first occurrence and frequency
tests, even when one side has many active pieces. The
additional cost of (158.3) at each final occurrence is bounded
by (L+1) 2^o(n) W_H(1+B/H). Combining these and using H<8B,

    W_H^2(1+rho B/H) + W_H(1+B/H)
        <= O(D^2 W^2 B).                                      (158.5)

There are O(n) bands. This is the compensation for thinner
sampling on heavily covered rows. The pilot classification
itself is common, fixed before the votes, and uses no
additional private input or witness.

## 5. Physical transport

Use the four helpers a,b,f,g of local-load Section 5 with
c the current prefix. For each draw use its single inner
permutation V_i, the product over active pieces of triples

    ((a,z), Q_j(c,z), (b,z)).

As in Q144 (144.4), implement a piece by the guarded word
Z_j around the primary triple, conditional on x in A_j
and Z_j(x)=Q_j(x), **omitting** the triple on inequality.
This comparison uses Q134 on the two words and a balanced
AND of bit equalities. It costs (L+1) 2^o(n), since guarding
each gate costs poly(n). No check of each prefix trajectory
is needed. No retained destination is a helper: Z_j fixes
all four helper regions. If the original trajectory misses
the helpers, equality holds. The product over active pieces
is unrestricted in its behavior at other nonselected points.

Conjugate just the triple ((f,z),(a,z),(g,z)) selected by
the full acceptance test including the band flag by this
one V_i. That is, V_i acts after the triple and its inverse
before. A selected report is unique on its input; when also
unconflicted and with equality at the selected piece, its
inner triple is disjoint from all other inner triples.
Hence the conjugated triple is ((f,z),P(c,z),(g,z)).
All copies of the inner words fit in the two Z charges;
the band flag is not replicated per activated piece.

Use one choice of helpers per c across all bands and minimize
the selected trajectory hits by scans. Every x has one selected
occurrence over **all** bands, independent of the helper choice,
and at most L+1 original visited points. Averaging over the
four distinct helper prefixes avoiding c, the bad count
including conflicts is at most

    e <= sum_H 4 rho N/H + 4(L+1)N/(D-1)
      <= 6 rho N + 4(L+1)N/(D-1).

The ideal product obtained by deleting the bad outer triples
has disjoint triples by true bijectivity. The discrepancy
cost is <=3e points even when arbitrary bad triples interfere.
The conjugated suffix flips, comparison on pairs of inputs
and even correction of Q142 Section 5 cost <=10e changed
points per direction. By (158.5) the price per direction is

    2^o(n) [(L+1) D^3 W^2 B + e] <= N^(1-3 eta/4+o(1)).

Use Q142's Q24 assembly parameters floor(eta n/2) and
floor(floor(eta n/2)/100), then invert, verify and pad
as in Q142, including the zero- and one-wire conventions.
The shorter equality check does not alter the trajectory
bound. Every input and list is of polynomial size in N,s
and all tie choices use fixed public order.

## 6. Scope

For the uniform margin variant one may replace max row
and column constraints in local-load Section 2 by h_x<=1
alone and use only H=1. For the new condition (158.1),
one may supply public caps H_x>=1 on h_x with sum of
actual loads <=N and require signed bands from sqrt(H_x)
**if H_x is also within a fixed close factor of R_x**.
For example choose powers of four and require
H_x/4<=R_x<=H_x, true >=sqrt(H_x)/W and wrong
<=sqrt(H_x)/(32W). These imply (158.1) and are linear
tests on the weights for fixed caps (the lower test on
h_x is void for H_x<=4). No exhaustive search over
the N different cap choices is claimed. In particular
the nonlinear row conditions on absolute load and
signed margin are not themselves a linear program.

This improves the sufficient test on a public family, not
the coverage of arbitrary polynomial source words. The
private spelling, or prices computed using a preferred
spelling without a proof of independence, still do not
supply the table-only construction.

## 7. Finite checks

At 146675c with the experiment delta, standard library,
Python 3.14.4, no randomness, run from the repository root:

    python3 -B experiments/20261219-xio-direct/check_load_bands.py

[Script](check_load_bands.py), [counts](load-bands-results.json).
There are 678 allowable pilot assignments across 513 loads on
the 1/16 grid. The separate 16-point example uses identity
and partial injections with opposite signs, total input load
11, maximum input load 21/4, maximum output load 25/4, B=W=8.
It enumerates the 256 activation masks at each of three scales
and verifies the exact signed probabilities and the conditional
charge including output conflicts. The example concerns the
load and sampling calculations only, not the asymptotic price
at four wires or a separation between compiler families.
