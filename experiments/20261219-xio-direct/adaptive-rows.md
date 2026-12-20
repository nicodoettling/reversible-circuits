# Q120. Let different groupings solve different addresses

20 December 2026. **Author proof of a restricted unconditional
compiler and a general sufficient test.** [December B](plan.md),
[finite questions](finite-questions.md), [graph queries](graph-parity.md).
No requirement that a random grouping work. In fact no one
grouping need work on the entire domain, and signs can be right
on some rows and systematically reversed on others. We will
find the useful rows **and** the signs, with no supplied labeling.
In particular the search can concentrate on unsolved addresses
even when they are a power-small fraction. It still needs
structure on those addresses; there is no general coverage proof.

## 1. A semantic criterion without supplied predictors

Use positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost acts first), N=2^n, any fixed polynomial bound s.
Use the Q118 positions, the common outer charts A,B there,
and Q119's packed questions at each position. Fix rational
0<alpha<=1/8, integer C>=1, and set

    k=floor(n/2), H=2^k, a=floor(alpha n/16),
    beta=(n+1)^(-C), c=3C+2, rho=(n+1)^(-c),
    R=2^floor((1/2-2 alpha)k),  L=2^floor((1-alpha)k).

Use Q118's d=floor(alpha n/10000), b=floor(d/16) and address
length z=n-b or n-b-1. Let D=2^z and J=D/H. At each position
try a deterministic poly(N,s) bank of invertible affine charts
phi on the z address bits; it can depend on the known table.
It need not be random or give uniform weights on selected
addresses. Write phi(h)=(u,i), with k-bit row u and slot i.
For this chart, Z ranges over **all** the packed field questions
of Q119 Section 1 with the parameter c here. Let

    S_Z(u)=(-1)^f_Z(u)

be their exact sign tables. Use any deterministic poly(N,s)
bank of grid layouts on u as in Q119 Section 3, with sides
2^floor(k/2) and 2^ceil(k/2). Each layout indexes a matrix of
signs by the H rows u of the question. The name *row* always
means u, not necessarily a matrix row. The chart and layout
banks, their order, and all tie-breaking rules throughout are
functions only of the common table and public parameters.

For any remaining address set E of size >=D/2^a, define

    w_u = #{i : phi^(-1)(u,i) in E}/J,     M=sum_u w_u=|E|/J.

Here is one **sufficient property**, separately at every position
and such E. For some tried phi and one choice Z0 of reference
question, suppose

    average_Z max_B (1/M) sum_u w_u S_Z0(u) S_Z(u) B(u) >= beta.    (120.1)

The maximum for each Z is over *real* matrices B on a tried
layout, of rank <=R and entries in [-1,1]. Different Z may use
different layouts. The attainable scores include zero. The
witnesses are not supplied, nor do we compute these maxima.
It actually suffices that (120.1) hold only on the address
sets visited by the procedure below, or to pass its directly
computable progress test even without (120.1).

**Conclusion.** On this class the compiler is deterministic
poly(N,s) and prints identical complete words on equivalent
descriptions including unequal lengths, with exact functionality,
the original wires, and eventual common length
2^floor((1-alpha/10^6)n). As in Q118 use the finite conventions
of Q109, deterministic padding and verification, and the padded
original on failure outside the claim.

### Unknown signs, unknown covered regions

A different sufficient promise illustrates why comparing two
questions matters. At each E let some phi and a *common* tried
layout admit real matrices B_Z of absolute entries <=1 and
rank <=floor(sqrt(R)), such that

    (1/M) sum_u w_u (average_Z S_Z(u) B_Z(u))^2 >= beta.           (120.2)

The average inside the square may have either sign, even with
zero overall mean. Expanding the square and fixing one Z0 by
averaging proves (120.1) using the entrywise products B_Z0 B_Z.
Their ranks are <=R by pairing the outer products in the two
decompositions. The same proof allows different layouts whenever
the product matrices have the required tried layouts and ranks.

For example, consider t tried charts with such families on
their respective grids. Suppose every address except for
<D/2^(a+1) has, in *some* chart, a row of absolute mean
>=gamma in (120.2). No chart or family is designated per
address. If gamma^2/(2t)>=beta, at every E some chart has
at least |E|/(2t) such addresses. Thus (120.2) holds there.
The chart bank can be much larger than t; this argument counts
only the charts needed by the witnesses. It does not require
the chart minimizing one error to minimize any other error.

## 2. A weighted real fit with an explicit length account

Fix Z0,Z,phi and a layout, put T(u)=S_Z0(u) S_Z(u), and
theta=beta/2. Suppose some admissible B for this layout satisfies
sum w T B>=theta M. We give an algorithm finding a **sign**
with weighted correlation at least theta^2/16 with T. It does
not need B. Merely applying the unweighted energy estimate to
the zero-padded data can lose the factor M/H in the advantage;
here that loss will be paid in the number of printed summands.

Use the weighted squared norm ||X||_w^2=sum w_u X(u)^2.
Starting from X=0 maintain ||T-X||_w^2<=M. Continue until
||X||_w^2>=theta^2 M/4. While below threshold form the actual
matrix Y=w times (T-X) entrywise. Then

    <Y,B> >= theta M/2,       ||Y||_F^2 <= M.

The first follows from weighted Cauchy-Schwarz, the second
from 0<=w<=1. Project onto the real column space of B by Pi
in the proof only. Since ||B||_F<=sqrt(H),

    ||Pi Y||_F^2 >= theta^2 M^2/(4 H),
    ||Y Y^T||_F^2 >= theta^4 M^4/(16 R H^2).

The second inequality uses Cauchy-Schwarz on the projection
as in Q119 Section 3. For each nonzero column y of Y consider
the rank-one update U=v(v^T Y), v=y/||y||_2. The weighted
squared loss decreases by

    2 <Y,U> - ||U||_w^2 >= ||U||_F^2 = ||Y^T y||^2/||y||^2.

Averaging with weights ||y||^2 shows that the best such right
side is at least

    theta^4 M^3/(16 R H^2) >= theta^4 M/(16 R 2^(2a)).            (120.3)

Pick the best by rational arithmetic, taking first ties. Round
each factor of its outer product to precision 2^(-10n) and
add this rounded outer product to X. The factors have absolute
entries <=sqrt(H); the resulting Frobenius error is
<=sqrt(H)(2sqrt(H)+1)2^(-10n). The ideal new weighted residual
has norm <=sqrt(M), so the loss discrepancy is at most twice
sqrt(M) times this error plus its square. This is less than
half (120.3) eventually, since M>=1, R<=sqrt(H), 2a<=n/64
and theta is inverse polynomial. All such rounding comparisons
can be done by sign and squaring against rational dyadics, as
in Q119. After each step the denominator of X divides 2^(20n);
the weights have denominator J. Thus there is no exponential
bit growth from iterating projections. The selected columns
of Y need not be independent.

Allow at most F=ceil(64 R 2^(2a)/theta^4) updates. Stop and
return the better constant sign if no column exists, the measured
gain is insufficient or the cap is met without success. When
the witness exists the decrease bound forces success earlier.
Upon reaching the threshold we have

    <T,X>_w >= ||X||_w^2/2,
    <T,clip(X)>_w >= ||X||_w^2/4 >= theta^2 M/16,

where clipping to [-1,1] loses at most X(u)^2/4 per entry
before applying the weights. Threshold at the best midpoint
between distinct clipped entries and endpoints as in Q119.
The average over a uniform threshold is the clipped value.
Take the better polarity and maximize over tried layouts.
The score is nonnegative even without any witness.

This threshold of a sum of F dyadic products costs at most

    2^o(n) F 2^ceil(k/2) <= H^(1-2 alpha+alpha/4+o(1)) <= L.

Use [Q119 Section 4](finite-questions.md) with maximal prime
powers up to 128n instead of 40n. Integer factors after clearing
denominators are at most 2^(11n) eventually and F<=2^n.
The product of moduli exceeds 2^(100n) eventually by the same
binomial argument, enough to reconstruct the signed sum and
compare with the threshold. Only O(n) local labels per modulus
are needed. The 2^o(n) price includes all repetitions for
extracting residues, comparisons and fixed grid coordinates.
The exponent uses 2a<=alpha n/8, k=floor(n/2). No factor
polynomial in F beyond the first power is implicit.

## 3. Certify the useful rows

For each phi and Z0 fit each Z separately by Section 2,
returning signs G_Z(u) (one program each) without multiplying
in a table of S_Z0 signs. If (120.1) holds, at least a beta/2
fraction of Z have a witness at level theta, by boundedness.
For this choice of phi,Z0,

    (1/M) sum_u w_u S_Z0(u) average_Z S_Z(u) G_Z(u)
         >= beta theta^2/32 = beta^3/128 >= 2 rho

eventually. Compute the scores a_u=average_Z S_Z(u) G_Z(u)
exactly for all rows, with all ties fixed before drawing
any interpolation lines. Declare u useful when |a_u|>=rho.
Since the weighted average of |a_u| is >=2 rho and each
absolute value is <=1, the useful rows contain >=rho |E|
of the remaining addresses. Select the tried phi,Z0 covering
the most of E. This fraction is the **actual progress check**.
For useful rows store the sign of a_u as one calibration bit,
and store the useful-row flag for every row. Each table is on
H points. S_Z0 itself is not needed in the printer.

Start with every address remaining. Remove the entire covered
portion at each step. After at most ceil((n+1)/rho) steps
fewer than D/2^a addresses remain, by geometric decrease.
All searches are polynomial in N,s by finiteness of the Q119
question law and the trial banks. An address covered by more
than one chart will use the first. There is no need to print
a table of which chart won on each of D addresses.

## 4. Correct every slot of a useful row

Fix one chosen chart and one required literal conjunction.
Use the Q119 interpolation line for the desired slot. For each
transformed query Z use G_Z flipped by the stored sign of a_u.
The row is the same at all the slot probes in that chart.
For a **fixed** address on a useful row the expected signed
correctness of a uniform question is now >=rho. This takes
the place of (116.2): no assumption on row masses or on a
random affine chart remains.

More explicitly, on the line sample every nonzero parameter
and form as in Q118, scaling the zeroth field coordinate. At
this fixed address each marginal transformed query is uniform
for a uniform anchor. Conditional on the direction, the actual
readings at that slot reindexed by point and form do not
depend on the anchor location, since they are fixed before
drawing the anchor. Neither the calibration bit nor the
programs depend on the ordering. Q117 Sections 2-4 therefore
give expected signed correctness >=rho/8 with fair abstentions,
at this address individually. This proof includes the tiny
degenerate-line charge. A constant fair abstention bit may
be shared across all addresses of a trial.

For a deterministic exact majority on the useful rows, start
with weight one on their addresses and zero elsewhere. Select
by enumeration the first anchor and abstention bit giving
weighted mean sign >=rho/8. With g_x=+1 on a correct vote
and -1 otherwise multiply the weights by 1-(rho/16)g_x.
The total mass drops by a factor at most 1-rho^2/128 each
round. At an address with nonpositive cumulative sign the
weight is at least (1-rho^2/256)^(t/2) after t rounds.
For t=ceil(1024(n+1)/rho^2) this exceeds
D(1-rho^2/128)^t, by log(1-x)<=-x and log(1-x)>=-2x
for x<=1/2. Thus the majority is right at every such
address. A chart with no useful rows is never needed.
Bit lengths of the weights remain polynomial; all anchor
choices are over the finite space of Section 1.

Apply the calibration **after** multiplexing the slot readings.
For a fixed form and line parameter first XOR the J versions
gated by the actual slot. Only then multiply the resulting
sign by the common row sign. The row tables, including the
reference, now cost poly(n) H per trial, not J H. With explicit
conditional-action readers on u there is no affine-injection
requirement for their bit formulas. Multiplexing, decoding,
majority, useful flags and first-chart selection cost

    2^o(n) (J L + H + J)

for each conjunction, since there are poly(n) selected charts
and votes. The omitted <D/2^a addresses are corrected by a
direct equality list for that parity. Thus each exact query
costs <=N^(1-alpha/32) eventually. Apply Q118 Section 3 for
the P7 and same-wire handoff. The progress calculation is
independent of the requested conjunction; the majority
choices and exception corrections need not be.

**Open step.** Prove enough average bounded-rank approximation
for the sign products on general short permutations, or give
an alternative way to generate the row predictors. The test
solves a weighted selection problem and permits unrelated
hidden signs. It does not give a dimension bound from the
existence of a short spelling.
