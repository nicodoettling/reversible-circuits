# From the failed Q188 panels to a literal vote

Role 2 on 146675c with direct drafts.
[Posterior Section 8](word-posterior.md), [Q188](../word-marginals.md),
[Q186](../uniform-word.md), [Q134](../component-probes.md),
[contract](../plan.md). **Unconditional extraction procedures,
quantitative sufficient conditions. I do not have a proof that
every failed panel gives enough score.**

Keep positive n-wire NOT/CNOT/Toffoli with distinct wires,
unordered controls, chronological lists here and rightmost first
in products. N=2^n, 0<beta<=1/128 fixed rational, r=floor(beta n),
d=floor(r/2^28), p=2^-d, H=2^(3r), L=2^(floor(n/2)-5r).
Take h=H for the searches here. Denote the promised shear
table by P. Set

    c(y)=(-1)^last(y),    f(x)=c(P(x)),
    S(w)=E_x f(x)c(w(x)).

The only publication is an actual word of length <=L with
the last bit designated or blank. Verify its true score
before using it. Any menus, trials and ties below are
table-only and bounded poly(N), so comparison is equality
for equivalent inputs, including unequal lengths. This is
a way to use the samples already produced by the finite
path games, not a premise about a hidden distribution of
source spellings.

## 1. Signed transport from the panel witnesses

Use the empirical minimizers in Section 5 of the posterior
note. Have one panel enforcing W(x)=P(x) for each x (or use
larger panels containing it). Let nu_x be the explicit law
of its paths. Multiple such panels may be averaged. Crucially
the only point on which nu_x must be correct is x. We do
not use a coupling between these laws and we do not need
to invert any estimated marginal system. The formulas
also work with any other explicit paths having this one
guarantee. The extra shared marginals matter in Section 4.

For each cut i in 0,...,h form the following real vector
on physical states:

    F_i(z) = sum_x f(x) Pr_(w~nu_x)[w_[0,i)(x)=z].

Use the normalized inner product (1/N) sum_z, with no 1/N
inside F_i. Then F_0=f and F_h=c by the **full endpoint**
constraints and bijectivity. We need not assume any
intermediate aggregate occupancy is uniform. In particular
F_i is not defined by dividing by a potentially small
occupation probability.

For i<j put the segment words w_[i,j) into bins a by literal
equality, equality of action tables, or some refinement.
Each bin must give a definite permutation U_a. Write U_a
also for the orthogonal operator on tables transporting
values **forward**, (U_a B)(y)=B(U_a^(-1)y). Form

    B_a(z) = sum_x f(x) Pr_(nu_x)[w_[0,i)(x)=z,
                                   w_[i,j) in bin a].

The bin notation is local to i,j. Direct summation gives

    sum_a B_a=F_i,           sum_a U_a B_a=F_j.                  (1)

These identities do not assert that a random segment applied
to a random state follows the empirical transport. No
program for the B_a tables is used during execution.

## 2. Choose cuts by the loss of independent splicing

Pick positive probabilities q_a summing to one on the
segments used at this interval. Omitted bins must have
zero B_a. Define

    cost(i,j;q) = sum_a ||B_a||^2/q_a - ||F_i||^2
                = sum_a ||B_a-q_a F_i||^2/q_a >= 0.             (2)

The best weights are proportional to ||B_a||, by Cauchy,
not necessarily proportional to frequency. The optimized
cost is the square of the *sum* of norms minus the norm
squared of the sum. If all B_a=0 choose any one segment.
Grouping by equal action cannot increase the optimum,
by the triangle inequality. Another useful bound is
obtained by reversing the flow: with U_a B_a in place of
B_a the first term does not change and one subtracts
||F_j||^2. The difference telescopes to zero over a full
segmentation.

Here is an exact rational implementation. Omit zero
vectors and round each positive norm up to a dyadic r_a
within a factor 1+xi, xi=2^(-10n), using squared comparisons,
then take q_a=r_a/sum r_a. This costs <=(1+xi) times
the optimum **first term**, because sum r_a is at most
(1+xi) sum ||B_a|| and sum ||B_a||^2/r_a<=sum ||B_a||.
All rationals have polynomial bit lengths by the explicit
empirical supports. Also sum ||B_a||<=sqrt(N), by bounding
each norm by its unnormalized l1 mass divided by sqrt(N)
and summing over the N starting points. Thus even over h
intervals the rounding overhead is <=h N xi. One can try
other specified weights, including common observed laws,
taking the best actual cost on each interval. Compute the
least total cost E by shortest path on the h+1 cuts. Every
interval is legal, including a single letter and a whole
word. No preference for equal-size chunks is needed.

**Extraction.** There is a deterministic literal concatenation
of the chosen blocks of length <=h with signed score at least

    (1-E)/(1+E).                                                (3)

In particular E <= (1-4p)/(1+4p) suffices for a Q186 hit
of score >=4p. There may be exponentially many possible
concatenations. Only one is printed and it need not have
occurred on any panel.

For the proof use independent draws of the selected
blocks with the selected probabilities. Write G_h=c and
for consecutive chosen cuts i,j put

    G_i = sum_a q_a U_a^* G_j,      U_a^* g(z)=g(U_a z).

Then alpha=<F_0,G_0> is the mean score of the new word.
From (1), the gain <F_j,G_j>-<F_i,G_i> is

    sum_a <B_a-q_a F_i, U_a^* G_j-G_i>.

The sum over a of q_a times ||U_a^*G_j-G_i||^2 is exactly
||G_j||^2-||G_i||^2. This uses full permutations, not
stochastic maps separately at each point. Apply weighted
Cauchy once over *all* blocks, bins and states:

    1-alpha <= sqrt(E (1-||G_0||^2))
             <= sqrt(E (1-alpha^2)).

This gives (3), including alpha=1 separately. No factor
for the number of cuts multiplies E. In particular if a
transition is already independent in the signed sense
B_a=q_a F_i, its cost is zero even if many original
trajectories visit different physical states.

Choose the first segment maximizing the mean score with
the later ones still random, then the second given that
choice, and so forth. Each comparison is a table inner
product with the stored G_j, and averaging proves that
the score never decreases. All G_j are rational with
polynomial bit lengths: clear denominators per block and
multiply along the chosen segmentation. The state tables,
the original panel paths and the cut selection disappear
entirely from the emitted word. The proof uses no favorable
initialization of the last r inputs.

## 3. Cancellation and common contexts

Here are stronger computable costs. Even if the panel law
depends heavily on the specific x, it may transport its
**signed field** with little mismatch.

First, at a fixed z group all a with the same U_a z.
Sum B_a(z)-q_a F_i(z) and q_a inside that group before
squaring and dividing. This only decreases (2) and is
valid because the second factor in the Cauchy proof is
identical across that group. A site with all successors
identical now costs zero unconditionally.

Second, put T=sum q_a U_a and solve on the output states

    R_ij = F_j - T F_i,       (I-T T^*) v = R_ij.                 (4)

There is always a solution. In fact (1) gives a feasible
set of adjustments b_a=B_a-q_a F_i with sum b_a=0 and
sum U_a b_a=R_ij. A vector in the kernel of I-T T^*
has every U_a^* image equal to its T^* image, by the
same variance identity. Thus it pairs to zero with R_ij.
The choice

    b_a^min = q_a (U_a^* v - T^* v)

obeys the two adjustment equations. In the inner product
with weights 1/q_a it is perpendicular to differences of
feasible solutions by those same equations. Consequently

    cost_min(i,j;q) = <R_ij,v>                                 (5)

is the exact minimum replacement for (2) at the given q.
All action duplicates and all circulations with zero net
input and output contributions have now been removed.
The replacements are signed proof vectors only. The
**actual generator** still draws ordinary positive words
with probabilities q. One can try weights from the panels,
a biased baseline, or their prescribed rational mixtures
and use (5) with shortest paths. For new bins outside the
original support put B_a=0; retain positive weights on the
other bins. Singular systems are solved by rational
elimination, fixing free coordinates. Minor bounds yield
polynomial bit lengths. Solves on different intervals
do not feed unrounded matrices back into each other.

### Carry a shared path statistic through many cuts

A context at a cut is any polynomial-range label attached
to each panel occurrence. The context assignment can even
use the whole observed witness and x. Take singleton
contexts at 0,h. Write pi_i(u) for the probability of
label u under uniform x and then nu_x; omit zero labels.
Use the field F_i(u,z) from Section 1 with the additional
indicator of label u and **divide by pi_i(u)**. For each
source context u use bins (a,v) including the destination
context v at j. Define B_(u,a,v) with the two indicators
and the same divisor pi_i(u). Then

    sum_(a,v) B_(u,a,v)=F_i(u),
    sum_(u,a) pi_i(u) U_a B_(u,a,v)=pi_j(v) F_j(v).

Use any conditional probabilities q(a,v|u) on these
labeled segments giving pi_j from pi_i. In particular
the actual empirical transitions, pooled over x, always
work and are positive on the required bins. The new
sampler takes one segment and its accompanying next
context, not an independent context at every position.
It never receives the actual evaluated input x.

With the pi-weighted field norm, the operator taking
input fields to their output has adjoint

    (T^*G)(u) = sum_(a,v) q(a,v|u) U_a^* G(v).

Now (2) uses the pi_i-weighted mean over u of the same
local costs, and (4)-(5) hold with these adjoints.
Indeed sum the conditional variances using pi_i q;
the first sum of squared norms uses pi_j exactly.
This proves contraction and the kernel statement in the
weighted spaces. The minimum adjustment on bin (u,a,v)
is q(a,v|u) times the output potential pulled back by
U_a^* minus its conditional average, with q multiplying
the entire difference. The same telescope proves (3).
All choices of context at each cut can be vertices in the
shortest-path calculation, with interval costs for each
pair of choices. The initial and final fields still have
norm one. With hidden contexts, fix a whole transition
including v when maximizing conditional expected score.
There is no need to evaluate the context of a new splice
by running a panel on it. Contexts are discarded before
publication.

## 4. What a biased failed panel can force

Here is a specific sufficient bound on paths in Section 5
of [the posterior note](word-posterior.md), using their
actual empirical laws. Use common time cuts and the
machine state from a biased baseline as contexts (forget
it at h). On one interval with source u, let e=(a,v)
denote a bin and put

    m_e(z) = sum_x Pr_(nu_x)[u,e and current state z] / pi_i(u),
    b_e(z) = B_(u,a,v)(z),   q_e=E_z m_e(z).

The q_e are exactly the empirical conditional probabilities.
This display explicitly avoids assuming the separately
fitted point flows are doubly stochastic. When m_e(z)=q_e
at every z, b_e(z)=q_e y_e(z) with |y_e(z)|<=1.
Let ybar=sum_e q_e y_e and choose a most probable e*.
The local cost before (5) is

    E_z sum_e q_e (y_e(z)-ybar(z))^2
       <= min(1-||F_i(u)||^2, 4(1-q_(e*))).

The second inequality compares to y_(e*) instead of the
best constant at z. Costs can instead be charged only
at sites with different (U_a z,v), grouping identical
successors as above; at such a site one may use the
largest **combined** successor probability. Thus large
uncertainty about the letter itself can be free.

For the literal empirical laws without this balance, clip
b_e(z) to [-q_e,q_e] and write

    D_u = E_z sum_e (m_e(z)-q_e)_+^2 / q_e.

Use only q_e>0. Clipping changes the weighted norm by
<=sqrt(D_u), since |b_e|<=m_e. Subtracting q_e times
the sum over e is an orthogonal projection in weights
1/q_e. Thus the original cost is at most

    ( 2 sqrt(1-max_e q_e) + sqrt(D_u) )^2.                       (6)

At one-letter cuts let l_i(u,a) be the actual baseline
edge law and lhat_i the empirical one. If the panel
enforces joint comparisons of these marginals as in
(7) of the posterior note with V=U, averaging those
inequalities over endpoint panels gives

    sum_i ||lhat_i-l_i||_1 <= h sqrt(3 eta ln 2)
                                   + 3 eta/(2 B0)

for the specified star of comparisons (use the larger
actual discrepancy if using a different network). Here
the new context is determined by the old context and
letter, with terminal memory discarded. Hence

    sum_(i,u) pi_i(u) (1-max_e q_e)
       <= sum_i (1-sum_u max_a l_i(u,a))
                        + sum_i ||lhat_i-l_i||_1.

This follows just by bounding the change of a maximum
by the l1 change of its row. With Dtot=sum pi_i(u) D_u
over the same cuts and RHS above equal to b0, Minkowski
gives total cost <=(2 sqrt(b0)+sqrt(Dtot))^2. If this
is <=(1-4p)/(1+4p), a literal hit follows, without
searching for the true trajectory. The exact cost (5)
can be much smaller than this sufficient estimate. No
conclusion that an arbitrary failure enforces small
Dtot or a suitably biased baseline is needed or claimed.

One way to constrain the occupancy term is to use pair
panels on distinct inputs x,x' sharing both single-input
edge statistics including the current physical states.
Such panels forbid the two trajectories from colliding,
but pairwise consistency **alone** does not imply
sum_x Pr[z|x,e]=1. For a genuine balance certificate
one can instead also introduce, for each fixed cut i
and state z, a panel following the **unique inverse**
trajectory of z back to cut zero. It guesses a starting
input, follows it forward through i and accepts only at
z. For any path exactly one guess works. Compare the
indicators of (starting input x, context u, bin e) in
this panel with (state z, u,e) in the panel for x.
Compare also its (u,e) marginal to the common one.
On a genuine path these statistics agree, so the signed
panel transfers still cancel. The accepting-run search
is a shortest path with one extra N-state trajectory
and a remembered initial label. For a one-letter bin
or a fixed polynomial-range recognizable segment bin
the panel sizes and numbers remain polynomial.

In exact agreement, summing over the initial guesses
gives precisely m_e(z)=q_e. With discrepancies, the
unnormalized absolute errors are bounded by the sum of
the corresponding comparison errors, by the same sum
and triangle inequality. Use actual counts in (6) or
(5), especially at rare bins. This adds a constraint
not obtained just by comparing one-letter gate laws.
The inverse here is the ordinary inverse of a **known
permutation word on an enumerated state**, not any
private inference.

### Removing a rare-bin denominator

For the inverse panels the preceding calculation also
works entirely with absolute errors. In the gain identity
replace b_e by its clipped version from (6). The absolute
error from the replacement is at most twice the sum of
the mean absolute clipping changes, since the current
continuation table on any state and its conditional
average lie in [-1,1]. Write

    eps = sum_(i,u,e) pi_i(u) E_z (m_e(z)-q_e)_+ .

Denote by Eclip the sum of (2) for the clipped vectors
centered at their own sum, with context weights pi_i.
Then

    1-alpha <= 2 eps + sqrt(Eclip (1-alpha^2)).

There is no inverse occupancy on the right when eps is
written using raw frequencies. In particular with total
comparison discrepancy Delta, compare each x panel's
edge mass via the base to the pooled empirical edge mass
once, and the inverse panel's edge law via the base once.
At fixed i,u,e,z the unnormalized error pi_i(u)|m_e(z)-q_e|
is bounded by the sum of the x-to-inverse errors there,
the inverse-to-base error on (u,e), and the base-to-pooled
error on (u,e). Sum, averaging over z. When all x edge
laws are compared directly to the base, the last pooled
error is bounded by the mean x-to-base error. Thus eps
<=3 Delta suffices (even Delta suffices for disjointly
indexed comparison coordinates). For example
2 eps+sqrt(Eclip)<=1-4p is enough. Here no small estimated
conditional probability has to be inverted. This argument
still needs control of the signed fluctuations themselves.

## 5. Use squared scores and many continuations

The whole interval calculation can use two simultaneous
inputs. Give one panel each ordered pair of inputs,
requiring both endpoints. On the N^2 physical states
take f tensor f and c tensor c and U_a tensor U_a,
using the **same** segment on both points. Repeated
points are harmless. Use the same empirical panel
path for that pair. The endpoints satisfy (1) because
P times P is a permutation. All calculations, including
the linear solves, are still polynomial. The resulting
alpha is now E S(w)^2 and the conditional extraction
chooses a single word maximizing the conditional second
moment at each step. A cost <=(1-16p^2)/(1+16p^2)
suffices for a hit. It is not necessary to guess a
polarity of a trajectory at a cut.

Conversely, no energy criterion need be used to *try*
the splices. For every candidate law the first and
second moments can simply be computed by propagation.
One can generate many trial laws using a common
polynomial list of segmentations, occupancy weights,
and choices of contexts, and mix their whole-path
laws, with no constraint that one law is the fitted
policy of the game. [The score reader](panel-vote.md) uses these
same moments even when no individual moment guarantees
a hit.
