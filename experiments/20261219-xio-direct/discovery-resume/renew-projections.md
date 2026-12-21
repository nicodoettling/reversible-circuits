# Renew an arbitrarily chosen first projection

21 December 2026 on 146675c with direct drafts.
[Checkpoint](two-fronts-checkpoint.md), [two fronts](two-fronts.md),
[folded slots](folded-slots.md), [Q195](../split-prediction.md),
[Q186](../uniform-word.md), [Q185](../sparse-routes.md).
**Unconditional change of coordinates and decoder. Conditional
comparison B transfer; no all-source first reader yet.**

Suppose there is a uniform way of predicting *some* public
linear projection of a short reversible source. Calling it
again after a fixed linear change of coordinates need give
no new information: the new projection can pick exactly
the old forms. The point here is that the **first answers
themselves** give seeds for nonlinear changes that force
rank growth, even if the new projections are chosen after
the changes. A fixed number of useful calls per point is
enough. Which calls are useful need not be common to all
points.

## 1. Sufficient task

Use N=2^n, 0<beta<=1/128, alpha=beta/4,
r=floor(beta n), d=floor(r/2^28), p=2^-d, H=2^(3r),
h=floor(alpha n/2^18). Let 0<gamma<=1/4 be a fixed
rational, k=floor(gamma n), q=ceil(2/gamma)+2. For
definiteness take 1/32<=gamma<=1/4. The following
form of the task suffices:

* For **every** fixed polynomial bound on n-wire positive
  NOT/CNOT/Toffoli words (distinct wires, rightmost acts
  first), for each endpoint R select a rank k linear
  output map J(R) by a bounded poly(N) table procedure.
  It is allowed to be completely different for different
  endpoints. An externally specified projection is not
  required.
* For the single projected task J(R) R have a Q195 producer
  of absolute uniform correlation >=2p in expectation over
  its Q186 charts, masks and coins. Use the same query
  length H, whole-response comparison and bounded generation,
  but allow response log length

      floor(n/2)-ceil(13r/8).                                  (1)

  Q195's first length L_minus fits inside (1). There are **no**
  later or inverse projection tasks on R in this hypothesis.
  The procedure must apply also when the short source is
  reversed or postcomposed by another polynomial-size word.
  A guarantee only on one fixed input P and its projection
  is not the hypothesis.

Then Q185 supplies comparison B for the original polynomial
source bound at its eventual length 2^floor((1-alpha/20000)n),
with bounded poly(N) work, all-tape exactness and no extra
wires. All calls are at the **same n**. Use the given bound
for the first task and a fixed larger polynomial bound for
transformed sources; their projections need not agree. The
projection choice can even use public coins if utility is
guaranteed for each choice and the choice is made from the
common table and coins, prior to the questions. We use the
deterministic version.

More generally the proof uses only

    3(q+1)d+O_gamma(log n) < h,    gamma/4 > alpha/50.          (2)

For any smaller fixed gamma one may choose beta small enough
and decrease d, for example use floor(gamma r/2^30) instead
throughout the task and proof. This asks for a stronger
correlation. No statement for sublinear k is intended.

## 2. Coordinate changes robust to the next choices

Fix an orientation R=P or P^(-1), y=R(x). Complete J(R)
to a public invertible linear change so that from now on
the first k coordinates of y denote the first prediction
target. In formulas below restore this change before acting
on the original output. Write

    l=ceil(3 log2 n),   M=2^l,    t=floor(k/l).

Use t disjoint groups of l coordinates among those k, with
group projections S_i and complementary coordinates C_i.
For each group independently choose M uniform invertible
(n-l)-by-(n-l) binary matrices A_(i,z), z in {0,1}^l.
Consider the genuine new source having output

    W_i(y) = (S_i y, A_(i,S_i y) C_i y).                       (3)

This is a permutation. It has polynomial length: permute
wires, then for every z apply a linear elimination circuit
conditioned on that exact seed. Mixed controls are realized
by positive gates using NOT conjugation and the borrowed
bit recursion of Q24 Section 1. A conditional row addition
has l+1 controls and a spare eventually; the completed
operation fixes all other coordinates. M<2n^3. Include
the initial linear change. In particular these new sources
are **not** precomposed with an expensive learned route.

For fixed z the corresponding linear map on all n coordinates
is denoted W_(i,z), using that matrix unconditionally. Write
J_i for the new rank k projection chosen at the endpoint
(3) after R. These choices may depend on the tables of all
the matrices; the following event is uniform over them.

**Simultaneous rank property.** Except with probability
2^(-Omega_gamma(n^3)), for every i, every rank k linear J
and every subspace V in the kernel of the first k coordinates,
all but at most M/n seed settings satisfy

    rank((J W_(i,z))|V) >= min(dim V, floor(k/2)).               (4)

To see this, fix i,J,V and fix that many independent
directions in V. They have zero seed part. On the other
coordinates J has rank >=k-l, since deleting l columns can
lose at most l. A given nonzero combination maps by the
random matrix to a uniform nonzero vector on the complement.
The chance it vanishes under the restriction of J is
<=2^(-(k-l)). Union over combinations gives failure
probability <=2^(floor(k/2)-k+l)<=2^(-k/3) eventually.
The zero-dimensional case has no failures. The chance
that at least u=ceil(M/n) independent settings fail is
at most M^u 2^(-ku/3). This permits a union over t groups
and <=2^(2n^2) choices of J,V by listing matrices and
padded spanning arrays in the **proof only**. Sampling
can use capped independent-column draws as in Q185, with
an additional negligible exhaustion probability. No search
over all subspaces is used in compilation.

## 3. A pointwise rank cover with constant tuple length

Condition on good matrices and **all** the projection choices.
The input now ranges uniformly over the whole domain. Because
R is a permutation, the disjoint seeds S_i y are independent
uniform, including for this fixed set of choices. This step
is a counting argument, not conditioning on any prediction
being correct.

Starting from the kernel V of the first k bits, visit groups
in order. At i intersect V with the kernel of J_i W_(i,S_i y)
if (4) holds, otherwise leave it alone. Record each successful
group until V=0. Before visiting i, V is determined by earlier
seeds, so failure has conditional probability <=1/n, even
though V can be chosen adaptively. After q successes there
can be no remaining direction since q floor(k/2)>=n eventually.
Thus the fraction of inputs still unfinished is bounded by

    2^t n^(-(t-q+1)) <= 2^(-gamma n/4)                         (5)

eventually. Indeed any specified subset of t-q+1 failures
has probability at most that power by successive conditioning,
and t log2 n = gamma n/3 + o(n). Count no more failures after
completion, so this also covers early termination.

Consequently outside (5) there is a tuple I of <=q groups
for which the first k coordinates together with the forms
J_i W_(i,S_i y) for i in I have full column rank n. Their
values are precisely the available projected outputs. The
unknown itself determines the linear system, **but the
initial projected bits specify all its needed seeds**.

## 4. Physical decoding

Call the first-projection procedure on R and each of the
t transformed sources. Apply Q186 Sections 2-4 independently
to each, obtaining lists of log length <=3d+O(log n) of
maps predicting the corresponding k-bit outputs. These are
maps on x, not on one another's outputs. The Q186 proof
only uses the n-bit *input* for the incidence estimate.
Also apply Section 5 to obtain a separate accurate map for
each projection in the forward orientation. The exceptional
point count per task is <=N 2^(-r)/p^2 apart from negligible
failure. Conditional on the fixed sources these guarantees
are simultaneous by union. No independence of exceptional
input sets is assumed.

For each tuple I of at most q groups, choose one index of
the first list and one from each indicated list. These
choices give a single candidate n-bit map. Precompute for
all seed settings of the tuple a fixed linear left inverse
of the stacked matrix, flagging insufficient rank and
returning a fixed default in that case. There are at most
M^q settings per tuple and O((t+1)^q) tuples, both poly(n)
for fixed gamma. Use the proposed first k bits to choose
a setting and apply its inverse to the proposed values;
undo the initial coordinate change. This requires only
balanced equality tests, XOR trees and an OR over the
settings, with O_gamma(log n) depth above the k-bit reads.
There is **no** dynamic linear-system solver in the printed
word and no sequential evaluation of q readers at nonlinear
addresses.

For x outside (5) and the projection exceptions, use a
successful tuple and correct list entries; this reconstructs
y exactly. The total log count is at most

    3(q+1)d + O_gamma(log n) < h,

since q<=66 and h=256d+O(1) at alpha=beta/4. Repeat for
the opposite orientation to get both Q185 lists. For V
use the accurate projected answers; among all tuples take
the first one whose stacked matrix has rank n for those
proposed seed values. Rank flags are precomputed, so testing
first occurrence over polynomially many tuples still has
O_gamma(log n) depth. If the projection values are all
correct and (5) does not apply, the result must be right.
Thus the total exceptional count on either side, also after
pulling back inverse errors by P, is at most

    O_gamma(n) N 2^(-r+2d) + 2 N 2^(-gamma n/4)
        <= N^(1-alpha/50)

eventually at the stated parameters.

The Q186 list prices with (1), including slot selection
and Q134, give after the polynomial multiplicity from
logarithmic decoding depth

    2^(n/2-5r/8+400d+o(n)) <= N^(1/2-2 alpha).

The accurate reads have price <=2^(n-r+400d+o(n))
<=N^(1-alpha) including their truth-table terms. Use the
same affine inclusion of the external context in **all**
projected reads. Thus these are exactly Q185 readers,
not stored exponential tables outside the word. Q185
and Q110 now apply without a changed final block exponent.

## 5. Scope and checks

Use the common permutation table for R, each W_i after R,
the projection choices, orientations and all code tables.
Only the short words supplied as queries to the producer
use an actual spelling. Applying (3) after equivalent
spellings gives equivalent endpoints. All public chart
choices may be fixed in the hybrid argument. The number
of queries and the new source bounds are polynomial in N
and polynomial in n respectively, at fixed parameters.
Use Q186 Section 6 and Q185's verified padding and original
fallback, including finite conventions. This proves
exactness on every tape and negligible-in-N comparison
given the two equivalent descriptions including unequal
lengths under nonuniform poly(N) tests and polynomially
many fresh calls. The small probability in (4) is a
utility exception; no need to test (4) explicitly.

Two boundary checks explain the construction. If there
were just one matrix at each group, a projection could
always undo it and repeat the first k forms. If a direction
of V has dimension one, (4) needs a full rank increase
even at dimension one; the bound on a **single** nonzero
combination applies there as well. Constant success
probability for a fixed J,V would not justify conditioning
on later projection choices or the final exponential
exception bound (5).

**Remaining gap.** The construction reduces the demand
to one arbitrarily selected linear output subspace per
short source, even one selected to fit the table. It
does not show that a subspace with an affordable comparable
reader can always be found. In particular no assertion about
the utility of a supplied spelling without comparison, or
about any cryptographic premise, is used.
