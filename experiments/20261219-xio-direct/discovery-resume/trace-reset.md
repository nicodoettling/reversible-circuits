# Identify the letters by resetting on complete address tracks

21 December 2026 on 146675c with direct drafts.
[Checkpoint](trace-reset-checkpoint.md), [contract](../plan.md),
[Q150](../branch-capacity.md), [Q203](../address-fit.md),
[Q206](../corrected-tests.md), [Q207](../batch-lift.md).
**Unconditional synchronization, algorithm and likelihood
identity. No unrestricted success bound.** No premise.

This takes the common **full permutation table** P, not the
unlabeled matching. The aim here is a table-only fresh
spelling, with no bound needed on the prior mass of any one
spelling in a path test space. The move is different from
keeping more and more simultaneous trajectories: fixing
one *whole* trajectory changes only the allowed alphabet
at each position. This lets us call other address procedures
with their full original state budget, irrespective of how
many earlier probes have already been honored.

## 1. Exact reset and a bound for every true word

Take N=2^n, a fixed polynomial h>=1 upper bounding each
source length, positive distinct-wire NOT, CNOT and two-control
Toffoli with the two controls unordered, and one internal
blank. Use execution order for h slots, reverse for
rightmost-first printing. Denote this alphabet by G, size g.
Let A=product_t A_t, with nonempty A_t subsets of G. Start
with all letters. A is the *entire* currently allowed tape
box, not the subset evaluating to P. Write F(A) for the
set of its exact spellings.

For x choose a complete trace

    z_0=x, z_1,...,z_h=P(x).

Replace A_t by exactly the letters a with a(z_(t-1))=z_t,
intersected with the old A_t. Thus all words in the new box
agree on this entire trajectory. No new state variable is
necessary to remember it. Even in the middle of choosing
z, any prefix of this trace just restricts the corresponding
slots. The alternatives at one step are the various
**resulting addresses**, not the individual letters;
no-ops and inactive gates can stay together. The nonempty
children partition the parent at each step.

Write K(A)=sum_t (|A_t|-1). For *every* fixed w in A,
not necessarily computing P, if x is uniform and we
restrict along its actual w-trace,

    E K(A') <= (3/4) K(A).                                    (T1)

Every letter besides w_t in A_t is removed with probability
at least 1/4. Indeed the state before t is uniform by the
permutation prefix. Distinct target wires give disagreement
on the active set of either nonblank letter. For the same
target the firing predicates have symmetric difference
of measure at least 1/4: two distinct quadratic monomials
overlap on at most 1/8; a linear and a quadratic overlap
on at most 1/4; the remaining cases follow from the
constant and linear truth tables. Blanks cause no issue.
Only linearity of expectation over slots and rivals is used.
A pair of quadratic gates sharing one control attains the
1/4 bound.

For K0=h(g-1)>0 take

    r=4 ceil(log2(8 K0)).

For any one fixed exact w, over r independent uniform
addresses the corresponding repeated restrictions leave
just w except with probability <=1/8, since
(3/4)^4<1/2. Even better, the **same random address
list** isolates all but an expected 1/8 fraction of any
fixed distribution of exact words. This is not a union
bound over all possible witnesses. It holds at later
boxes for a fixed compatible w as well. If K0=0 the
initial box is already a singleton.

The addresses used for this argument are the random
starting points, independent of all policies. The traces
themselves are not supplied. In particular (T1) does
not say that a random word reaching P(x) gives the right
trace for any full solution.

## 2. Positive proposal using other addresses

At any box A and set U of <=b+1 addresses for fixed b,
let p_U(A) be the fraction of all words in A which hit
P on U (p_empty=1). Compute it exactly by moving that
tuple in states of size <=N^(b+1), summing integer path
counts. Also try extracting a word directly by ordinary
conditional means for any desired additive score. The
exact search below can omit this extra check.

For a selected address x and a partial trace, let A be
the current restrictions including that prefix. For
each possible next address let C be its child. Discard
C if p_(U union {x})(C)=0 for **any** of the tested
sets U. Use all |U|<=b if desired. This cannot discard
an exact word. If no child remains, abandon this trial.
All the following scores use ordinary nonnegative counts,
not powers of signed endpoint comparisons.

One useful proposal first chooses a fixed number of
policies, each a list of nonnegative rational exponents
lambda_U. For exact arithmetic take integer exponents
of polynomial size, including zero. Define

    M_x(A) = |A| p_{x}(A) product_U
                [p_(U union {x})(A)/p_{x}(A)]^lambda_U.        (T2)

Here p_{x} denotes p on the singleton. On a viable
parent, choose C proportional to M_x(C) on the retained
children. Use the same rule through the h steps, then
reset to the next address. The factors for different
U can use different letters and hidden histories in
their **scoring** passes. They share the actual selected
partial trace. None of the auxiliary paths is ever
concatenated into the returned word.

An interpretation of this calculation: ignoring extra
pruning, p_x(C)|C|/(p_x(A)|A|) is the address-transition
law of the uniform x-bridge. The conditional ratios for U
divide the bridge-transition law for x and U by that
for x alone, up to a parent constant. Thus (T2) uses
all the separate predictions at that step, without
claiming the several endpoint events are independent.
One can try one companion at a time, all singletons,
polynomial lists of grouped companions, or the bare
bridge. Unlike a nonnegative concave count proxy, this
product need not have total child mass below the parent.
Its exact normalization loss must be paid.

For example, even with no U beyond the empty set, choose
h=1, P a NOT and x uniform. The trace fixes the target
wire but does not disambiguate controls that fire there.
Testing all single companions removes each incorrect
single letter at the *word* level, not necessarily
from the shared trace class. Retaining those letters
until another trace distinguishes them is legitimate.
At a singleton always verify the full P. More generally
after r resets or at any earlier step, enumerate and
check the entire box if |A|<=N^c for a fixed c.

### Cost

There are O(h log(hg)) trace decisions. At most g
children are inspected at a decision and N^O(b)
companion tests, each using at most b+1 simultaneously
transported addresses, irrespective of r. |A|<=g^h;
the numerator and denominator lengths in (T2) are
polynomial in N at fixed caps by multiplying the
individual count denominators, including multiplicities.
The decisions need only the current lists of letters,
P and public choices. Use integer-weight sampling by
binary rejection capped at n^2 attempts, charging
negligible exhaustion for the polynomial number of
draws. No membership in F(A) is queried.

## 3. Coverage calculation including normalization

The point of reducing to whole traces is to isolate the
cost of **discovering** the right restrictions. For this
calculation run all r rounds without early stopping,
continuing trivially at a singleton on a genuine branch.
Fix the address list l. On the trace of any hidden
w in F(A_initial) put A_i,A_(i+1) for the boxes before
and after whole trace i and, at a step within it, put

    Z(A,x)=sum_retained C M_x(C) / M_x(A).

All quantities are positive along this branch. Use the
same exponents during each trace; they may be chosen
again at the next trace depending on the public past.
Define the conditional companion function

    E_i(A)=product_U
        [p_(U union {x_i})(A)/p_{x_i}(A)]^lambda_(i,U).

The exact probability of following this track sequence
is

    |A_(r+1)| / |A_1| times
    product_i [ E_i(A_(i+1)) / (p_{x_i}(A_i) E_i(A_i)) ]
                       times product_steps 1/Z(A,x).          (T3)

Indeed telescope M_x(C)/M_x(A) within each trace.
p_{x_i}(A_(i+1))=1. There is *no* product of the
probabilities of independent simultaneous agreement
at all the other addresses. For one auxiliary set
with exponent one the product reduces to a usual
conditioned count and Z<=1. With multiple factors
Z may exceed one, even badly if the recommendations
coincide. A large raw reward in (T2) is not evidence
of coverage without the Z factors.

An equivalent criterion charges a single average log
loss and gives credit automatically for different
spellings. Take any probability pi on genuine words
for the proof, independent of l. Write pi_l for pi
conditioned on isolation by l and a_l for that event's
pi mass. By (T1), Pr_l[a_l>=1/2]>=3/4. For such lists
set

    C_l = E_(w under pi_l) [-log2 (T3)] - H_2(pi_l),            (T4)

where H_2 here is Shannon entropy in bits. For each
isolated w the terminal box in (T3) is a singleton,
and different w give disjoint transcripts. By concavity
of log applied to (T3)/pi_l(w), the total probability
of selecting an isolated exact word is >=2^(-C_l).
Equivalently C_l is the sum of the conditional relative
entropies at the branch decisions between the genuine
transcript law and the computable transition law.
This follows by expanding the two log probabilities.
The calculation also permits other positive trace
policies, using their actual product of transition
probabilities. The empirical cost of one *sampled*
branch must not be substituted for (T4).

For example, for uniform pi the entropy credit is
>=log2 |F(A_1)|-1 on the good lists. With empty
companion lists and no pruning Z=1, so only the p_x
rebates remain in (T3). There are O(log(hg)) such
rebates, not h independent endpoint checks. This is
where an uninformative bare bridge can miss even
when the isolation calculation is very strong.

## 4. What would suffice

It suffices for some fixed policy caps to have a choice
of pi in the proof with C_l=O(n) on an inverse-poly(N)
fraction of the good lists on each promised input.
An O(n/log(hg)) **average excess per complete trace**
would suffice. This asks for substantially more than
expected identification of a constant fraction of
the letters of *some* hit at each step. No policy
sees pi, an old moment residual, or a proposed genuine
trajectory.

Under that condition, amplify by n^2 times a sufficiently
large fixed power of N, verify every returned word
and use common deterministic positive padding under
the finite conventions of Q109. For example take
eventual length 2^floor(3n/4); h is polynomial and
identities of lengths two and five permit the padding
eventually. The earlier finite and one-wire conventions
are separate. Couple all table-driven choices on
equivalent inputs; the verified padded original is
used only on exhaustion. The statistical gap on
entire words is negligible in N even given both
spellings including unequal lengths, and remains so
after polynomially many fresh calls against nonuniform
poly(N) tests. Every tape is exact on the same wires.

**First gap.** Prove the excess-log-loss bound above
for the actual procedure or another efficient trace
policy. I have not proved this, even for b chosen
as an arbitrarily large fixed constant. The new
unconditional point is the logarithmic number of
resets on a genuine branch, with arbitrary later
checks and no multiplicative state-width charge for
the earlier tracks. I have no general estimate that
the learner follows such a branch. This does not
establish unrestricted B.
