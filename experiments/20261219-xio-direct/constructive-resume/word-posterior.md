# Q188 followup: endpoint conditioning and a worst-path fit

Role 2 on 146675c with direct drafts.
[Checkpoint](filter-checkpoint.md), [Q187](../word-filter.md),
[Q188](../word-marginals.md), [Q186](../uniform-word.md),
[contract](../plan.md). **Unconditional polynomial work for
a different update, including a way to certify an increase on
every genuine path without finding any particular one. Not a
proof of unrestricted utility.** Sections 4-6 address dropping
old tracks and using many more endpoint conditions than can
be stored in the new generator. No external premise.

Use Q186's fixed rational 0<beta<=1/128, r=floor(beta n),
d=floor(r/2^28), p=2^-d, H=2^(3r), L=2^(floor(n/2)-5r).
Take Q187's positive distinct-wire NCT alphabet plus no-op,
g its size, chronological h positions H<=h<=L publicly fixed,
M=g^h. Delete no-ops and reverse for the rightmost-first
product. Use counting probabilities on paths. N=2^n, all
work bounds poly(N) for fixed parameters. All logs below
are base two. Denote the actual **full table** of the
promised shear by P. It is determined by the last output
bit. In Sections 1-7 a genuine path means W=P; we need
not protect all paths of absolute signed score one.

## 1. Why use a different objective

The Q188 marginal generator is log-optimal in expectation
under the squared-score posterior in its specified memory.
I checked the counting, whole-law mixture, rounding and the
telescoping including the sign of the interior term in
(188.4). In the reference word_marginals.py, with the
ordinary query inputs and gates, the forward array is
unnormalized, the reverse array has the complementary
transition factors, and the denominator for records includes
N^2. The aggregate halves the old mixture only at each
new component. The prefix calls fix each transition with
its probability, so they give joint, not conditional,
weighted sums; division by the separately computed mass
in search is appropriate. This is a reading of the
algebra, not an experimental result.

My change is to put the **least favored endpoint-compatible
path** in the objective. The conditioning event is chosen
from the actual permutation, not a random correct sign of
an unobserved response. Its probability is computable.
A new law can be a different finite-state machine than
the old one. There is only one stored policy at each
iteration and no need to accumulate a product of the
old and new state spaces.

Start with uniform D. In general D uses a deterministic
time-dependent memory U and strictly positive rational
transition probabilities D_j(a|u) for each letter.
Use Q188's exact score test E_D S^2>=16p^2 first. If
it succeeds, restrict successively to a best next letter
as there; only the resulting literal word is printed.
If it fails,

    (1/N) sum_x Pr_D[W(x)=P(x)]
       <= (1+E_D S)/2 < 1/2+2p.                                (1)

Equality of the full point is stronger than equality of
the scored bit. Thus a least likely full endpoint has
probability <1/2+2p. All these probabilities use the
memory and **one** point carried through the words; no
need to infer which word was used. We may also choose
a constant-size tuple with still smaller joint mass by
direct enumeration.

Let E be the requirement of correct endpoint on that
point or tuple. It has positive D-mass since D has full
support and there is a genuine word. The law D_E
conditional on E gains

    c = log(1/D(E)) > -log(1/2+2p)

bits on every genuine path. It can be generated with
the old memory and the point trajectories, using future
acceptance probabilities (Section 4). Keeping those
coordinates permanently at each step would defeat the
width requirement. Instead use the following **fit with
a certificate**. It uses D_E for the mathematics but
requires only D and the terminal tests in the algorithm.

## 2. A path game with no hypothesis about the fit

Give a new deterministic memory V with fixed initial state,
poly(N) states and prescribed updates. Positions can have
different maps and sizes. It need not track the point in
(1). Start with one base panel: all paths satisfying E,
possibly with extra conditions accepted by a polynomial-
state machine. Any additional conditions must hold on
**all** genuine paths. Write B for this language for now.

For a proposed law R on V define the payoff at a path w

    l_R(w) = sum_j log( R_j(w_j|v_j(w))/D_j(w_j|u_j(w)) ).

One finds the minimum payoff over B by ordinary shortest
path on the layered product of U, V, and the base tester.
All transition costs add. Exact comparisons can equally
use products of positive rationals. Since all genuine
words lie in B, a minimum >=eta gives pointwise progress
on those unknown words. There is no assumption that the
minimum among endpoint-compatible paths is typical.

Here is an effective optimizer. For K stages, at stage i
choose probabilities in every V row (time,state) proportional
to one plus the letter counts at that row from the **previous**
minimizing paths. Choose a minimizing path for these current
probabilities and increment all its visited counts. Let a
be the average payoff of the K minima. Store just the
arithmetic mean Rbar of the K policies, separately within
each row, as the candidate policy. For all w in B,

    log(Rbar(w)/D(w)) >= (1/K) sum_i l_(R_i)(w) >= a,            (2)

by concavity. Rbar is a Markov policy with state V, not
a mixture over i of K complete path laws.

For a path distribution nu let H_nu(V) denote the sum of
conditional letter entropies given the pre-letter V state
and time. Define

    J(nu) = E_nu[-log D(w)] - H_nu(V).

This is max_R E_nu l_R by fitting the conditional frequencies,
allowing zero rows by limits. For nu uniform over the K
minimizers, with repetitions,

    a <= inf_(nu' supported in B) J(nu') <= J(nu)
       <= a + (#V rows) g log(K+g)/K.                          (3)

The first bound uses (2). For the last, at one row with
counts n_a and sum n the product of sequential predictive
probabilities was (g-1)! product n_a! / (g+n-1)!.
The best constant distribution for those visits gives
product at most product n_a!/n! by the multinomial theorem.
The ratio is <=binomial(n+g-1,g-1). Sum log losses over
rows. This proves the near-minimax property constructively,
without a convex optimizer or a claim that one guessed
posterior gives the worst-path fit. An unvisited row has
zero charge.

For example take eta=1/8 and make the last error <=1/32.
More generally eta may be positive inverse-polynomial in N.
Double K until the bound with logs rounded upwards meets
the prescribed error; a polynomial K suffices. Comparing
a with eta can use the product of the K path ratios versus
2^(K eta) for dyadic eta and K a suitable multiple. The
new probabilities are positive with denominator dividing
K(K+g)! since each earlier denominator is <=K+g. They
are recomputed from counts, not from previous denominators.
All rational contractions and paths have polynomial bit
length. This includes arbitrarily many polynomially bounded
changes of memory with a fixed state cap.

## 3. A deterministic filter

For each missed score test try a public polynomial menu of
these games and accept any certified increase of at least
eta, using fixed ties. Include all the feasible additions
of one point while the memory permits it and arbitrary
deletions or replacements once it is full. Terminal tests
can be on any tuple of constant size, including the entire
union of old and proposed tracks. The old policy need
not have been computed by conditioning, nor need it keep
any endpoint exactly. Use one fixed polynomial bound on
the size of every policy and game. Stop with blank at
a missed score test with no accepted update. There cannot
be more than

    floor(h ceil(log g)/eta)+1

successive accepted updates, since (2) adds eta on the
*same* genuine path starting with log mass -log M and
ending at most zero. Thus, for example, if in each missed
round some attempted game has inf J >= 3/16, the algorithm
succeeds with the above constants. It needs no factor d
per update and is not constrained to T rounds.

There is also a literal Q187 interpretation: with
A(w)=sqrt(M D(w)), an eta gain multiplies its absolute
value at each genuine path by >=2^(eta/2) with exactly
the same squared counting norm. Here work with D directly,
so neither those square roots nor a rounded amplitude
must be contracted. The algorithm is deterministic on the
common table (including failed tests and blanks). Every
success gives actual |S|>=4p in length <=h. Q186 would
therefore need success on at least half the actual query
law per original and orientation for its transfer, with
no further comparison assumption. I do not have that
frequency bound.

## 4. Where track removal is free and where it costs

Take B=E or any nonempty strengthened terminal event as
above. Use c=log(1/D(B)) now. In a product state Z
including U, V and the tester, compute b_j(z), the D
probability of acceptance from that state at that
position, by backward recursion. On viable prefixes
use the bridge transition

    R*_j(a|z) = D_j(a|u) b_(j+1)(next(z,a)) / b_j(z).

It may be zero but is positive on paths in B. Its path
law is D restricted to B, divided by D(B). Write nu_j
for row occupancy under nu, and let K_Z be the sum of
rowwise KL divergences of the conditional letter laws
of nu given Z against R*, weighted by nu_j. On supported
paths all logs are finite. The optimization has the
exact interpretation

    J(nu) = c + K_Z - (H_nu(V)-H_nu(Z)).                         (4)

Indeed the cross entropy against R* is that against D
minus c. Subtract H_nu(Z) to get K_Z. The parenthesis
is the total conditional mutual information of letters
with the erased state given V. This is **not** the
information under a particular current posterior. Also
one need not charge the entire entropy of the erased
trajectory independently at every cut. A distribution
with very different predictions from R* pays K_Z back.

If V contains Z, or even if the R* transitions are just
functions of V on the viable paths, the parenthesis is
<=K_Z, since the V-row frequencies minimize cross
entropy on V. Thus the gain is >=c up to the fitting
error. The latter criterion is testable by reachability
and the backward pass. It allows unrelated internal
labels, including full ranks on individual cuts of an
incoming **score** product. More generally, if some
V-only transition law R has

    sum_j log( R*_j(w_j|z_j) / R_j(w_j|v_j) ) <= c-3/16         (5)

on all of B, the game finds an update. This assertion
does not require evaluating R* at a hidden exact path.
Condition (5) for any supplied R is a longest-path test
on Z. For example compute the envelope at a V row by
maximizing each R* letter separately over viable Z
states and normalizing the resulting vector. The log
of its normalizer upper bounds the local log loss.
A longest-path sum of those upper bounds <=c-3/16
suffices; only **visited** rows incur a charge.

There is a useful exact case of (5) not requiring equal
bridge rows. If positive state weights t_j satisfy
t_1=1 and t_(h+1)>=1 on accepting states and on viable
edges

    R_j(a|v) >= R*_j(a|z) t_(j+1)(next(z,a)) / t_j(z) / C_j,

then (5) holds whenever sum_j log C_j <= c-3/16.
Thus a coarse row can underpay some transitions and
repay later in the same path. For fixed R,C_j this is
just the backward maximum recursion with terminal one.
The path game searches across R without being given any
weights. In particular it need not incur the sum of
one-step worst log errors.

Conversely, an unsuccessful fit at eta=1/8 gives an
explicit empirical law on B with

    H_nu(V)-H_nu(Z) > c - 5/32 + K_Z.

Equivalently H_nu(V)>E_nu[-log D]-5/32. This conclusion
persists for a panel of low D mass **even though** every
path in it satisfies the tested endpoints. It is an
actual diagnosis of lost predictive information, not a
claim that transition ranks, small score or the number
of states alone characterize it.

## 5. Constrain many endpoints without carrying their joint state

One can strengthen the game without changing V at all.
Use panels B_0=B, B_1,...,B_m, all containing every
genuine path. For instance keep the least likely
endpoint in the base panel; in additional panels impose
this condition plus one or several other prescribed
endpoints, trying every ordered tuple of some fixed
size. There may be polynomially many panels. In each
panel compute public path statistics as sums of local
integer features, each complete statistic bounded in
[0,1] (so binary for simplicity). They need be shared
only between specified **pairs** of panels. On the
same genuine path the compared statistics must agree.
Examples include:

* Occupancy of each (time,U state,V state,letter) edge.
* At every position, state and next letter of any
  tracked point shared between panels. This includes
  full tuples in an overlap, not just individual input
  positions. Products with the U and V states are legal.
* Subword indicators with polynomially many memory
  states in each panel. One can add multiple panels
  carrying different extra histories and sharing the
  original edges.

Let Delta be the vector of the signed differences on
a tuple of panel paths, dimension m0. Require that local
feature generation and the separate panel automata
have polynomial size. The following payoff uses only
the first path for log wealth:

    l_R(w_0) + lambda dot Delta(w_0,...,w_m),   |lambda_i|<=B0.

Minimizing this payoff splits into m+1 independent
shortest paths. The term in Delta is **exactly zero**
when all paths are the same genuine spelling, so the
same average-minimum lower bound (2) holds there. In
particular no signed feature is paid by a guessed
correct spelling in the final denominator.

Use K=L0^2 stages. Fit R_i as in Section 2 to the
earlier base paths. From lambda=0 use the update
lambda <- clip(lambda+(B0/L0) Delta,[-B0,B0]) in
each coordinate after each minimization. For any fixed
comparison vector in this box the loss against it
averaged over K stages is <=m0 B0/L0. Indeed compare
squared distances to that vector before and after the
step, use that clipping cannot increase distance,
telescope, and use ||Delta||^2<=m0. Take integer B0 and
polynomial L0; edge comparisons with rational additive
prices use ordinary positive ratios raised to L0 and
powers of two, still of polynomial bit length.

Writing nu_i for the resulting empirical laws on the panels,
(3) now sandwiches the infimum of

    J(nu_0) + B0 ||E Delta||_1                                  (6)

over arbitrary separate distributions on the respective
panels, within the sum of the two error terms. In fact for
the lower bound on that infimum, compare every stage's
minima to those distributions, bound the averaged multiplier
term by B0 ||E Delta||_1 and maximize the expected log
payoff over V policies. For the upper bound use both
regret calculations on the empirical distributions.
The same-path substitution still proves (2) on every
genuine path even with the inter-panel transfers. No
feasibility or minimax theorem is needed. Increasing
B0 to any fixed polynomial is allowed; if the fit fails
with total error <=1/32, (6) on the produced laws is
<5/32. Since J>=-h log g, their total discrepancy is
<(h log g+1)/B0. This gives an explicit alternative at
each failed choice. It does **not** make the separate
laws one distribution on genuine words.

### A consequence using the old memory itself

Take V=U, so J is a sum of row KL divergences from D.
This yields a concrete way to use extra endpoint panels
at **zero increase** in the stored state count. For
example take as shared features all (j,U,letter)
indicators and require each auxiliary panel to hit a
different endpoint under P, optionally with other endpoint
tests. Let l be the vector of their means under D (one
mass-one vector per layer), and L_i the possible vectors
for distributions on panel i. A failed fit with total
error eta/2 at required gain eta implies the existence
of l_i in L_i with

    sum_{i>0} ||l_i-l_0||_1 <= 3 eta/(2 B0),
    ||l_0-l||_1 <= h sqrt(3 eta ln 2).                          (7)

For the second inequality run the V policy of the
empirical base frequencies, using arbitrary transitions
on unused rows. By induction its edge marginals are
l_0. Its full path KL from D equals J by the chain rule.
The absolute probability difference on any event is
at most sqrt(J ln(2)/2): group paths into the event
and complement by convexity, then use that binary KL
in natural units has second derivative >=4 in its first
argument and minimum zero at equality. Taking the event
of positive mass difference proves the full l1 bound;
each layer is a marginal. Thus (7) follows. In particular
if the old edge law fails even this approximate simultaneous
extension, the algorithm buys eta bits on *every* genuine
path without storing even one new tracked point. Eta may
be inverse-polynomial; this is useful for deviations
smaller than a constant per layer.

This is related to the shared marginals of [Q141](
../prefix-laws.md) but uses them to **raise the mass of
every genuine spelling**, not to assert an independent
sampling approximation to the endpoint. Here even a
constant-state output policy can be optimized using panels
of polynomial width. Finding distributions with matching
local marginals and applying their letter probabilities
directly need not give this log guarantee.

## 6. A reserve of replaceable tracks

The following variant allows the best memory to depend
on the genuine spelling. Keep K0 separate policies D_i,
each with its own prescribed state cap. Test every
E_(D_i) S^2 for extraction. If all fail, use the
potential

    phi(w) = (1/K0) sum_i log D_i(w).

All initially uniform gives the same -log M floor at
the start, and always phi<=0. Do **not** implement a
geometric mean of the K0 laws as an automaton.

For each i, use any new memory V_i including a switch
of tracked addresses, and its own base panel with old
and new states and its chosen endpoint tests. Use
auxiliary panels as above. Insert one payoff
l_(R_i)(w_i) for each base panel, plus the single term
lambda dot Delta, and divide the entire objective by K0.
All K0 log predictors see their own sequence of minimizing
paths. The regret bound is the average of their individual
bounds plus m0 B0/(K0 L0). The minimization still splits.
An average-minimum of eta certifies simultaneous *mean*
log growth eta on every genuine word by substituting the
same word into all panels; no fixed i needs to be good on
all those words. Replace each policy by its own averaged
transition rows. Total width and total work remain
polynomial for polynomial K0 and precision bounds. The
same telescoping argument forces an exit or a failed fit.
Equations (4) and (6) now hold with the sum of the base
objectives plus the discrepancy penalty, all divided by
K0.

One concrete implementation is a bank indexed by the N
inputs, with the old memory for each tracking that point
and the last k letters (g^k polynomial). Each new memory
may track a different point. For base i include the old,
new and a least-likely endpoint in (1). Track all three
and the recent k letters for its dynamic program. Add
pair panels for every pair of indices with the union of
their point requirements. Share their trajectories and
state-letter marginals with the base panels. In the
failed alternative the same time and point seen on
two panels cannot arbitrarily change its distribution
by moving between them. The generator does not store
a joint N-point path. These games can also include
coarser labels, reversals for the **tester** via guessed
intermediate states with checked transitions, or other
polynomially testable endpoint consequences. If a
tester has multiple accepting runs its features must
still admit the common genuine-path substitution.
Ordinary deterministic panels suffice throughout.

## 7. A guaranteed gain using the actual gate alphabet

There is a larger unconditional starting gain than (1).
For any fixed q>=1 take q distinct input points and
require their full P images. Under the uniform word law
the joint event has probability

    (1+o(1)) / (N (N-1) ... (N-q+1)).                            (8)

Here h>=H=2^(3r), and q need not be at most three. A proof
is included because independent uniform images or a
one-point mixing statement would not imply it.

Consider the induced random walk on ordered tuples of
q distinct n-bit points, written as q by n binary matrices.
Each uniform positive letter is an involution, including
the no-op, so the kernel is symmetric and uniform stationary.
Call the number of tuple states Dq. We give paths of
length O_q(n) from every matrix X to every matrix Y such
that each directed transition is traversed, with multiplicity,
by <=poly_q(n) Dq paths.

A local subroutine on a bounded number l of columns
can take any list of q distinct l-bit row patterns to any
other such list, preserving their order as indexed by the
rows. Use l>=4 and 2^l>=q+2; complete the partial bijection
evenly using two unused images and use Q24 Section 1's
triple compilation on the l wires. Take fixed column and
gate ties. Since q is fixed, all such traversals take
bounded length, and change only those columns. This is
a statement about positive words in the walk, not new
one-step transitions.

Reserve the first q columns as anchors. For X there are at
most q-1 columns separating all rows: starting from one
class, split a nonsingleton by a differing coordinate
until there are q classes. Include these columns with
the anchors and a fixed bounded number of extra columns
as necessary for the local subroutine. On this set replace
the anchor columns by the q by q identity while leaving
the other columns as they were. The old patterns are
distinct by separation; the new ones are distinct by
the anchors. Do the analogous computation for Y in the
description of its anchored form.

Between the two anchored forms sweep the nonanchor
columns in order. Change just the next column to its
desired value by the subroutine on it, the anchors and
bounded extra columns, restoring all but the requested
column at the end. Finally undo the anchoring of Y.
Only sufficiently large n is needed; q=1 uses no
separating column.

For a fixed state visited while anchoring, guess the
bounded set of active columns and the stage inside the
subroutine (polynomial choices). Outside these columns
the state specifies all of X, leaving O_q(1) bits of
X and at most Dq choices of Y. Use the reverse bound
for unanchoring. During a sweep step guess the step and
the bounded active columns. In all other nonanchor
columns the state gives Y before that step and X after
it. Thus at most qn+O_q(1) bits of the two matrices
are free, and 2^(qn)=O_q(Dq). These counts prove the
claimed congestion even with a polynomial allowance
for repeated visits.

For any real test on this tuple space, write its variance
as the average squared difference over ordered pairs
divided by two. Telescope along each path and apply
Cauchy with the length bound. The congestion bound and
transition probabilities >=1/g on used edges bound the
variance by poly_q(n) times the uniform Dirichlet form
(sum of squared edge differences weighted by the
stationary transition law, divided by two). Hence every
nonconstant eigenvalue is <=1-1/poly_q(n). The no-op
of probability 1/g bounds them below by -1+2/g by
splitting off that identity mass. By symmetric
diagonalization the absolute error of each h-step entry
from 1/Dq is <=exp(-h/poly_q(n)), which is o(1/Dq).
This proves (8) without a claim about mixing on whole
permutations.

Use the tuple as both base tester and new memory when
D is uniform. Section 4 now fits the bridge exactly
before smoothing, so (2)-(3) certify at least

    q n - o(1) - 1/32

bits of growth **simultaneously** on all genuine words
on a missed initial test, from the known table alone.
One can also simply take a whole-law mixture of the
exact conditional and uniform laws here at a cost of
one bit; the positive fitted version is convenient for
further Markov updates. The tuple paths number Dq;
this is polynomial state for fixed q, *not* for q
growing arbitrarily with n.

## 8. Scope and remaining step

The new policy can never be justified just by an
expected posterior likelihood on unspecified words.
Here it comes with a lower bound on log likelihood
on every genuine word in each accepted step. The
guaranteed initial gain is far below the initial
description length h log g. Conditioning afresh on
more and more tracks and keeping them is not a
polynomial-state solution. The first open step is
to continue obtaining inverse-polynomial certified
growth at a fixed polynomial state cap, or obtain
a successful score from the failed-panel alternative,
on enough of Q186's actual queries. The bridge
and panel calculations above do not prove this.
No cryptographic assumption, tests of a premise or
preferred spelling enter them.
