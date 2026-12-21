# Q151: shared training span and one-sided comparison

Role 2, 21 December 2026, 146675c plus the draft
[Q151](../anchor-issuer.md) through (151.4) and Section 4.
Author review. **No blocking issue found at the stated partial
scope.** There is a sharper utility bound; the unrestricted
comparison is still open. Same [B](../plan.md), inputs, field
schedule and exclusions as [omission](omission.md).

## 1. Checks

The parity equivalence in Section 1 requires *all* companions'
readings to be right. This is exactly the simultaneous test; a
parity test by itself would not suffice. The incumbent extends
every training system on success. A fixed tuple failing on more
than B addresses must violate the teacher readings on those
addresses, so the with-replacement and union estimates (151.2)
are valid even for arbitrary dependence among public features.
At B=0 the deterministic all-address alternative is appropriate.

On G, where each address admits an empty error set, only an
earlier singleton can improve a teacher under one omission.
Two distinct singleton holders that both improve one anchor
select different positions. Thus the joint teacher comparison
really is equivalent to both omissions avoiding J; final fits
need not differ on the complementary event. In (151.3) one
must average *unconditionally* with 1_G, or equivalently
condition on G then multiply by its probability. The individual
readings at the fully populated step are symmetric under
permutations of all r+1 iid input slots: the 1 and U coordinates
are ignored in those individual tests. Teachers may be compared
with the actual keys and index included; there is no conditional
exchangeability claim at fixed keys. An order fixed in advance
as in the main statement is enough; any alternative random
order used for (151.3) must preserve this symmetry.

The cost in (151.4) includes both Real's fallback and G^c in
the middle, and a single training tail for Real. No outside
ordinary change needs the omitted coins: postprocessing uses
only available readings and public challenges at that step.

## 2. One rank for all r answers

Conditional on all teacher data and successful initialization,
give each address m the vector

    x_m = unit_{teacher(m)} tensor H_{teacher(m)}(m)
                                              in F2^(T d).

Let R0 be the rank of the M vectors, at most T d. There is
**one linear map** to F2^r sending x_m to Y(:,m). Every refit
agrees with it simultaneously on the training span. In
particular, the set of addresses not covered after refitting
is contained in the set with x_m outside that span. There is
no sum over output rows, nor any need for refits to agree on
other arguments.

With h anchors and 0<B<=M, theta=B/M, a replacement for
(151.2) is

    delta <= min(1, 2^R0 exp(-h theta/2)).

Indeed, while the mass outside the current span exceeds theta,
the next iid anchor increases its dimension with conditional
probability >=theta. Couple these steps with independent
uniform [0,1] variables in the proof, using the initial segment
of the appropriate length for a rank increase. If the final
outside mass exceeds theta it has done so throughout, so
X~Binomial(h,theta) is then at most R0-1. Bound this probability
by 2^R0 E[2^(-X)] and use (1-theta/2)^h<=exp(-h theta/2).
For R0=0 the excess probability is zero. Thus

    h=ceil(2(T d+2n) M/B)

suffices for delta<=exp(-2n). Also the expected outside mass
is <=R0/(h+1): among h+1 independent anchors at most R0
vectors can be outside the span of all the others, and each
index has the same probability. These proofs use independent
anchor locations only. They strengthen, not invalidate, the
rank refinement in Q151.

## 3. Start with the helper

Use the user's one-sided initialization of
[projected masks Section 3](projected-masks.md). Real uses
all r+1 private slots and requires the first *empty* set at
each anchor. Sim omits t as in Q151. Real's ordinary rows
witness this stricter teacher. Sim uses the parity row. In
the middle, with genuine t projections, the teacher changes
on G iff t is in J. The new unconditional charge is exactly

    rho_1 = E[1_G |J|/(r+1)].

On agreement the same anchor refit, columns, override data
and dummy decisions are issued. Replace the t projections
by fair fields only **after** the change, at cost T eps_L
as in projected masks (8); no pad switch or helper installation.
So including Real's clear fallback the bound is

    T eps_L + 2 M q^T + delta + rho_1.

The sample bound and comparison use the same h. If the anchor
locations themselves are kept, charge h log2 M bits or simply
omit them. Nothing prints the teachers. Here
rho_1<=h D p/(1-q) by the earlier-dirty argument of Q151.
Even with one shared rank this estimate is not small enough
at the general parameters. This is not a claim that the
realized refits must differ.
