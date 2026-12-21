# Finding pooled scores on proposed endpoint graphs

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](pooled-search-checkpoint.md), [transport](pooled-transport.md),
[endpoint search](endpoint-search.md), [Q158](../load-bands.md).
**Unconditional deterministic search and output alternative
on all promised inputs. Excluding the failed-price outcome
remains open.** Use the contract, N,s,P,eta,L,D,K,r of
the transport note; take a=1,1/2,...,1/N and r the first
power of two >=n+1. Computation is bounded poly(N,s)
with public ties. The input is the endpoint table, not a
preferred program for it.

The proposal is to search for a word **and a nonnegative
amplitude on its graph** at each round. The quantity priced
is a weighted sum of squared net payoffs over the cells of
a partition, with the normalization depending on cell size.
Which partition and endpoint to use can both depend on the
current price. No requirement is made on how often a true
spelling occurs in a public distribution of words. The
amplitude is not a table passed to the reader.

## 1. Direct linear search, allowing signed cancellations

For comparison, (P1) already gives a linear search for
arbitrary signed words in any priceable family. In each
round choose at most one piece per pool, giving it
weight B_a=K/a, with abstention allowed. The questions
have gains:

    each x:       sum_a F_(a,x,P(x)) - 2,
    a,x,y!=P(x):  1/(128r) - F_axy,
    each a:       V_a/2 - B_a d_(chosen piece),   V_a=K a.

Normalize question weights to sum one. At pool a let
C^a have the true question weight at a true entry and
minus its own wrong question weight elsewhere. With
lambda_a the weight of the last question, the only
choice-dependent term there is

    B_a [ sum_(x in A) sign(x) C^a_(x,Q(x)) - lambda_a d_A ].

This is the signed endpoint price with uniform activation
penalty lambda_a/N. Optimize the pools independently by
the matched-tree oracle or an explicit menu. If the
strengthened inequalities are feasible on the family,
some combined gain is nonnegative by averaging the
corresponding distributions (fill unused budget with
empty). It is enough to find **any** nonnegative one.
Use Section 3 with tolerance 1/(256 r N) and a power
of two bound >=4+2 sum_a B_a. Since V_a>=1/N, the
averaged choices then obey the unstrengthened (P1).
This finds weights without guessing a load band per row.
It is a different sufficient test, not a solver for
the nonlinear inequalities of Q158.

## 2. Converting amplitudes into legal pieces

Let ||f||_2^2=N^(-1) sum_x f(x)^2. A nonnegative score
f on a proposed permutation Q may be used if every
nonempty superlevel set at an attained positive value
is a legal, cheaply implemented domain for Q. Different
scores may use unrelated partitions. For a finite list
(Q_i,f_i) suppose

    sum_(i:Q_i(x)=P(x)) f_i(x) >= 1,
    sum_(i:Q_i(x)=y) f_i(x) <= 1/(64r)       (y!=P(x)),
    sum_i ||f_i||_2 <= K0 = K/(2 ceil(sqrt(n+1))).             (S1)

Use polynomial-bit rational scores and polynomial-time
superlevel production. Sort one score in descending
order b_1,...,b_N, b_(N+1)=0. For every strict drop
put weight b_j-b_(j+1) on its top-j domain, sign +.
All thresholds are public. Equal values are never
split. The contributions sum to f exactly, including
on zeros. With d_j=j/N the weighted charge is

    sum_j (b_j-b_(j+1)) sqrt(d_j)
      = sum_j b_j (sqrt(j)-sqrt(j-1))/sqrt(N)
      <= ||f||_2 sqrt(1+ln N).

Indeed the squared increments are <=1/j. Put each
piece in the dyadic pool with sqrt(d_j)<=a<2 sqrt(d_j);
find it by comparisons of squares. Its weight w
uses a w of the scaled total budget and d_j w/a of
the scaled mean budget. Both charges are at most
2 w sqrt(d_j), so (S1) implies both budgets of (P1)
even if summed in these units over the pools. The true
entry is unchanged and **nonnegativity** gives the
wrong bound in every pool. No arbitrary signed
cancellation across thresholds was used.

In particular (S1) charges RMS, not the supremum of
a learned coefficient times the square root of the
domain of the entire permutation. A unit weight
supported on fraction p costs sqrt(p). Conversely
the score in (S1) is not an ordinary uncalibrated
agreement rate. For signed cancellation within one
scale use Section 1 instead.

## 3. Bounded price updates

Here is the update for either search. Suppose all
question gains g have absolute value <=A, a positive
power of two, and an additive tolerance e in (0,1).
Start every question at weight one. Choose a response
of nonnegative normalized weighted gain or stop with
the current normalized price. Multiply by

    1 - gamma g/A,              gamma=e/(4 A).

For J questions take
ceil(32 A^2 (1+ceil(log2(J+1)))/e^2) rounds. Total
weight never increases. If some average gain were
below -e, the log of its final weight would exceed
the number of rounds times
gamma e/A-gamma^2=3 e^2/(16 A^2), by
ln(1-z)>=-z-z^2 for |z|<=1/2. This exceeds ln J,
impossible. The choices in Section 1 are dyadic.
For the score search below round **before** updating
to a prescribed dyadic grid. Multipliers then have
polynomially bounded bit lengths independent of the
price calculations, and accumulated weights do too.
This avoids repeatedly feeding unrestricted rational
optimization denominators into later rounds.

For (S1), use just N^2 questions:

    true:    f(x) [Q(x)=P(x)] - 2,
    wrong:   1/(128r) - f(x) [Q(x)=y].

Use e=1/(256r), A a power of two >=4+K0 sqrt(N)
and at most twice this bound, since ||f||_2<=K0.
For normalized weights let mu,nu be the true and
wrong masses. Define C_xy by the signed question
weights, positive on true entries and negative on
wrong entries. The round needs

    sum_x f(x) C_(x,Q(x)) >= b = 2 mu - nu/(128r).             (S2)

If b<=0 take f=0. Otherwise mu>1/(256r+1).
For any successful run divide each round's score by
the number of rounds. These functions satisfy (S1):
the averaged true score is >=2-e, wrong <=1/(128r)+e,
and their summed RMS is <=K0. Piece generation and
the entire deterministic transfer apply. Empty scores
cost no active pieces.

## 4. Fitting the current price to a programmable partition

For one word and partition into nonempty cells A,
let d_A=|A|/N, and put

    c_A = sum_(x in A) C_(x,Q(x)),
    E(Q,partition) = sum_A (c_A)_+^2/d_A.                       (S3)

The maximum left side of (S2) over f>=0 constant on
the cells, ||f||_2<=K0, is **exactly** K0 sqrt(E).
Cauchy-Schwarz proves the upper bound. On A use a
common multiple of (c_A)_+/d_A for equality, or the
zero score when E=0. This is projection onto the
nonnegative cell cone, with the current price,
including the wrong-label penalties, as the data.
It pools many profitable regions in one response.

Avoid irrational coefficients as follows. If
K0 sqrt(E)>=2(b+e), use the largest power of two
t with t^2 E<=K0^2. Round t(c_A)_+/d_A down on the
e-grid. The unrounded gain is >=K0 sqrt(E)/2 and
rounding loses <=e since sum_xy |C_xy|=1. The RMS
can only decrease. All comparisons can use rational
squares. One may also try a finer multiplier or
directly test a response below this sufficient cutoff.
Every superlevel must be cheap; it is **not** enough
to have computed the cell values privately.

**Exact joint optimization.** Take the adaptive matched
subcube trees of [endpoint search Section 1](endpoint-search.md).
On each possible leaf action compute c_A from its
actual full endpoint, use (c_A)_+^2/d_A as the leaf
reward, and take maximum-weight port matchings at
splits with these descendant rewards. The Bellman
step is exact because (S3) is additive on terminal
cells. Thus we optimize the **entire** partition,
all matchings and leaf choices and then the normalized
score, not an ordinary maximum-agreement word followed
by a fit. The public free-coordinate actions may include
the affine fits and all short words of that note. Take
tree depth floor(eta n/16) so all superlevels are
unions of <=2^floor(eta n/16) input subcubes. This
also permits fixed words before and after the tree,
pulling back the price. Use Section 1 of that note's
prefix length bound poly(n,s) 2^floor(eta n/8) and
charge Q134 copies to test the input leaves after the
prefix. Total flag price stays <=(L+1) 2^o(n).
Try polynomially many public environments, including
stored [interval replacements](interval-search.md)
within these prices. No claim that independently
programmable deep compositions are optimized by
one matching is needed.

## 5. A search on full-depth words without a supplied partition

There is a second way to produce a response, using the
same (S3). Work on a public layered path graph of
polynomial size with rational transition probabilities
of bounded polynomial bit size, independent of the
record being run. Paths print actual positive words
within the price, including the full s(n) individual
gate slots and blanks if desired. Transitions may
depend on the current price. Use no information from
the given spelling. Fix a time cut and h<=floor(eta n/16)
state bits, and group original inputs by these bits
**at that cut on the eventual chosen path**. The cells
are equiprobable of mass 2^(-h) by bijectivity. Each
superlevel is a union of these code values, with
literal flags by Q134 after charging the same prefix
bound as in Section 4. A single cell is allowed.

For cell A let T_A be the mass of true questions hit
by the path there and V_A the mass of wrong ones hit
there. The following **signed lower price**, not
necessarily nonnegative, is useful:

    J(path) = 2^h sum_A (T_A^2 - 2 T_A V_A) <= E(path).        (S4)

Indeed (t-v)_+^2 >= t^2-2tv for t,v>=0, including
when v>=t. Unlike E, its expectation needs just two
synchronized executions. For every ordered pair x,x'
propagate both states with the **same** path, retaining
only equal chosen bits at the cut (discard mass, do
not renormalize). At terminal states evaluate

    2^h t(x,y) ( t(x',y') - 2 v(x',y') ),

where t is the positive part of C and v the negative
part in absolute value. Sum over pairs, including the
diagonal. Expanding proves the expectation formula,
including the orientation of the cross term. No
independence between resulting cells is assumed.
Replace the fixed factor 2^h by 1/d_A for a public
partition of cut states with unequal sizes; all
cells and their superlevels must still meet the
implementation budget.

Fix a path edge at a time by maximizing the conditional
mean of (S4) over the positive-probability next choices.
The calculation is the same propagation with a fixed
prefix. Conditional means average back to the parent
mean, so an actual path with E >= initial E_path J
is returned. Try every cut, subset of h bits and
polynomially many pilot laws; these are poly(N,s)
choices. The selected path is fitted and tested on
its actual cells, not by using any marginal as a
permutation. One can try both orientations for the
cut coordinate by computing its labels in the forward
simulation or by pulling back through a fixed suffix.
The off-line rational cost is polynomial by the
product-of-edge-denominators bound on paths.

In particular this criterion rewards two correct
reports agreeing on a dynamically chosen intermediate
label and discounts true/wrong coincidences, including
those on a different original input. It can succeed
without one scalar sign for the whole program.

## 6. Fitting the path weights before choosing either path or cells

The fixed quadratic in (S4) is not necessary. There
is a stronger **joint** lower-price computation at
the same order of synchronized trajectories. In
this section A denotes a cell in state space at the
cut, and its membership on inputs is pulled back by
the actual path prefix. Its density d_A is fixed by
bijectivity. Write c_A=T_A-V_A on each path.

Choose a polynomial-dimensional vector psi of binary
events on the path. Require that a single event can be
tracked by one trajectory and a polynomial auxiliary
state in the supplied graph. Examples include:

* an individual input hitting a specified cell at
  the cut and a specified proposed output at the end;
* an individual transition choice, or its occurrence
  along with a specified record event;
* a test on the letters by a public polynomial-state
  deterministic automaton, with the empty test allowed.

Always include the constant and the events for each
x being in A and arriving at P(x). An event is used
only in **private optimization on public paths**. In
particular none of these trajectory tests has to be
run in the final circuit.

For any theta in [0,1]^p, p the number of features,
z=theta^tr psi is nonnegative pointwise. Hence

    (c_A)_+^2 >= 2 z c_A - z^2.

There is a choice giving exactly T_A^2-2 T_A V_A:
take z=T_A with coefficients the true question
weights. This explains the asymmetric ordered
cross term in (S4). Instead maximize

    J_A(theta) = (2 theta^tr b_A - theta^tr G theta)/d_A,
    b_A = E_path psi c_A,           G = E_path psi psi^tr.        (S5)

G and b_A are computed by pairs of synchronized
trajectories with the two relevant auxiliary states.
For b_A expand c_A as a sum over original inputs;
only **one** additional trajectory beyond the feature
is needed. No term asks for a distribution conditional
on the realized value of all the features together.
The matrix G is positive semidefinite by the square
identity. For example, on a cell with c_A always
nonnegative and expressible as an allowed z, the
pointwise optimum is attained, even when c_A varies
from path to path. Uncorrelated cells are not needed.

Here are explicit precision details. For each cell
maximize (S5) to additive
epsilon0=e^2/(16 N K0^2), eventually inverse polynomial.
Start at zero; at each step add (epsilon0/H0) times
the gradient and clip coordinates back to [0,1].
Use H0=4 N^2 p (1+p)^2 as a squared gradient bound
from |c_A|<=1, d_A>=1/N. The scalar product of the
gradient with the vector to an optimizer is at
least the gap by concavity. Thus whenever the gap
exceeds epsilon0, squared distance to that optimizer
drops by at least epsilon0^2/H0; clipping cannot
increase it. After >p H0/epsilon0^2 iterations keep
the best value seen, also trying zero and T_A
explicitly. Bit lengths stay polynomial: take common
denominators for the fixed affine update per cell,
so denominators divide a power of that common
denominator with exponent at most the iteration
count. Coordinate clipping to 0 or 1 respects this.

At any fixed cut optimize **all adaptive coordinate
partition trees** to depth floor(eta n/16) by this
reward. For each state subcube choose between its
fitted value as a leaf and the sum of child optima
for a split on any free coordinate. There are at most
3^n states. A tree has at most N leaves, so the loss
from its best summed value is <=e^2/(16 K0^2).
The domain test of any union of final leaves uses
the same implementation bound as in Section 5.
No factors are charged per possible adaptive tree.

Keep the chosen tree and coefficients fixed. Fix
the path by conditional expectation of the **sum**
of (2 z c_A-z^2)/d_A using (S5) with the appropriate
conditional moments at each choice. This produces
an actual word whose fitted (S3) is at least the
computed reward. In particular no pseudo-distribution
is rounded. The same procedure may refit after each
choice if the old solution is retained as an option.
The output uses the actual cell totals from Section 4,
discarding all predictors z; the only tests left at
execution are of the selected prefix's cut labels.
At zero cells the zero predictor is exact. When a
positive and a negative price hit the same cell in
different parts of the path law, a letter event can
help assign z to one part only.

## 7. Alternative and limits

Use both Section 4 and Section 5 every positive-price
round. If the run stops, there is a concrete normalized
price with b>0 for which

    max_tree E < 4 (b+e)^2/K0^2,
    E_path J   < 4 (b+e)^2/K0^2

for every tried environment and pilot respectively.
The first is an exact maximization over all members;
the second is a lower-price expectation, **not** an
upper bound on the best path. The power-of-two fit
would have succeeded at equality. All checks use the
full common endpoint. Conversely on *every* promised
input, in the unconditioned full-depth word family,
the one-cell choice Q=P has c_A=mu and E=J=mu^2,
well above that cutoff eventually, since b<=2mu,
e<2mu and K0 grows exponentially. Such a word can
even be in the support of an attempted pilot with
all letters allowed. Support alone supplies neither
the required expectation nor a way to select it.

With Section 6 enabled a failed round also gives,
for each tried cut and pilot, an upper bound

    max_(tree,theta per leaf) sum_A J_A(theta_A)
        < [4 (b+e)^2 + e^2/16]/K0^2.

This is a bound on the auxiliary **optimized**
quadratic certificates, not on all path energies.
The gradient bound controls the gap to the optimum
even if the maximizer is not unique. The computation
does not assume that a fitted z predicts all cells
well on any single path.

For a boundary illustration take a price of equal
mass on two cells, one entirely right and one entirely
wrong for a proposed word. The whole-cell signed
price is zero, but (S3) is 1/2 on the two equal
cells and (S4) is also 1/2. If the price is uniform
on true entries only and a word agrees exactly on
one cell of density p and nowhere else, the pooled
energy is p rather than the unpartitioned p^2.
This is a pricing calculation, not an assertion
that these are the only words in a search.

**First gap.** Give a polynomial-in-table-size rule
to find enough energy at each such failed price on
the unrestricted short-word promise, or use those
prices to build new public environments that do so.
The results here do not assume such a rule, establish
it for all inputs, or solve unrestricted B.
