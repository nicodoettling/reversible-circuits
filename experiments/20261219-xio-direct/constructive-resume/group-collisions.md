# Collisions after simultaneous group omissions

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q153](../publication-center.md), [audit](center-audit.md),
[free core and suffix](free-core.md), [one-sided projections](
projected-masks.md). **New partial construction.** I can use
occasional joint acceptances without proving a small ratio of
split trials to nonempty trials. I do not have the needed
frequency of joint acceptances for the unrestricted leaf.

The statistic here is a **collision of two complete publications
on the same bank**, with independent omissions in *many* groups.
The underlying proposition may return a different string on almost
every pattern. Single acceptances or agreement on answer values
alone do not count. The comparison uses a variance bound across
omission coordinates, not independence of different outputs of
a local generator. An implementation needs just two evaluations
per trial, not the distribution over all patterns.

## 1. Scope and multiple omissions

Same [comparison B](../plan.md) and [four-stream leaf](
four-stream.md). Every fixed polynomial source bound s(n);
N=2^n, exact same-n-wire positive NOT/CNOT/Toffoli words (all
gate wires distinct, controls unordered, rightmost acts first),
bounded poly(N,s(n)) time, no setup, length Theta(N^(1-eps)).
Require negligible-in-N gap uniformly over equivalent spellings
including unequal lengths, for nonuniform poly(N) tests given
both inputs, all public data and poly(N) fresh whole words.
At the leaf all input keys and the uniform independent target
t are given in the comparison. The leaf has a constant budget;
no uniformity over words is intended.

Keep [free core Section 1](free-core.md) including the revision
to just one projection, T=2^v shared suffix tables, r=T^2
actual slots, Rcap=M/T, Lcap=M/r, k=2^(8v), p=2^(-4v);
v=floor(b/(1024(D+1))). Take g=T consecutive groups of
size l=r/g=T. Use g independent helper slots, one per group.
Denote by o(a) the helper of group a. Each group has its own
parity table

    U_a = Y_{o(a)} + sum_{j in group a} Y_j.

Use all g tables and every block h_j(f_m) in one feature H(m),
including helpers, with a leading 1. Thus d=1+g+(r+g)K.
Use the protected projections of free core, with the layout
fixed or from independent helpers, and choose one omitted
slot z_a uniformly in each actual group. The pattern z is
private. Require *the same routine* no matter which of its
omissions will later be the target.

In the fully populated law all projections are genuine.
Given a pattern, the proposal has Y, all public fields,
all helper data and private data at the nonomitted slots
only. A concrete proposal is the following modification of
free core:

* The missing row of group a uses the selector of U_a plus
  the P_j rows of the helper and all other slots of that
  group. This realizes its label wherever all unomitted
  tests pass. No missing key is used.
* In (C2) and (C4) replace b_U by the selector of the
  corresponding group table, and use all helpers. The
  consistency proofs work separately in each group.
  For optional private extensions use the omitted rule at
  every omission. Here there is no need to compare cores.
* Retain a training equation exactly when all unomitted
  tests pass, including the g helpers. Use (C6) and
  (C8)-(C10) with the local-price suffix, trying decreasing
  prices and taking the first accepted result. Use a common
  order on every tie. A proposed variant stops at a fixed
  minimum price or uses just one price. Failure abstains.
  Check the full printed object including all r M cells
  and the common layout. Discard all traces and disabled
  data not in the fixed format. No z, score or rank needs
  to be issued.

Success at price zero holds **simultaneously for all patterns**
if at most Rcap addresses have any error in any genuine slot:
all the remaining addresses are retained for every pattern.
The probability this count exceeds Rcap is at most
M(r+g)Dp/Rcap <= 2D 2^(-v) by Markov for every fixed input.
This proves ordinary utility of the proposals. It does not
give even one collision between different patterns.

## 2. Bounded actual laws

One trial draws a fresh bank, draws two independent patterns
with replacement, and makes one proposal at each. Use a
deterministic proposal given the bank and pattern, or put
all shared proposal tapes into the bank. Accept only if both
are valid and the **entire literal strings** agree. Stop at
the first acceptance in h independent trials. Real uses
genuine projections and on exhaustion prints a fixed-layout
clear fallback computed from its actual keys. Sim, given
Y_t and the companions:

1. Generates a fresh bank in each trial with the t response
   independent and fair, forming U with the supplied answer.
2. In each of the two patterns fixes the choice in t's group
   to t. All other choices are independent uniform with
   replacement. Runs the identical proposal and collision rule.
3. Uses a bounded dummy on exhaustion, also on arbitrary input
   strings. It never needs a genuine t test, even to determine
   when a trial fails.

One never prints a pair or the sequence of failed trials.
Use a predetermined polynomial bound h, and view all banks
as predrawn in the proof. All group draws are exact dyadic.
Neither law estimates any probabilities by querying the other.

## 3. Effect of forcing one group

Condition on the r real input keys. First use fully populated
projections for both laws. Fix one bank w and let X(z) be
the unit vector of its successful string, or the zero vector
on abstention. The ambient coordinates range over literal
strings, not addresses; the following expectations are
only for the proof:

    p = E_z X,              p_t = E_z[X | z_{a(t)}=t].

Here p as a vector is unrelated to the noise rate. At fixed
w take the two patterns independently even if their proposal
routines reuse w. The trial's successful subprobabilities are

    P_w(c)=p(c)^2,          Q_{w,t}(c)=p_t(c)^2.                (G1)

For each group a put D_a=E[X|z_a]-p. These are pairwise
orthogonal in mean square by independent group choices and
zero means. Also E <X-p,D_a> = E ||D_a||^2. Expand the
nonnegative squared norm of X-p-sum_a D_a. This gives

    (1/r) sum_t ||p_t-p||_2^2
       = (1/g) sum_a E ||D_a||_2^2
       <= (E ||X||_2^2-||p||_2^2)/g <= 1/g.                  (G2)

There is no dependence on the number of possible publications.
This is the benefit of drawing the two patterns: conditioning
a *single* proposal would not square the coordinates in (G1).

Let alpha=E_w sum_c P_w(c) at the fixed inputs. Combining
|q^2-p^2|<=2p|q-p|+|q-p|^2 for nonnegative reals with
Cauchy-Schwarz over w,t,c gives

    E_{w,t} sum_c |Q_{w,t}(c)-P_w(c)|
        <= 2 sqrt(alpha/g) + 1/g.                              (G3)

This is also an upper bound on the mean conditional total
variation of a trial that includes its abstention symbol:
the extra absolute difference at that symbol is bounded by
the sum over successful strings. It is valid even if w were
retained for a successful trial on this side of the proof.
No hidden bank data need be output.

## 4. Stopping, including rare collisions

For a fixed target t let d_t be the mean conditional trial
variation in Section 3, averaged over w at fixed keys. Couple
one-trial outcomes, including the failure symbol, independently
across trials at these fixed inputs and t. A first disagreement
relevant to the output at trial j requires all earlier Real
trials to have abstained. The latter event has probability
(1-alpha)^(j-1), independent of the j-th coupling because the
banks and patterns, not just their marginal proposals, are
fresh at the fixed inputs. Charge all-Real exhaustion separately.
Thus by (G3), averaging over t, the cost is at most

    L(alpha)=min(1, (1-alpha)^h
                   + [1-(1-alpha)^h]
                     (2/sqrt(alpha g)+1/(alpha g))),           (G4)

taking L(0)=1. This bound does not require independence of the
two proposals *unconditionally on* w. It also does not replace
alpha by its mean over the reused input keys.

The resulting t-restricted algorithm can now change the t
responses to fair in all h banks by the single ordinary change
per bank of free core Section 1. The proof uses the supplied
u-k samples translated on the unprotected inputs by s_t,
independent fair protected responses, and the same Y_t. Both
patterns use the **same** challenge fields at t, never its
projection coins. Evaluate the entire trial procedure including
validation, stopping and exhaustion at each step. For Boolean
tests at the enlarged polynomial sizes this proves

    beta <= E_inputs L(alpha) + h eps_L.                       (G5)

There is no division of the ordinary term by alpha, no
challenge-specific auxiliary input and no conditioning of
an ordinary replacement on a collision. Exact Real utility
holds on all tapes, even at alpha=0.

For example, set h=T and keep g=T. If alpha>=T^(-1/2)
outside input mass <=1/(64 C0), (G4) there is bounded by

    exp(-sqrt(T)) + 2 T^(-1/4) + T^(-1/2).

Thus (G5) would suffice for the constant leaf threshold
eventually. More generally one needs a large enough alpha g
and enough fresh trials, not near-unit acceptance on individual
patterns. This is a sufficient **utility calculation still
to prove**, not an assumption.

## 5. Stronger result: any fixed inverse-polynomial collision rate

Use a more asymmetric layout. Keep v,T, the suffix budgets
Rcap=M/T and Lcap=M/r, but take

    r=T^3,   g=T^2,   l=T,    k=2^(10v),   p_noise=2^(-5v).

The group table count grows but still g/r=1/T. The utility
estimate in Section 1 still holds because (r+g)p_noise T<=2/T.

Here are elementary details of an entropy bound. All logs
in the proof are natural. At fixed w and fixed literal c of
positive probability p_c=p(c), consider the distribution of
the independent uniform omission coordinates conditioned on c.
Its density relative to the product law is 1/p_c on that
event. Call the relative entropies of its g single-coordinate
marginals against uniform D_a(c). Then

    sum_a D_a(c) <= log(1/p_c).                                (G6)

Indeed subtract the sum from the joint relative entropy. The
difference is the relative entropy of the conditional law
against the product of its own marginals, nonnegative by
log x<=x-1. Zero-probability cells contribute zero. This uses
independence **before**, not after, conditioning. For choices
t in group a the marginal density relative to uniform is
x=p_t(c)/p_c, between 0 and l. Write phi(x)=x log x-x+1,
phi(0)=1, so that the mean of phi over that group is D_a(c).
Since phi''(x)=1/x, Taylor's formula and continuity give

    (x-1)^2 <= 2 max(1,x) phi(x) <= 2 l phi(x).

Consequently at fixed w, averaging over t and summing c,

    E_t ||p_t-p||_2^2 <= (2 l/g) sum_c p_c^2 log(1/p_c).

If p_c=0 then all the conditional probabilities also vanish.
With a_w=sum p_c^2 the sum on the right is <=a_w log(1/a_w):
apply concavity of log with weights p_c^2/a_w and use
sum p_c<=1. Average over w using concavity of a log(1/a).
Thus the 1/g in the variance estimate can be replaced by

    alpha b,          b=(2 l/g) log(1/alpha).                  (G7)

This b is local notation for the estimate, not the address
exponent. For positive alpha, (G4)-(G5) now hold with

    L2(alpha)=min(1,(1-alpha)^h+
                     [1-(1-alpha)^h](2 sqrt(b)+b)).             (G8)

For any fixed positive integer A choose h=n^2 N^A. On keys
with alpha>=N^(-A) the bound is at most

    exp(-n^2) + 2 sqrt(2 A n log(2)/T) + 2 A n log(2)/T.

It tends to zero at the same physical saving. This is stronger
than just repeating trials: even almost all pattern pairs can
give two successful but *different* strings, and still (G8)
suffices if the exact match probability has a fixed inverse
power lower bound. If a fraction N^(-a) of populated banks
at fixed keys admits a literal item attained by a fraction
N^(-b0) of patterns, then alpha>=N^(-a-2b0). Neither the item
nor the favorable banks need be recognized by either issuer.

## 6. An alternative with no collision test

There is a different useful regime. Use one proposal per
trial, again forcing the t choice only in Sim, and take the
first **valid** publication. A price floor or a predetermined
single price is allowed. At fixed keys put

    a = E_w sum_c p_c,
    H = (E_w sum_c p_c log(1/p_c))/a              when a>0.

Here H includes the information cost of a rare success at
a fixed bank, not just the entropy among its successful
items. Using (x-1)^2<=2(1+x)phi(x) from above, the group
average of |x-1| is at most 2 sqrt(D_a(c)) by Cauchy-Schwarz.
Use (G6) and average first over the groups and then over c,w:

    E_{w,t} sum_c |p_t(c)-p_c| <= 2 a sqrt(H/g).

The same exhaustion proof therefore gives

    beta <= E_inputs min(1,(1-a)^h+
                        [1-(1-a)^h] 2 sqrt(H/g)) + h eps_L,   (G9)

using one on a=0. This can afford many more than polynomially
many possible strings. In contrast with (G8), it need not filter
diffuse strings, so they contribute to H.

### A compression certificate for the actual price chain

Use the **certain** core (C2)-(C4), not the optional extensions,
so that it is fixed across patterns in a populated bank.
For each address m in the fully populated proof let S_m
consist of the actual slots where the individual reading
is wrong. An address with any wrong helper is always excluded.
Otherwise the private filter retains it iff S_m is contained
in the chosen omissions Z={z_1,...,z_g}. For any subset
B of Z use the same filter with B replacing Z. These problems
are consistent: use direct rows on groups without an omission
and the parity completion on those with one.

At a successful pattern let s_Z be the selected private price,
K_Z its least optimizer there. Define

    B(Z)=union of S_m over retained m with X_m in K_Z.          (G10)

X_m is the equation of free core Section 3 with all g tables.
In particular |B(Z)|<=g. The following is deterministic:
**w and B(Z) alone determine the entire chosen string.**
To prove it, compare the price problem with just B(Z) omitted
to that with Z omitted. At s_Z or any larger price its Z
optimizer is contained in K_Z by monotonicity. Every retained
equation contributing to that optimizer still contributes
after restoring all the other omitted tests, by (G10). The
smaller problem has a pointwise smaller or equal score and
achieves the larger optimum there. Its least optimizer must
also be optimal for Z and conversely leastness gives equality.
This proves equality of all decisions at those prices, not
just solvability. Thus running the same descending selection
with only B(Z) omitted returns precisely that string. This is
a proof of the encoding, **not** an instruction to Sim to
restore any omitted test. In particular no t witness is needed
for production.

Write e for the mean size of B(Z) conditional on success at
fixed input keys, averaging both banks and patterns. Then

    H <= log(1/a) + log(g+1) + e log r.                        (G11)

Indeed at fixed w write a_w for the single-proposal success
mass. There is a contribution a_w log(1/a_w). The remaining
contribution is a_w times the entropy on success. A cardinality
in 0,...,g and a sorted list of actual indices encode B(Z);
conditional on its size j there are at most r^j possibilities.
Use entropy at most log support (nonnegativity relative to
uniform), and the entropy chain rule, equivalently expand
the logarithm of each joint probability as a sum. Finally
average, using concavity on the first contribution. For a
chain always tried down to zero, a>=1-2D/T for every input.
For example e<=g/n^2 outside input mass <=1/(64 C0)
would suffice by (G9) even for h=1. This is a new sufficient
calculation on *how much of a pattern matters*, not the
probability of no active slot.

One can also charge just the size of the **set of groups**
ever used in (G10) in this estimate, since there is exactly
one choice in each group. A geometric bound on the same
size is as follows. On the span of the retained equations
and the core, use the r linear functionals
(x,y) -> P_i x + y_i. They vanish on the core and on all
equations of the unomitted problem. On a retained generator
they give the indicator of S_m. Pick a basis of the image
from retained generators inside K_Z. Every coordinate ever
nonzero on the image occurs on some member of that basis.
Thus |B(Z)| is at most the image rank times the maximum
size of S_m over those generators. That rank is at most

    dim K_Z - dim K_empty(s_Z),

because the smaller optimizer is included and maps to zero.
The maximum number of individually dirty actual slots per
address exceeds j-1 with probability at most

    M binom(r,j) (D p_noise)^j,

by independent slot errors at a fixed address and a union
bound. This bound is unconditional at fixed keys; if working
conditionally on success, divide it by a. For instance fixed
j=1024(D+1) makes it tend to zero exponentially in n in the
larger layout, since r p_noise=2^(-2v) and log2 M=b+o(n)
with the original address exponent b. The deterministic
image-rank calculation does not need this probability bound.
It gives a different location for a possible small suffix,
even if many different low-ranked extensions are used.

## 7. A concrete price-to-collision implication

Here is a way to use rare successes specifically at a high
price. Use the certain core and fix a single rational price
s>0 with polynomial magnitude and denominator. In the proof
compute the optimizer with **no** actual omission, K_empty(s).
Let B0 be the event its full suffix test accepts, and let
d_Z count the additional retained addresses of the pattern
compared with no omissions. The gain from extra
equations is at most d_Z, but one must **not** infer equality
of optimizers from d_Z<s alone. Previously discarded original
equations could enter the larger space. The following
margin formulation accounts for that explicitly.

Define the margin for the no-omission optimizer by

    m0 = minimum over W strictly containing K_empty(s)
         of [ s (dim W - dim K_empty(s))
              - #{original retained X in W outside K_empty(s)} ].

Set it to infinity if there is no such W. This margin is
nonnegative, not necessarily s. It is at least s/2, for example,
if K_empty(s/2)=K_empty(s), by optimality at s/2. If d_Z<=m0
the enlarged problem cannot improve by going to a proper
superspace. Monotonicity and leastness then give equality.
No margin is computed at an omitted slot.

A still more useful sufficient condition uses the *number of
slots whose private tests are needed*, not M: on B0, fix any
banned set J_a of choices per group such that omitting any one
nonbanned choice in each group preserves K_empty(s). Then
the one-bank collision probability is at least

    [product_a (1-|J_a|/l)]^2.                                 (G12)

No independence of bad addresses is invoked. For instance,
choose as banned the slots with more than m0/g individual
wrong addresses. If only unbanned choices are made, d_Z<=m0
by a union bound, including any sites with multiple errors.
This is conservative; simultaneous stability itself is enough.
One may also use (G12) for the actual printed solution, not
just the graph, if preservation is proved by another calculation.
In particular it suffices to have |J_a|<=l/2 in all groups and

    sum_a |J_a|/l <= C n

for a fixed constant C on an inverse-polynomial fraction of
banks at each good input, since log(1-x)>=-2x on [0,1/2].
Then (G12) is inverse polynomial in N=2^n. This need not
make simultaneous agreement of a random pattern likely.
It is an example of a quantitative target for the high-price
algorithm. I have not established those bounds for the actual
private chains. The general upper bound on the expected number
of new equations is only M g D p_noise; it does not by itself
control a margin or the chance of B0.

## 8. Price and first gap

For both layouts T=2^v, K=sum_{i<=D} binom(2k,i),
d=1+g+(r+g)K. Read the one H with the g selectors U_a
outside all feature scans. All ordinary input costs are
charged at the **actual** k with u-k samples; k is a power
of four, p_noise=k^(-1/2), and all enlarged polynomial sizes
including h trials are polynomial in k. The larger variant
has k=2^(10v)<u eventually. Ordinary binary decision LPN
as specified in [omission Section 1](omission.md) is the
only comparison used here. Every other calculation above
is an elementary probability or linear algebra argument.

The encoder uses the [free-core Section 6](free-core.md)
positive five-state printer with the indicated change of
feature count. Interval bases still cost T Lcap global
options up to polynomial factors. Each U_a is accessed for
its coefficient once up to constant copies, outside any
scan. All h trials including both choices in a collision
test occur only at issuance. The complete bounds are

    global  poly_D(n)[d(u+1) + T Lcap + Rcap + M^(7/8)],
    batch   poly_D(n)(g+T+1),
    bits    O((r+g)u(2k+1)+M(T+g)+r d+
               Lcap(rT+n)+Rcap(r+n)+r u+poly(n))

for the options and underlying selected fields. Include live
flags, masks if retained, whole correction lists, clear and
disabled positions and all schedule alternatives. No use is
made of a noncanonical printing of different equal strings.
In both cases d(u+1)<=2^(b/2+(10D+3)v+o(n)), g/r=1/T,
r divides I, T Lcap<=M/T. Consequently

    2^o(n)[(I+J) M/T + (I/r)(r+J)(g+T)] <= 2^(h0-v+o(n)),

where h0=a0+b is the scalar width (I=2^a0,J=2^b), not
the trial budget h. This retains the conditional scalar
slack and the subsequent conditional transfer of free core
Section 6, including the independent local generator, array,
ordinary LWE and analytic shuffle inputs there. If the leaf
threshold were reached, that transfer would give
xi=1/(4096(D+1)), eps=xi/[144(8+xi)], positive same-wire
length 2^floor((1-eps)n) symbols (divide by the full fixed
label width and round down for serialized length), with its
surplus, odd identity, doubled NOT and finite startup rules.
Only a negligible final comparison could be telescoped over
all fresh calls. No extra comparison is presumed.

Boundary checks: if all patterns print one string,
alpha=1 and (G8) charges zero. If every pattern prints a
distinct valid string, alpha=l^(-g) and (G8) gives no useful
inverse-power success guarantee. If one group's choice
alone names the string, alpha=1/l; (G2) attains equality
with right side (1-1/l)/g, and the other groups are
unchanged. If only one pattern succeeds, the all-empty
atom remains even though success always names the same
item. A rare success averaged only over *keys* cannot
replace the fixed-key hypotheses in either proof. All these
are elementary checks of the inequalities, not experiments
on any primitive.

**Verdict:** the preferred new comparison is (G8) with
r=T^3, g=T^2 and the recursive suffix. It needs occasional
joint acceptance on two independent omission patterns with
shared fields, not common answers to independently sampled
banks. (G9)-(G11) give a separate option when literal
collisions may be rare but few omissions matter to a successful
fit. The first gap is to prove inverse-polynomial conditional
collision mass outside small input mass for a specified short
proposal, or the corresponding bound in (G9). No such estimate
is asserted for unrestricted B.
