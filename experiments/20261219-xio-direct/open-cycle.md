# Q75. Eight differences and a single parity

20 December 2026. **Author proof of a conditional reduction** for
[December B](plan.md), adapting [the selector cycle](review-q9-q11/paired-audit.md).
The latter uses fourteen calls of a masked selector, two per link.
Instead use eight calls, one per link, no slot permutations, and an
arbitrary ordinary Boolean generator without a complement bit.
There is no claim of a stronger result on every cost measure: this
is a different Boolean predicate. There is still no short issuer.

## 1. Task

Use the selector proof's Section 1 exactly except for replacing
its four-stream predicate by the following one. Over F2 take

    H(x,y,r,z) = (R(x) + R(y)) R(r) + R(z).                     (75.1)

Use four independent ordinary keys for one fixed M-bit generator R.
No locality or special seed values. At independent uniform W and
uniform m require E A_m (-1)^H_m >= delta on O(W;x,y,r,z), where
A_m in {-1,1} is the sign of a fixed whole-product test. Compare
the full O output to Mkd(W;u) at W=H+R(u), giving W and **all
five keys** to the test. The gap beta and the ordinary gap eta
should be negligible in N. Use [Q73](paired-probes.md) dimensions
through M, same public bank interface and packed option cap
M^(1-gamma) 2^o(n), any fixed 0<gamma<1.

Use [Q74](triangle-reader.md) Section 1's estimation of D, with
the same proof via the single free additive stream. On a good
D at every m in D the marked expected sign function f_m(y) at
W=y+R(u) has singleton Walsh coefficient >=delta/8. This does
not require the same sign promise at individual keys.

## 2. Every comparison is a break or continuation

Use two public streams a,b and b_digits=log2 J more public streams
u_t, all independent R tables. At positions with a != b use
the public name j_t = u_t + a. That is, for digit t a query of

    u_t + a = 1   tests branch 1,
    u_t + b = 1   tests branch 0.

A separate guard a+b=1 is required on **both** branches. These
are just differences of independent streams, as is the guard.
Pick the first address of each name in D with a passing guard,
using fixed dummies. On good D the miss probability is at most
(b_digits+2)eta + J exp(-16 n^2) by replacement **only** for
the coverage test. Each name has probability 1/(2J) per iid
address. Always issue the full arrays; including at a=b both
branches are handled by the proof.

Use the same T-letter public schedule as [Q73](paired-probes.md),
padding to an **even** T>=2 with identities. Use the independent
five-bit boundary names X_(l,k) of the selector proof, each bit a
fresh R stream, V=ceil(2048 n^2) names per boundary, cyclically.
Test for a **complemented** transition, writing 1 for the all-ones
five-bit vector and P for permutation of bit positions:

    X_(l,k) = 1 + P_l(c) X_(l-1,v).                             (75.2)

Complement commutes with every bit permutation, so the even
whole product still acts faithfully on 32 names. At each l,k,v
and each branch c, take independent trials. Each trial has a
fresh public q, the difference of two independent R streams,
and the following eight differences X_i of individual streams:

* five coordinate differences in (75.2), before adding 1;
* the guard;
* the appropriate branch test;
* q.

Draw eight fresh private R streams Z_i per row, cyclic subscripts.
Use a single ordinary call at each position i of the cycle, with
the respective two operands of X_i and two successive mask keys,
giving the target

    Y_i = X_i Z_(i-1) + Z_i.

Every individual call has exactly the four independent operands
of (75.1), since T>=2. Each has a fresh W and public bank coins
shared across rows only; q is shared across rows of that trial.

## 3. Complete comparison and recovery

Let F=2 T V^2 and K=ceil(10^4 n^2 (8/delta)^16) trials. As in
Q74 program W and switch a single row in all 8 F K calls.
For one call use the supplied operand seeds at both specified
draw positions, including any public guard, digit or q streams
in every reuse. Install its two mask seeds at both incidences.
No seed permutation or conditioning on the resultant digit is
needed. Draw all other seeds independently. Recompute address
choices and all shared banks and publications with the same
columns and bank coins. In the marked row replace each private
boundary and cycle stream once, keeping the complete public law.
One side costs

    a_* = 8 F K (eta+beta) + (5 T V + 8 F K) eta.

Conditional on boundary names and public values, the eight target
bits at a position are uniform even parity when all differences
are 1. Otherwise one zero coefficient fixes Z_i from Y_i, and
following the cycle recovers all other Z's uniquely. Thus the
target vector is uniform unrestricted in that case, regardless
of **which** differences vanish. These conditional laws factor
across trials and addresses. At an unguarded address every cycle
is unrestricted. Else only the chosen branch can constrain the
cycle, and only through q and (75.2). The relabeling Q_l of Q73
permutes the five coordinates of each name, preserving (75.2)
on the active branch and keeping the endpoint consistent. This
couples every target, hence every marked publication and every
other row's context, identically. Reverse for the second
source. The raw comparison loss is <=2 I a_*.

For the event of wrong answers in one row make the same changes,
then replace one public stream of each q by a uniform table,
at cost F K eta: no seed needed. Conditional on the boundary
names, guard, digit streams and retained set, let B denote the
addresses passing the first seven differences of this trial,
a set fixed across repetitions. Use score

    (2 q_m - 1) prod_(i=1..8) A_(i,m).

In the ideal law its expectation is exactly

    sum_(m in S subset of B) 2^(-|S|) fhat_m(S)^8.

Indeed at a fixed q the eight Walsh sets must agree, and be
contained in the passing positions where q=1: at such a position
the only characters trivial on even parity are the empty and
full characters, and elsewhere only the empty one survives.
The eight marked calls have independent coins given their Y's.
Averaging with the displayed weight now deletes every S missing
m. Even powers prevent cancellation. Thus off B the mean is
zero and on B intersect a good D it is >=(delta/8)^8 / 2.
Use threshold (delta/8)^8 / 4 on the average at each branch.
The independent trial error is <=exp(-300 n^2) by Hoeffding.

The 32-class decoder and packed price are as in the selector
proof Sections 4-5. In particular with all names present, rows
of the transition matrix coincide precisely for identical
output names. Order their first representatives, read the
permutation in those local names, multiply cyclically and test
for nonidentity. On any failure use fixed defaults and at
generation verify the final answer on every input and state,
with exact direct fallback. A sufficient honest error bound is

    rho <= 2 M exp(-100 n^2) + (b_digits+2) eta + J exp(-16 n^2)
           + I [ a_* + F K eta + 32 M T (31/32)^V + F M exp(-300 n^2) ].

Only the actual output event is transferred; independent coverage
and score bounds are used in the ideal calculation. This gives
SC with any fixed xi<gamma/2, gap <=2 I a_*+2 rho, since 8 F K
and the decoder overhead are 2^o(n). Use Q73 Section 6's full
remaining handoff and independent terms, without changing its
fixed same-wire output, inputs or observer. This is a sufficient
four-operand program task, **not** a proof of (75.1) issuance.

## 4. Alternative: one key and no prescribed programming

Inspired by [the one-key proof](binary-route/paired-audit.md)
Section 2, the following also suffices directly for (75.1).
There is no second pad generator or prescribed W. Seek a common
public tape sampler Draw, a real issuer Real(tape;s) and a bounded
sampler Sim(Y) of an entire tape and response. Use legal
fixed-format banks generated from the tape, the same M and option
budget, fresh independent randomness for responses given a tape.
The comparison includes all public randomness but no real private
coins. At one independent uniform four-seed key s ask for:

* The same ordinary sign gain delta for H(s), averaging the tape,
  the response and the address.
* Given s, negligible gap beta between (tape,Real(tape;s)) and
  Sim(H(s)). The simulator can choose the tape depending on H(s),
  and it need not output anything other than tape and response.
  It gets **no seed**, and must be defined on every Y.

This is a sufficient construction problem, not an assumption.
In Sections 1-3 simply replace the call change by the simulation
switch. The context samples the designated key as before and
regenerates all other rows from the supplied tape and their
original keys. For a simulated response define f_m(Y) by averaging
the whole simulator, including the tape it chooses. Comparing
the ordinary gain and replacing R(z) by an iid table once now
costs only 2(beta+eta) at each m. Independent samplers at distinct
calls give the same eighth moment. In a_* omit the first 8 F K eta
programming charge. Everything else is unchanged. Conversely the
Section 1 task would implement this one by simulating W=Y+R(u)
and issuing Mkd; the public tape here would include W.

## 5. Alternative: privately generated banks of limited reuse

Another sufficient variant allows **private preprocessing**.
Put 0<=alpha<lambda<=1. Allow D_*=M^alpha 2^o(n) total packed
options per response, and require reuse for batches of
r=min(I,ceil(M^lambda)) rows only. At each position, on the full
vector of batch keys, one bounded algorithm can draw arbitrary
joint coins and return one legal shared bank and all responses.
There is no requirement to reconstruct preprocessing secrets
from public randomness. The comparison includes the entire
published batch. The following precise conditions suffice:

* For each slot, its marginal law of the common bank and that
  response depends only on its key and is the same one-key law
  at every slot and every position. It has the Section 4 average
  gain. For the simulation below the analogous marginal law
  must depend only on Y and be common to all slots and positions.
  Both marginal samplers must have bounded poly(N) implementations.
* Fix one target slot. Draw the four-key tuples independently
  across slots, except that **either** the first two seeds are
  shared by the batch **or** none are shared. Ask for the two
  following comparisons, one for each of these laws. Give the
  observer all original keys and compare the real joint release
  with a simulator given H(s) of the target and the other slots'
  complete keys. The simulator knows the slot and the law, but
  nothing else about the selected key. Require negligible gap
  beta uniformly in the slot; one may run also at batch size one
  or pad a last partial batch by unused independent rows with the
  same sharing convention. Simulators must be defined on all
  tables and all other keys.

To avoid leaking any source choice by the law of the other keys,
implement **both** public branches in the schedule as in Section 2.
At a given link the shared case is exactly a guard, digit or q
link. The independent case is one of the five coordinate links:
key choices there just permute independently generated positions
within each row and are independent of the other rows. Mask keys
are always private to individual rows. Each batch switch can
therefore be embedded by filling the complete supplied seed slots,
then drawing all other variables, including all neighboring
uses. No shared guard is replaced by uniform during the comparison.
The other keys supplied to the simulator never require a private
seed from the changed row. The placement of slots in that row is
not an extra simulator input. After switching every link for
the target row, replacing its private streams changes the inputs
of these simulators only via the Y columns, just as in Section 3.
They can regenerate the other responses in that batch jointly.
Independent randomness across link batches suffices. Reverse the
switches on the second source, with the same other keys.

For accuracy consider only the bank and response at the selected
slot. The honest and simulated marginal promises are important:
after substitution the test at a row has conditional answer
mean f_m(Y) at every link, even when other rows also see the
public q bit. No other responses enter the row reader. In the
single-call utility change use the **independent** key law and
ignore the other slots. Thus the same estimates and proof apply.
No assertion of security under adaptive reuse is needed.

Pack each batch separately and gate its entire result by the
public predicate that the row is in this batch (a prefix interval
comparison of O(log n) depth). Padding a batch costs at most
a factor two in row count. The literal price is bounded by

    2^o(n) ceil(I/r) (r+J) D_* <= 2^(h-(lambda-alpha)b+o(n)).

Indeed J/2<=I<=J and log M=b+o(n); at lambda=1 use r=I.
This allows any fixed xi<(lambda-alpha)/2. Real generation,
exhaustive checking, fallback, finite cases and the outer terms
are as in Section 3. For example, if the number of packed options
is subpower in M, then **any fixed positive reuse exponent**
suffices. A single-use private setup with linear total overhead
per row is not justified by this count. Nothing here assumes
that a one-time simulator automatically survives even a second
use of a secret preprocessing tape.
