# Growing a successful replacement inside an unknown realization

21 December 2026 on 146675c with the experiment delta.
[Endpoint prices](endpoint-search.md), [local load](local-load.md).
**Unconditional constructive alternative; the list bound
is open.** Use the same parameters and one normalized
pricing round as endpoint search Sections 1 and 4. In
particular W>=2, b0<0 (otherwise use abstention),
T=max(1,s(n)) integer slots, delta=1/(128(T+1)).

Instead of covering all possible prefixes at one depth,
use **one common candidate history at all depths and
all intervals**. A replacement is an active signed
permutation (Q,d), d(z) in {-1,0,1} giving inactivity
or sign. It may have a completely different endpoint
from the subword it replaces. Growth by letters on
either side preserves efficiency. Use only a polynomial
number of tree factors of the sizes in endpoint search,
one of them signed; the others can be full unsigned.
One can always just use literal gates for the growth.

## 1. A linear price without knowing either outside word

In the proof let X_i be the state permutation after
the first i letters of a genuine realization, from
X_0=I to X_T=P. The input before slot i+1 is X_i(x).
At cut j, the state that would lead to output y is
exactly X_j(P^(-1)(y)). Hence replacing the interval
of slots i+1 through j by Q gives weighted payoff
before the constant b0 equal to

    sum_(x,y,z) [d(z) C_xy - |d(z)| (a_x + b_y)]
                [X_i(x)=z, X_j(P^(-1)(y))=Q(z)].              (I)

Indeed for fixed x only one y can meet the condition.
This holds even on the diagonal i=j, for changed
trajectories and for signs evaluated partway through
Q via its own input z. The outside gates have not
been inferred. At (0,T) this is the price of Q itself.

Use variables p_ij(x,x',z,w) for the corresponding
two-time events with arbitrary original input pair.
Introduce a unit two-trajectory flow with endpoints
(x,x') and (P(x),P(x')) for each pair including x=x'.
The coincident case follows one trajectory. To make
the p variables available use additional copies of
these flows for each i carrying a snapshot of the first
state from i onwards. At time j read that snapshot and
the second state; require the unsnapshotted projections
of each copy to agree. Equivalently carry both states
and impose all projected one- and two-record equalities.
Use nonnegative unit-box variables, letter-labeled
transitions, distinctness for distinct inputs and common
letter marginals across all pairs. Also impose the
common marginal constraints of endpoint search Section 4.
Any fixed higher tuple order and number of snapshots
can be included. These are polynomially many variables
and rational linear constraints, denoted by K. Every
literal realization has a deterministic lift. No global
random process is asserted on fractional points.

In (I) replace the last indicator by the corresponding
p_ij entry, calling the resulting linear functional
F_ij(Q,d). At any fractional point the best signed tree
replacement at any interval still costs one Section 1
price call: for each z,w, precompute the three payoffs
by summing over x,y. The load part may now depend on
both z and w; use the resulting edge price for each of
the three leaf signs directly. The matching proof only
uses additivity. One can optimize a tree between any
two fixed outside replacements by pulling this price
back through those two permutations (keeping only
one signed tree). No enumeration of hidden gate words.

## 2. Simultaneous growth

Keep polynomial lists R_ij of **actual replacements**.
Start with identity at all diagonal intervals. Seed
any intervals with endpoint proposals; literal sign
and domain programs are required. Try all printed
full-interval candidates directly. A nonnegative gain
finishes the pricing round. Set

    h_l = -b0 + (T-l) delta,            0<=l<=T.

In particular every diagonal identity on a genuine
history scores >=h_0, by the slack >=1/36. If the
root has not succeeded, some interval of length l<T
on that same history is longest among those having
a stored score >=h_l. Neither its location nor its
length is known. Search for it:

1. Try each such i,j and stored replacement A. Also
   try every setting of the existing adjacent letters
   at slots i (if i>0) and j+1 (if j<T), including
   blanks. Require those letter choices in K.
2. Require F_ij(A)>=h_l. On **every** interval of
   length s>l, including intervals elsewhere in the
   word, require every stored replacement to have
   score <=h_s on this same point of K.
3. Form A_left from the chosen left letter followed
   by A, and A_right from A followed by the chosen
   right letter when those extensions exist. Also
   form A_both when possible. Keep the sign at its
   original place within A. In the linear system
   explicitly require the score at each extended
   interval to be >=h_l too.

The last step is valid on every true history with
the guessed letters: the actual complete modified
permutation and domain are identical before and
after adjoining those slots. Imposing the linear
inequalities separately avoids any need to treat
approximately fixed letters as deterministic.

Use Section 3 of endpoint search on each system with
tolerance delta/8. Rejection excludes exact feasibility.
The longest-interval argument guarantees a returned
point while no full candidate works. On a returned
point append **all** existing extensions. At each
new interval of length s the appended candidate has
score >=h_s+7 delta/8 and every old candidate has
score <=h_s+delta/8. At least one extension exists.
Run direct pricing again and iterate. In addition
one can use the current point to optimize fresh
signed tree hypotheses on any interval, checking
actual full trials even if their fractional scores
were poor. Use polynomial caps on these extras and
the number of rounds. In particular one may select a
**new** transition at either side by price, not just
retain the guessed literal. For the mandatory growth
of a seeded candidate, insist on at most one signed
tree and a polynomial public bound on all factors;
one seed followed by at most T literal extensions
meets it. Empty initial intervals can grow in both
directions, and a one-slot interval touching an end
needs only the available extension. The condition
on all longer intervals is important: selecting an
arbitrary interval that merely misses at one neighbor
would not give the same common history constraints.

**Alternative.** Stop on M mandatory additions to
any one interval, M a fixed polynomial in N,s. There
are O(T^2 M) growth iterations before success or a
cap. In the latter case one has M actual trial words
with signs on that interval, together with M lifted
points of K satisfying the high diagonal and low
earlier-score tests just given. Moreover each point
includes the entire collection of longer-interval
tests from its step, a shorter high-scoring parent,
and the simultaneous extension inequalities. This
certificate uses only the common endpoint. It is not
a sequence of independent one-cut doubly stochastic
matrices. On completion of every pricing round the
local-load theorem applies with exactly its published
length, fallback and comparison conventions.

## 3. Extra valid tests for each new candidate

One can force the same lifted point to answer many
**nonlinear** questions about every stored replacement
at small fixed orders. For example, take any two
intervals with possibly crossing or nested endpoints
and any two replacements in their lists. On one input
x choose the event that the two modified complete
permutations send x to different labels. It is a
linear test on snapshots of x and two pulled-back
output labels, by summing joint indicators as in (I).
For products of a fixed number of such predicates
use a fixed number of additional trajectories and
snapshots. All sums use polynomially many indices
for fixed order. Only impose inequalities valid
for the true histories under consideration.

In particular at a guessed longer-interval upper
bound h_s-F>=0 one may multiply it by any such event
and by its complement, imposing both linearized
inequalities. Do the same for the lower bounds.
For deterministic trajectories these are valid
even when F has both signs. The resulting points
must meet the conditional inequalities to the stated
absolute tolerance before any division by event mass.
This refinement does not require the algorithm to
find an actual common path satisfying the inequalities.

**First gap.** There is no polynomial bound proved
on the number of additions. The true path supplies
the simultaneous feasibility witness, not a way to
select it among the fractional solutions. A useful
next lemma would turn the common histories at a
capped interval into a good full-price replacement,
without requiring exact reachability of any one
history. No full B conclusion.
