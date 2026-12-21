# Q199. Keeping the effect of rare histories through state mergers

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q198](whole-history.md), [Q197](price-history.md).
**Author algorithm and quantitative alternative.** This does
not prove the unrestricted success bound. No assumption.
We replace one learner per deterministic selector by one
direction per state of a public process. The construction
accounts for rare histories without a factor inverse in their
probability. In particular no random sampling of such a
history is needed. The price is a change of norm in Q198.

## 1. A box game with the same word output

Use Q198 Section 1 exactly: N=2^n, any fixed polynomial
h>=1 bounding the original length, rightmost-first positive
distinct-wire NOT/CNOT/Toffoli words with alphabet G including
a no-op for internal steps. Let P be the table. On a given
positive rival distribution D, write w_x and d_x as there.
Now use the **ordinary sum** pairing on the N^2 entries.
Change the graph vectors to

    [F]_w(x,z) = w_x [F(x)=z],
    f=[P]_w,   b=[id]_w,   c(x,z)=([P(x)=z]-d_x(z))/2.

Thus <c,f>=1/2, score_D(W)=2<c,[W]_w>, and the true path
s_0=f,...,s_h=b consists of nonnegative vectors of l1 norm
one. L_g permutes columns. All menus have l1 norm <=1.
All prices now have **infinity** norm <=1. Keep the root
price c and terminal price zero. The only other change to
(198.2) is replacing the interior residual norms by l1.
The exact unfolding (198.3) applies by l1/infinity duality
and isometry. The prefix transfer now starts a coordinate
with mass w_x c(x,z) as before, since the weight is carried
in the terminal graph itself. The row weight is used once.

The price game returns a literal positive word of score
>=1/64 or, with the **same** sigma formula as Q198,

    sum_i sigma_i < 1/64,      ||z_(i,j)||_infty <= 1.            (199.1)

For precision, perform Q198 Section 3 on the product of
coordinate boxes, with projection by clipping. The total
squared distance from zero is at most J N^2; take this
instead of J in the iteration count. The l2 norm of the
residual tuple is still <=2h by its l1 norm. The best
mass response is unchanged. The projected average regret
bound follows by summing the squared-distance inequality
using coordinate clipping, tolerance 1/256 as there. One
can round the iterates after clipping to a fixed dyadic
grid of mesh <=eta'/(2^18 (J N^2+1)^2) to ensure a fixed
price denominator apart from the iteration count. Indeed
the product Euclidean perturbation is at most sqrt(J N^2)
times the mesh; the squared-distance penalty per update
is at most 4 sqrt(J N^2) times this plus its square. Thus
price precision does not depend on the input menus' rational
denominators. Use a fixed public upper bound on J. This
also handles zero entries and signed intermediate prices.

On price exit include zero alongside each non-root list
of prices, with Z_(t,0)={c} as before. Let H_(t,i) be
the support function of the prices at i in trial t. At
any listed direction v at cut i,

    <L_g u,v> <= H_(t,i)(v) + sigma_(t,i)                         (199.2)

simultaneously for all letters and all previous-cut prices
u (also their convex hull). Last cut b is always listed.

## 2. Selecting with a public random process

Fix any positive integer B bounded by a fixed polynomial
in n. Set

    eta=1/(128h),       T=256h (B+2n+1)/eta.

At each cut j=0,...,h-2 allow any polynomial collection
of processes of width polynomial in N. A process has random
state a before each trial, with a public initial law. After
the prices of trial t are disclosed it uses a public kernel
from a to (a',u), where a' is its next state and u belongs
to Z_(t,j). State spaces can vary with time. Use finite
transition tables with polynomially many entries and
polynomial-bit rational probabilities. Root emits c. The
kernel may depend on **the entire public history including
current prices**, but not on unrecorded past random choices
of this process. All kernels must be computable in bounded
poly(N) time. There is no assumption of independence over
time or convergence of the state law.

No trajectory is actually drawn. The public history consists
of the deterministic computations, including price choices
with fixed ties. Conditional probabilities below are for the
process run on that fixed history. The history itself depends
on earlier **averages**, never on a sampled trajectory.
This distinction permits the prices to respond adversarially
to the inserted directions.

At i=j+1, for each such process and each g in G, maintain
a nonnegative array A_t(a,l), one column per matrix entry l.
Initialize every column to the state probability. At the
start of trial t insert one direction per state:

    v_(t,a)(l) = A_t(a,l)/sum_m A_t(a,m).

Use zero if the denominator is zero. This is a legitimate
menu of l1 norm at most one. Solve the box game once for
all menus together. If no word was found, choose q_(t,a)
in Z_(t,i) maximizing <q,v_(t,a)>. For every outcome of the
currently revealed kernel K_t at a put

    Delta_(t,a,u) = L_g u - q_(t,a).                             (199.3)

Each entry lies in [-2,2]. Update by

    A_(t+1)(a',l) =
      sum_(a,u) K_t(a',u | a) A_t(a,l) (1+eta Delta_(t,a,u)(l)).

Every factor is positive. Only the displayed array is
carried between trials for this process and letter. Its
columns generally **do not** give the same conditional state
law: forgetting these different weights when paths merge
would invalidate the argument. Use a common denominator
per trial for the kernel, multiplying the polynomially
many entry denominators if necessary. With the fixed grid
for prices, all array entries have polynomial bit length
by induction over T. Factors are <=2. The public kernels
must also honor their bit cap under this feedback. The
total number of menu entries includes the number of states
and a factor |G|, not the number of process trajectories.

## 3. What the arrays guarantee

Suppose all T games exit with prices. Let Phi_t=sum_(a,l)
A_t(a,l). By (199.2), the weighted increment for each
state is at most sigma_(t,i) times its total weight, even
for a kernel choosing the incoming price after seeing v.
Thus

    Phi_(T+1) <= N^2 exp(eta sum_t sigma_(t,i)).                 (199.4)

On the other hand, expanding the recurrence on the fixed
history gives

    Phi_(T+1) = sum_l E product_t (1+eta Delta_t(l)),

where Delta_t is (199.3) along the random process. No
conditioning on a terminal state or hidden sign is used in
the algorithm. On any event E of probability >=2^(-B),
ln(1+y)>=y-y^2 for |y|<=1/2 and Jensen give, **for every
coordinate l**,

    E[sum_t Delta_t(l) | E]/T
       <= mean_t sigma_(t,i) + 4 eta + (B+2n)/(eta T).           (199.5)

Indeed retain only that column and that event in the
nonnegative expansion, then exponentiate the conditional
mean log product and use ln 2<=1. This bound holds for
any event, including one chosen after seeing all prices.
By nonnegativity and total mass one of a true s_i it
also holds with Delta_t(l) replaced by <Delta_t,s_i>.
The use of graph vectors instead of arbitrary unit signs
is important here.

Write the loss of a trajectory at cut j on argument s as

    loss_j(s) = mean_t (H_(t,j)(s)-<u_t,s>).

For any true path (198.1) in the weighted convention, use
g=g_i and s=s_i. If some allowed process at j=i-1
has probability >=2^(-B) of loss <=e_j on s_j, condition
on that event in (199.5). The actual q_(t,a) never has
higher scalar product than H_(t,i)(s_i). Consequently

    mean_t H_(t,j)(s_j) <= mean_t H_(t,i)(s_i)
        + e_j + mean_t sigma_(t,i) + 4 eta + (B+2n)/(eta T).

The last step i=h needs no process and no loss: maximize
(199.2) at the listed b. The initial support is 1/2 and
the final one zero. Summing forces

    sum_(j=0 to h-2) e_j
      >= 1/2 - 1/64 - h [4 eta + (B+2n)/(eta T)] > 3/8.         (199.6)

The events at the different cuts need **not** occur jointly.
The process, event and letter for the proof may be different
at every cut. This proves an all-price alternative. In
particular, on **every** true path some interior cut j<=h-2
has probability **less** than 2^(-B) of attaining loss
<=1/(4h) for **each** allowed process. For h<=2 direct
enumeration suffices. If the opposite property can be
ensured for some path on each needed D, Q198 Section 1
gives the full exact identical-word conclusion. The ordinary
deterministic trial and finite fallback conventions are
unchanged.

## 4. A concrete policy covering many switches

Give a public list of m=poly(N) rules for each cut, indexed
independently of the current menu width. Each rule outputs a
current price after seeing all public data, for example by
maximizing on an anchor, a transported anchor or an available
grid guess in Q198 Section 5. Take m>=2, duplicating a rule
if necessary. Let R be any fixed polynomial in n. Choose B
polynomial in n sufficiently large that

    B >= (R+1) ceil(log2 m) + R ceil(log2 T) + 4.

This is possible since log T grows only logarithmically in
B with h and n fixed. For example take B=(n+1)^2 (R+1)
eventually for m<=N^C and fixed polynomials h,R. Use state
equal to one rule index, initially uniform. Emit its reply.
After every trial, refresh to a uniform index with probability
1/T, otherwise keep the old one. A prescribed index sequence
with at most R switches has probability at least

    m^(-1) (m T)^(-R) (1-1/T)^(T-1) >= 2^(-B).

Thus the best rule can change a polynomial number of
times **independently at each cut**, including at times
specified only retrospectively. The calculation does not
enumerate m^(R+1) initial choices. The minimum realized sum
of losses with that many switches, on any given argument
s, is also computable directly by dynamic programming on
time, last rule and switch count. This is diagnostic only;
the construction does not use the true intermediate s.

By (199.6), failure forces a cut where even this switching
benchmark incurs average loss >1/(4h) on the hidden graph.
This is stronger than needing a separate physical accumulator
per switching sequence. It is not an unlimited switch result:
the horizon T grows with B. Neither storing a hidden
polynomial-length spelling in a state (possibly more than
O(n) bits) nor using its gates as repeated free advice
is justified. Nor can one recursively create a fresh state
for every pair of previous state and outgoing gate through
all h cuts without accounting for total width.

## 5. Arithmetic check

[Check](check_selector_chains.py), [record](selector-chains-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library, deterministic:

    python3 -B experiments/20261219-xio-direct/check_selector_chains.py

The compact two-state update on four entries agrees exactly
with explicit expansion through eight trials and 256
histories. It covers fourteen merged state rows, different
column weights, fifteen tail events and a history of
probability 8/6561 with positive cumulative first entry.
The test uses adaptive replies satisfying the one-sided
inequality at the inserted direction. It verifies the
merger arithmetic, not coverage of a genuine path.
