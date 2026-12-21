# Price first: shared inequalities on unsampled continuations

21 December 2026, 146675c with the experiment delta.
[Checkpoint](adaptive-checkpoint.md), [Q143 audit](q143-audit.md),
[Q142](../frequency-transport.md). **Unconditional algorithm
and output alternative for every short input; no general bound
excluding the second alternative.** This does not claim comparison B
for all inputs. It uses no premise.

The order of choices matters. Here there is no initial list of
sampled paths or filtered gate marginals. A query changes the
utility of prefixes **before** pruning, using P and all the
previously returned signed words. A discarded prefix yields an
inequality valid on *all suffix words*, including ones that are
never visited. It can prune an unrelated prefix, or be reused
under a different price. Its validity is not estimated using
a pilot with uncontrolled mass on the desired continuation.

## 1. Target and uniform alternatives

[December B](../plan.md), N=2^n, any fixed polynomial bound s,
positive distinct-wire n-bit NOT/CNOT/Toffoli, rightmost gate
first. Matrices have rows indexed by inputs and multiply in
execution order. Let T=max(1,s(n)) (use the public integer bound)
and allow identity in a slot. Let

    0<eta<=1/16 fixed rational,   W=2^floor((1/2-eta)n).

Let M be any polynomial-in-N positive integer resource cap.
For all sufficiently large n there is a bounded deterministic
poly(N,s,M) table-only algorithm with the following alternative:

1. Return an explicit Q142 experiment satisfying (142.1), paths
   of length <=T, or
2. Return one concrete price D, one remaining length 1<=t<T,
   and M actual prefixes U_i of length T-t with M associated
   rational matrices X_i. Their prices C_i=U_i^T D have

       |<C_i,X_i>| >= a_t - delta/8,
       |<C_j,X_i>| <= a_(t-1)+delta/8       (j<i),              (A1)
       |<C_i,Q>| <= a_(t-1)        for EVERY t-slot product Q.

   X_i is nonnegative, with each row and column sum within
   delta/8 of one. The final universal bound has a polynomial
   proof by the actual search transcript, not by inspecting
   every product. Here

       a_t=2/W+t delta,     delta=1/(W T).

   In particular the prices are transports of the **same**
   public matrix. There is also a common high-scoring true
   product P at the root. No X_i is being asserted to be a
   legal product, even randomly. The same alternative holds
   with all the extra valid tests in Section 4.

The first alternative gives eventual length 2^floor((1-eta/400)n)
by Q142 since T<=N^(eta/4) eventually. Use its literal printer
and verification, public maximum with s(n)+6, padding by two
and five and its finite conventions (n=0 empty, n=1 parity).
On the other alternative use padded source with no comparison
claim. Thus every tape is exact. On passing tables the output
is identical given either spelling, including different lengths
and any polynomial number of fresh calls.

## 2. A price tailored to each round

Use N^2 active questions (x,y) with normalized weights w, starting
uniform, positive orientation on y=P(x) and negative otherwise.
Set D_xy=w_xy times the orientation, u=sum_x w_(x,P(x)).
Thus ||D||_1=1 (entrywise), <D,P>=u. If u>=1/16, seek any word
Q with |<D,Q>|>=2/W. Use the sign giving the absolute value.
If u<1/16 use identity with its better sign, even if its price
is zero. In either case, denoting the orientation by b_xy and
c_xy=1/W on true entries and -1/(4W) elsewhere, the gain

    g_xy = sign b_xy Q_xy - c_xy

has w-average >=1/(8W). In the second case use
(1-5u)/(4W)>1/(8W). In the first case 2/W-u/W suffices.

Multiply unnormalized weights by 1-g_xy/(64W), repeat for
16384(n+1)W^2 steps, and output the uniform list. Indeed
|g_xy|<=2; total weight after R steps is at most
N^2 exp(-R/(512W^2)), while a question with nonpositive
cumulative gain has weight >=exp(-R/(1024W^2)), using
log(1-v)>=-v-v^2 at |v|<=1/2. This would contradict the round
count. Thus both Q142 inequalities hold strictly; no rule on
the unsigned mass of wrong occurrences is needed. The price
varies with the **actual** successful paths. A list made after
fitting P is essential. Rational sizes are polynomial by common
dyadic denominators on the unnormalized weights.

## 3. Generating a path or a reusable inequality

Here is the second, inner search for u>=1/16. At remaining length
t maintain a list of upper bounds |<C,X>|<=a_(t-1). Initially
empty, these are enforced in addition to the doubly stochastic
constraints. Use a fresh list per price for the alternative (A1);
in earlier rounds one can also retain all proved inequalities
as extra constraints. Only **valid** upper bounds travel to
other queries; the associated fictitious matrices do not.

Given a prefix U and t remaining slots, a suffix X gives total
utility <D,U X>=<U^T D,X>. Start at U=I,t=T. In a call:

* If t=0 compare the actual price with a_0, returning this path
  on success or the exact bound otherwise.
* Ask whether any matrix X satisfying the common constraints
  has |<U^T D,X>|>=a_t. Try both signs. The procedure below
  either certifies that neither is feasible or gives a matrix
  violating individual inequalities by at most delta/8.
  Infeasibility returns the bound a_t without expanding.
* On an approximate witness try all literal choices G including
  identity, recursing on U G,t-1. One may sort choices by
  their own relaxed upper prices, or by any actual pilots in
  Section 4. Stop on any full success. If **all** fail, we now
  know |<U^T D,Q>|<=a_(t-1) for every t-slot Q, since each
  possible first letter has just received a certified bound
  at that level. Append that new inequality and its witness
  to the t list and return the bound. Stop with alternative
  (A1) as soon as one list has M such additions.

Every inequality is proved inductively, including those relying
on earlier inequalities at other prefixes. The time order of
proof is acyclic. Use strict failure below the threshold when
checking an actual word. A root failure without a cap event
would contradict <D,P>=u>=1/16>3/W eventually, because some
padded program of length T realizes P. No copy of that program
is read. In particular no new bound at length T is needed.
Before stopping, every expanded node that returned without
success has added an inequality, and at most T+1 expanded
nodes are on the current stack. Thus O((1+T M)(1+|alphabet|))
calls suffice in a round. A witness at a fixed t saw all prior
inequalities there, giving (A1). Repeated visits to an identical
price after it has a new bound cannot yield another witness.

For completeness a bounded weak feasibility implementation uses
the elementary projection rule of Q141 Section 6. Work after
normalizing inequalities to coefficients of absolute value <=1;
the listed ones already satisfy this. Start at zero, split
equalities both ways, impose the unit box. If an inequality
v.x<=b is violated by more than e=delta/16, subtract e v/(v.v).
A zero violating normal means immediate infeasibility. Were
an exact feasible point in the box to exist, squared distance
to it would decrease by >=e^2/(v.v), starting at most the
dimension. Thus beyond dimension squared divided by e^2
updates, exact feasibility is excluded. On an approximate
answer clip negative entries to zero and those above one to
one, using e/(N^2+1) instead of e in the updates so the
total loss per original inequality is <=delta/8. Replacing
N^2 by the total dimension works with more coordinates.
All normals are fixed during one call; every update adds a
rational of bounded polynomial bit size, so accumulated
denominators have polynomial bit lengths. The ordered violated
indices suffice to check the negative certificates by replay.

## 4. Stronger searches within the same alternative

**Arbitrary subinterval constraints.** At time t one need
not just impose the cuts on the final matrix. Introduce
matrices of one- and two-record transitions for every
subinterval of the t slots, and shared nonnegative joint
probabilities of two specified subinterval transitions,
including overlapping intervals. Demand all marginalizations,
identity on empty intervals, and row and column sums. For
adjacent intervals (i,j),(j,k), for fixed starting tuple x
and final tuple z require the (i,k) entry to equal the sum
over tuples y of the joint moments for x->y then y->z.
For intervals of one letter take a common distribution of
that letter with the actual joint entries. On each interval
impose the known cuts at its length, or longer (padding).
These all have literal point-mass witnesses. So do their
linear lifts obtained by multiplying each constraint by event
indicators and introducing the corresponding joint entries
at any fixed total order. This enforces the inequalities
inside contexts, not just on the aggregate. Use a fixed
polynomial-size set of such coordinates and verify only
identities valid for an actual path. The same feasibility
argument applies, and the transcript now gives matrices
extending to these approximate local solutions. No exact
global law is inferred from them.

**Before expansion.** On any tested price one may generate
a provisional path by the price-dependent selection below.
Use any public product graph for the remaining letters, with
pilot probabilities also allowed to depend on this price and
prefix. With current transported price C, cache the exact
second moment of <C,Q> from two synchronized executions.
At each choice take the child with the largest conditional
second moment. Each update is just left multiplication of
the path matrix, hence a coordinate permutation on the
remaining linear price. The final path has squared utility
at least the initial expectation, without retaining a
target-independent set of paths. One can repeat on conditional
graphs with arbitrary public constraints of polynomial state
size, or use these actual scores to order the branches.
Accept only actual paths with price >=a_0 in absolute value.
The cuts are justified by exhaustive **branch** failure,
not by lack of a good pilot. In particular pseudomarginals
from the previous paragraph cannot be sampled as if they were
one graph, and cannot certify a price by themselves.

## 5. What is missing

The resource cap concerns newly separated functionals at
one time, not the alphabet size or a fixed lookahead. A proof
that some polynomial cap rules out the second outcome along
the actual adaptive prices would complete this route. The
pairwise implication ||C_i-C_j||_1>=3 delta/4 for i!=j
follows from (A1) and the unit box, but packing by that metric
is not sufficient in N^2 dimensions. Nor does an arbitrary
sequence satisfying the displayed triangular inequalities
show that the actual algorithm can be forced into that state.
The strongest missing step is to bound the sequence of
*certified* cuts, or convert such a sequence back into a
successful path. No assumption to that effect is made.

The [overlay](adaptive-overlay.md) supplies a positive pricing
step **before** the recursion. It increases the allowed output
candidate price to L, without changing T for suffix inequalities.
The cap alternative then has the additional restriction that
the true weights past their largest m have normalized maximum
atom O(1/(m W)).

## 6. Finite checks

At 146675c with the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_adaptive.py

[Script](check_adaptive.py), [raw counts](adaptive-results.json).
On two wires use identity, both NOTs and both CNOTs, T=5.
Use all 24 targets, uniform or 5:3:2:1 true weights and
threshold denominators 3, 4 and 8 for arithmetic checks only.
Use a stronger finite outer test over **permutations** satisfying
all previous bounds, not the fractional weak solver, and compare
against all true suffix products. All 144 searches succeeded,
265 new bounds and 192 reuses, with every new bound valid on
the true products and its witness outside the true list.
Also 86,868 checks of the cyclic arithmetic at widths 2 to 8
and 2,304 conditional rows of the overlay at (u,m)=(2,4),
(3,4),(2,8), including overlapping label sets, parity and exact
uniformity outside S. No extrapolation to a polynomial cap.
