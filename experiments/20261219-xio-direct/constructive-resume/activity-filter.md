# Activity by a single hyperplane, and simultaneous column trimming

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q155](../inactive-groups.md), [G10](group-collisions.md),
[Q154](../sparse-columns.md), [reader and ordinary inputs](
slope-mask.md). **New partial proof.** This forces small activity
at an explicit price, uniformly even for rare joint choices.
It gives a different column algorithm for Q154 as well.
The price with an unrestricted utility proof is still open.

## 1. Activity pays the full price at an individual slot

Use the G10 binary layout with one omission per group and
the certain core C. Fix all genuine data and a pattern Z.
At any price s>=0 let K_Z(s) be the least maximizing space
containing C for the score

    number of retained equation vectors in K - s dim(K/C).

On a candidate vector (x,y) let h_i(x,y)=P_i x+y_i for
any actual slot i. At each genuine slot this functional
vanishes on C. Define b_i(K) to be the number of retained
equations in K on which h_i is nonzero. An active omission
at the price s has b_i(K_Z(s))>0 by (G10). In fact

    b_i(K_Z(s))>0   implies   b_i(K_Z(s)) > s.                  (H1)

Intersect K_Z(s) with ker h_i. If active, this is a proper
competitor of dimension exactly one less, still containing C.
The score loses b_i and gains s. It must decrease *strictly*:
otherwise the former optimum was not optimal or not least.
This proves (H1), including ties and multiplicities. It
does not divide by the dimension of a system or the number
of other simultaneous errors.

More generally if selected h_i restrict to rank j on the
chosen space, the number of retained equations inside it
failing **at least one** selected test exceeds j s when j>0.
Intersect their kernels simultaneously. In particular at
singleton-only sites the active indicators have disjoint
supports on the witnessing generators, so there is no
sharing a single rank charge among many such slots. The
individual version (H1) needs no singleton property.

Let w_i be the number of errors of slot i among **all**
addresses of the populated bank. For a price floor s0,
set H={i:w_i>s0}. Every active symbol of every successful
pattern at every allowed price lies in H. This is a
proof calculation even if the price and the pattern were
chosen adaptively. It costs no ordinary term to apply it.
No w_i at a missing slot is a simulator input.

## 2. Rare success does not need a union bound over patterns

Take g=T^2, l=T, r=T^3, k=T^10, delta=T^(-5), T=2^v
as in G10 Section 5. At any fixed keys the w_i are
independent across actual slots under the independent
projection sampling (condition also on prechosen layouts).
For arbitrary fanout,

    Pr[w_i>s0] <= min(1,M D delta/s0) =: q0       (s0>0).

More directly, given the omission choices, the g indicated
w_i use disjoint coins. Thus the probability that **at
least j** omitted symbols are in H is at most

    binom(g,j) q0^j <= (3 g q0/j)^j.                            (H2)

Here 3 bounds the base of natural logs. This is before
conditioning on success. At fixed keys with success
probability a, the conditional mean active fraction theta
of Q155 therefore satisfies

    theta <= j/g + (3 g q0/j)^j / a,                            (H3)

for 1<=j<=g. One may use the actual uniform upper tail q0
of each slot count in place of Markov. For instance take
a>=N^(-A) with fixed A, s0=M D delta n, and
j=ceil(g/sqrt(n)). Then (H3) is o(1) even after the
division by a. In particular the active/inactive estimate
(155.3) applies; there is no log l factor and no obligation
to guess a favorable price ahead of the chain. For fixed
constant goals one can instead take s0 a sufficiently
large constant multiple of M D delta. Smallness of the
**unconditional** mean alone would not have justified the
rare-success use.

The same counting applies with deterministic nonnegative
rational weights of polynomial integer size after clearing
denominators: replace all counts by weights and M by the
total weight. At each slot charge only occurrences actually
used in the candidate. A bound on the weighted error tail
instead of total hits may thus be useful.

## 3. Uniform control closer to the mean, even at high fanout

Here is a version that forces *zero* activity at a constant
multiple of the mean bound. In either the binary or prime
field construction protect k input positions of greatest
fanout as in [free core Section 1](free-core.md). Ties are
fixed. Pay for 2k variables, with a k by k identity block
on the protected positions and the ordinary matrix on
the complement. Use independent uniform additional secret
coordinates there and no noise. This costs just the ordinary
u-k sample comparison on the remaining positions, including
with the same layout at each slot. In the prime version the
extra coordinates are uniform in F_p, the known B entries are
translated uniforms there, and K=binom(2k+D,D). No auxiliary
support is supplied at the selected slot.

Write f_q for the fanout of input q. The sum is <=D M,
so every unprotected position has f_q<=L=D M/k.
For fixed i, dominate w_i by Z_i=sum f_q I_q over unprotected
q with independent Bernoulli(delta) triggers. Then

    E exp(Z_i/L) <= exp((exp(1)-1) k delta)
    Pr[w_i >= 3 D M delta] <= exp(-(4-exp(1)) k delta).         (H4)

Indeed exp(x)-1<=(exp(1)-1)x on [0,1] and the factors in
the moment generating function are 1+delta(exp(f_q/L)-1).
This covers zero fanout and repeated incidence. All k and
delta here have k delta=sqrt(k)=N^Omega(1). A union over
polynomially many slots, projections and trials remains
negligible, uniformly at fixed keys. No concentration of
output addresses is assumed.

Consequently at floor s0=ceil(3 D M delta), **any** chosen
optimizer at or above the floor under the least convention
has empty G10 active set, on the same event for all patterns.
Restore all actual tests to get exactly the same chosen
space if the solver succeeds. Even the success bit is common:
at each such price all the optimizers coincide by (H1)
and the restoration proof of Q155.

There is an important design constraint. For this certain core,
on the very same event (H1) also works if all **actual**
tests are omitted at once. The score optimization exists
without assuming consistency of the resulting full list.
No actual bad vector can earn reward in the optimum, so
the least optimum equals the all-tested one by restoration.
A high-price algorithm using just this common core and a
suffix determined by the common optimizer and answers is
therefore not exploiting any additional actual key at this
point. I do **not** infer unrestricted utility for that
algorithm. For an asymmetric construction the more useful
regime may be (H3) with a small but nonempty activity set
or the different criterion below.

## 4. A lower price rule using only repeated occurrences

At each actual slot define a smaller count w_i^solo by
restricting its errors to addresses where every **other**
individual reading, helpers included, is correct. If no
retained equation has two simultaneous errors, w_i^solo
replaces w_i in (H1). More generally use

    w_i^avail = #{m: h_i(X_m)!=0, all unomitted tests pass}.

The identity b_i(K)<=w_i^avail is deterministic. For a
fixed populated bank, if i is the choice in its group, the
other g-1 choices are independent uniform. Each site with
another wrong actual in that same group, any wrong helper,
or two wrong actuals in any other group contributes zero.
Every other site involving i and j *additional* erroneous
groups contributes l^(-j) to the conditional expectation.
This is a proof over all omissions, not independence of
addresses. While exact, this refinement alone does not
improve the case dominated by isolated errors.

A more useful low-price criterion can avoid even counting
many singletons. Take K0=K_empty(s) with every test present.
For each i, and for **each** address where the only actual
error is i and helpers pass, consider the class X_m+K0 in
the quotient of the equation space. These classes are
nonzero because h_i vanishes on K0. For the estimate use the larger
reference J=K_empty(s/2), not K0: the original reward may
itself pay part of the expansion from K0. The classes are
still nonzero modulo J. Include **all** additional retained
vectors, not just singletons, in the following count.

Write K=K_Z(s), j=dim K-dim(K intersect J). If j>0,
more than j s/2 of the additional retained vectors have
their class inside (K+J)/J. Indeed the original reward
increment from K intersect J to K is at most that from
J to J+K by supermodularity. The latter is <=j s/2
by optimality of J. The total increment was strictly
greater than j s by leastness of K. Consequently if every
j-dimensional quotient subspace has at most j s/2 such
additional classes, for all positive j, then j=0 and there
is no activity. This is a sufficient dispersion calculation,
not an assertion that errors have independent directions.

## 5. A different issuer: validate activity before accepting

This is the most useful variant. It **enforces** small
activity even if the successful price is low, without
computing a single omitted-slot test. It replaces the
general activity-estimation problem by success of an
explicitly validated proposal. Neither a per-address
independence claim nor a hypothesis about hidden slots is
needed for the comparison.

At each candidate price s in the finite G10 chain also
compute U_s, the least optimizer with **all actual tests
omitted**, still applying the helper tests and installing
the certain core. U_s need not be a graph! Only compute
its subspace, never fit it as a graph unless consistent.
The field data, answers and helper suffice on arbitrary
supplied strings. For the proof set

    D_s = { i actual : h_i is nonzero somewhere on U_s }.

Equivalently test a basis. For every pattern Z the optimizer
K_Z(s) is contained in U_s, since adding the remaining
eligible equations adds a monotone reward. If an omitted
symbol is active at this price it belongs to D_s. The sets
D_s are fixed at a populated bank independently of Z.
Crucially we only ever test membership for sampled *known*
slots. (H1) also bounds D_s by {i:w_i>s}.

**Procedure.** Let tau=1/n, m=n^5. Independently sample
m actual slot indices uniformly with replacement, once
for the whole price search. Include the indices, not their
unavailable tests, in the private common tape of the bank.
If any is in Z, abstain for the trial. Otherwise allow a
price only if at most m tau sampled positions belong to
D_s (count repetitions). Use the largest allowed price
passing the actual G10 recursive suffix test for K_Z(s),
or abstain if none. Validate the literal result as before.
In Sim the designated slot belongs to Z. U_s uses no
selected-slot witness, and neither does the sampling
decision or any executed validation. Off the analytic
coupling even an inconsistent input is handled by the
same bounded rules. There is no need to evaluate D_s
at every slot.

**Activity proof.** Write P0 for the number of prices,
bounded by (M+1)(d+r)+2; this P0 is not the amplification
constant. Conditional on the original populated bank
before the extra sample, consider the proof-only sample
with all tests readable. At a price with |D_s|/r>2 tau
the chance its observed fraction is <=tau is at most
exp(-m tau/4) by the lower binomial tail. Passing in the
algorithm implies that proof-only event. At a price with
|D_s|/r<=2 tau, the pattern hits D_s in a sum of independent
group indicators of mean <=2 g tau. The probability of
more than 4 g tau hits is <=exp(-2 g tau/3). Both estimates
follow by multiplying the moment factors bounded by
exp(mu(exp(t)-1)) at total mean mu, using t=-log 2 and
t=log 2 respectively. Thus except with probability

    eta <= P0 [ exp(-m tau/4) + exp(-2 g tau/3) ],               (H5)

every accepted price has at most 4 g tau active groups.
This is before conditioning on success and uniform at
fixed original keys. Corrections, eligibility at other
prices, or arbitrary dependence of the suffix fit on Z
do not spoil the union bound.

For the Q155 certificate add to the actual active groups
all groups containing a validation index. There are at most
m more. Indeed knowing the symbols on those groups fixes
whether any validation index was omitted. The validation
gates themselves at all prices are then functions of the
fixed bank and that information. Restore all other inactive
tests using the G10 argument at the selected and higher
prices. It gives the same optimizers and decisions, and
so determines the same literal string. Restoring a group
outside this enlarged certificate also gives the neighbor
property of Q155. If a is the one-trial success probability
at the fixed keys, then

    theta <= 4 tau + m/g + eta/a                               (H6)

for a>0. In particular for **any fixed inverse-polynomial
success probability** the right side is o(1). The extra
m/g is negligible at the constant leaf scale. The full
proposal is asymmetric: it uses the private unomitted
tests on K_Z, even though its upper bound U_s uses none
of them.

**One sufficient success calculation.** At fixed keys,
let b be the probability over the populated bank and Z
that some price s both passes the original suffix test
and satisfies |D_s|/r<=tau/2. Such a price can be selected
in the proof before drawing the validation indices. For
that fixed bank and pattern the chance to hit no omission
is (1-1/l)^m. Conditional on that, the sampled indices
are independent uniform nonomitted indices and their mean
bad fraction is <=tau/(2(1-1/l))<=2 tau/3 eventually.
The chance of exceeding tau is <=exp(-m tau/20) by the
same moment bound at t=log(3/2). Hence

    a >= b (1-1/l)^m (1-exp(-m tau/20)).                        (H7)

This is **multiplicative** even for rare joint openings.
No factor P0 is required for this direction. The two
parenthetical factors tend to one. The analyst may use
an existential successful price that changes with both
the bank and the pattern.

**What this buys.** The new problem is now only a utility
bound for a specific issuer. If b>=N^(-A) for a fixed A
outside input mass <=1/(64 C0), take 2 n^2 N^A trials.
By (H6), (H7), [Q155 (155.3)-(155.4)](
../inactive-groups.md), the exhaustion and conditional
one-trial comparison charges there tend to zero. This uses
the active/inactive entropy calculation at the successful
conditional law and iid trials given all keys, not averaged
iid inputs across trials. Pay for the exceptional keys and
one ordinary binary switch per trial. This suffices at the
four-stream constant threshold eventually. Real uses the
bounded clear fallback on exhaustion; Sim the fixed dummy.
No claim of such b is made.

All extra work is offline, polynomial in N, with m uniform
indices at power-of-two r. The public format, label count,
T shared suffix tables, g group parity tables, same-wire
schedule and exact Real verification are unchanged from G10.
There is no validation transcript or trial list in the
output. In (H5) one can use any computable polynomial list
of such upper systems fixed before Z and the validation
sample, by charging its total size in place of P0, as long
as each includes the actual candidate and selection still
has the restoration property.

## 6. Q154: two plaintext columns, one price

This section is separate from the binary validation argument.
Use (154.1)-(154.4) directly over the prime field and the
physical schedule of [slope mask Section 5](slope-mask.md).
After DDH the two input systems of equation vectors are

    (H(m), C0(m), C1(m))   and
    (H(m), C0(m)-a E_t(m), C1(m)+E_t(m)).

For **each** system use least rank-price optimization on
all M equation vectors at price s. This is the same bounded
dimension subroutine over F_p, without a core. If its result
is the graph of a partial linear function of H(m), extend to
two rows by fixed common elimination and return their entire
evaluations on H. Otherwise return fixed zeros. Neither the
subspaces nor the original columns are also issued. The
column routine needs none of a,P,Q,L_t,E_t. It can try all
breakpoints in decreasing order, choosing the highest price
at which the final majority bank actually passes validation,
including checks on Y. A single common price is used across
the projections; choose the union of possible breakpoint
lists. Failure gives the bounded branches as usual.

In the proof the first system lies in the true graph of
P,Q. A changed vector with E_t(m)!=0 fails the **second**
row equation, by exactly E_t(m). Therefore at any price
s>=w_t the optimizer of the changed system lies inside the
true graph, by (H1) applied to that row equation and the
fact that the least optimizer is spanned by its contained
vectors. This argument needs no knowledge of the slope.
It equals the optimizer with the changed indices *deleted*:
on the graph the two rewards coincide, and deletion cannot
raise any score. For the original system, if b addresses
were changed, the resulting three spaces satisfy

    K_original(s+b) subset K_deleted(s) subset K_original(s).   (H8)

For the left inclusion compare the score of the deleted
system at s with the original at s+b. The increment is
b dim K minus the number of changed indices included by K.
This is monotone: along a strict inclusion dimension increases
by at least one, while the count can increase by at most b.
For the right inclusion the increment is an ordinary added
reward. Apply the least-optimizer monotonicity of Q152.

In particular it suffices to find a price s>=w_t at which
the original chain is constant up to s+w_t. For a common
price floor s0, joint sufficiency for **every** higher price
requires more than just one such interval. A practical way
to use a *single* interval is to choose a price by H alone:
on the original graph the optimizer projects bijectively
to the price optimizer on the feature multiset H. Hence
search for a plateau of width s0 at a price >=s0 using H
alone, with deterministic ties on all projections. If
w_t<=s0 throughout, the two fits then coincide at that
price. Use the same rule on arbitrary fields, with a fixed
default if no such price is present. The trivial plateau
above M may have no utility. All operations are polynomial;
the price changes only the chosen plaintext columns, not
the reader's physical size. This gives another sufficient
column comparison with an **open** majority utility bound.
A low-price hit count by itself does not prove (H8) yields
a useful common fit.

## 7. Verdict and scope

Prefer the validation filter of Section 5 to requiring a
large fixed price or a bound on the number of possibly
different literal answers. It enforces small conditional
group dependence at any fixed inverse-polynomial success
scale. The first open step is proving that the validated
search actually succeeds that often, for instance via (H7),
for almost all iid inputs at the stated price. The prime
column trimming calculation instead needs an accurate
common refit. Neither is assumed. The neighbor and entropy
arguments of Q155 apply at their stated scopes; in particular
(155.1) alone is not used to deduce the neighbor property.

Retain [comparison B](../plan.md): every fixed polynomial
source bound s(n), N=2^n, exact on every bounded fair tape,
same n wires, positive distinct-wire NOT/CNOT/Toffoli,
unordered controls, rightmost acts first, no external setup.
Bounded poly(N,s(n)) work, length Theta(N^(1-eps)), including
full labels and padding. Give the complete words and public
data, both equivalent spellings including unequal lengths,
and poly(N) fresh calls to nonuniform poly(N) tests; require
uniform negligible gap in N. The binary and prime routes
retain respectively the conditional length, finite cases,
independent inputs and subsequent transfer requirements in
G10 Section 8 and slope mask Section 5. No uniformity in a
fiber and no unrestricted solution are claimed.

Boundary checks: at equality in (H1) the smaller competitor
wins the least convention. A zero-error slot never qualifies.
If all validation indices miss the omissions but several
repeat one slot, count repeats in the empirical threshold;
independent draws, not distinct draws, give (H5). If a=0
no conditioning is used. At zero chosen price U_s can be
inconsistent, and this is why only basis checks, not a row
fit on U_s, enter the validation. At s0>M the plateau in
(H8) is vacuous for utility.
