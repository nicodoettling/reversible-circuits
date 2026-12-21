# A two-fiber transfer from vanishing unlabeled pair surplus

21 December 2026 on 146675c with direct drafts.
[Checkpoint](two-fiber-checkpoint.md), [Q205](../unlabeled-pairs.md),
[Q185](../sparse-routes.md), [deterministic routes](q185-audit.md),
[Q193](../shared-read.md), [Q134](../component-probes.md),
[clipping](capped-parity.md), [contract](../plan.md).
**Unconditional reduction; search open.** No premise.

Use the exact Q205 Section 1 input, an unordered matching
of J disjoint pairs, with the same balanced short literal
sign promise. Instead of one pair per output bucket,
generate **J/2 pairs from each side of one bit**. The
learner sees neither side. It is not being asked to return
that bit. The proof uses agreement only through (205.1).

## 1. Parameters and consequences

Take n wires, N=2^n, any fixed polynomial length bound s(n)
for positive distinct-wire NOT/CNOT/Toffoli words (rightmost
gate first). For fixed rational 0<alpha<=1/64 choose a
fixed rational nu>alpha/50. Use even J, sign length cap L>=1
and dyadic 0<tau<=1/8 satisfying eventually

    omega=2^(-ceil(nu n)),       4 J <= N omega,
    J tau^2 / (n + (L+1) log(n+2)) --> infinity,
    (L+1)/tau <= N^(1/2-2 alpha-c)                               (F1)

for some fixed c>0. All parameters must be computable in
bounded poly(N) with O(n)-bit dyadic precision for tau.

Ask for a bounded poly(N) procedure with success >=N^(-C)
for some fixed C on promised panels, returning any literal
sign H with length <=L and **D(H)>=tau**. Allow blank.
As in Q205 the calls can be restricted to the panel
distributions actually needed (with the stated probability
conditional on disjoint promised panels, or on average over
these draws). Then comparison B follows at eventual length

    2^floor((1-alpha/20000)n).

It uses the original s for the promise, without a chart,
recursive enlargements, or a call on an assembled word.
The output is exact on every input and tape, same n wires,
with negligible-in-N statistical distance of complete words
for equivalent spellings including unequal lengths, hence
also with both descriptions given at nonuniform poly(N)
test sizes and polynomially many fresh calls.

Examples (powers rounded down for lengths; round tau down
to a power of two):

* With Q205's J, L and 1/8, take alpha=1/64, nu=1/128.
  One can even take tau=1/sqrt(n) eventually at these same
  sizes, since J/n dominates J log(n)/n^2.
* Still with Q205's J one may take tau=J^(-1/4) and
  L=floor(J^(1/2)/(n+1)^2) for the same alpha and nu.
* At alpha=1/256 and nu=1/128 take
  J=2^floor(63n/64), L=2^floor(n/64),
  tau=2^(-ceil(15n/32)). Then J tau^2 has exponent 3/64,
  and (L+1)/tau has exponent 31/64 < 1/2-2 alpha.
  This is a **different panel size**, still with 2J<=N.
  In general with J,L,tau of exponents j,l,-a it suffices
  that j<1-nu, l+2a<j, l+a<1/2-2 alpha. In particular
  exponents a strictly below 1/2 can be approached by
  adjusting the other fixed parameters.

Only the first case imports the stated worst-case Q205
task unchanged. The new distribution does not follow
from success **only** on Q205's original bucket draws.

## 2. One weighted comparison

Take one designated output bit of P or P^(-1), and write
f(x) for its sign. It is balanced and has the original
length promise since the gates are self-inverse. Use an
arbitrary positive rational law w with

    max_x w(x) <= 1/(N omega).

Take a power of two rho with sqrt(tau)/16 < rho <=
sqrt(tau)/8 (use the largest one below or equal to the
upper limit). Seek a vote of weighted signed correlation
>=rho. If |E_w f|>=rho use an oriented constant; this
is only an internal threshold leaf and need not be a
designated bit of a permutation. Otherwise the two masses
p_+,p_- of f are >=1/4. Put mu_+,mu_- equal to the two
conditional distributions. Each has point mass <=4/(N omega)
<=1/J.

Draw **J different points** from each class as described
below; use an independent uniform pairing within each
class. Erase class names and order by canonical sorting.
The resulting matching always has the promised balanced
witness f in the ideal sampling calculation. For fixed H
put a_+=E_(mu_+) H and a_-=E_(mu_-) H. The reference score is

    V = (a_+^2+a_-^2)/2 - ((a_++a_-)/2)^2
      = ((a_+-a_-)/2)^2.                                       (F2)

On the simultaneous event |D(H)-V|<=tau/2, a successful
answer yields

    |E_w f H| = |(a_+-a_-)/2 + (p_+-p_-)(a_++a_-)/2|
                >= sqrt(tau/2) - rho >= rho.                    (F3)

Orient and verify the actual correlation on the table.
Thus neither a favored parity nor a split learned from a
large exposed alphabet is necessary. A constant matching
score would give a constant vote, but even a power-law
small score is useful here.

### Sampling and concentration without replacement

Within one class start with inclusion values p_x=J mu(x).
While fractional entries remain, pick the first two and
move in direction (+1,-1) to one or the other endpoint
of their feasible segment in [0,1]^2, with probabilities
preserving their individual means. Their sum is constant
and one more entry becomes integral. A last lone fractional
entry is impossible. The final set has exactly J elements.

For any fixed subset A of the class and real t, the product

    product_(x in A) (1+p_x (exp(t)-1))

does not increase in conditional expectation: along the
segment it is constant, affine or concave quadratic. At
the end it is exp(t times the count from A), so the count
has exponential moments at most those of the independent
Bernoulli sum with the initial p_x. For A the plus set
of H the mean is lambda=J(1+a)/2, with a the appropriate
class mean. Using 1+v<=exp(v), the centered log moment
is <=lambda (exp(t)-1-t)<=J t^2 for |t|<=1, the last
inequality by the exponential series. Taking t=+/-s0/4
shows the empirical class mean differs from a by >s0
with probability <=2 exp(-J s0^2/16), for 0<s0<=1.

Conditional on the chosen set of mean A0, the class
pair-product average over J/2 pairs has mean

    (J A0^2 - 1)/(J-1).

Use a uniform permutation followed by pairing successive
points. A transposition changes the average by at most
8/J. Revealing the permutation in order, two possible
next values couple by that transposition, so the next
conditional means lie in an interval of length <=8/J.
The conditional centered log moment per step is <=
t^2 (8/J)^2/8, since its second derivative is a tilted
variance bounded by the squared interval length over
four. Summing and optimizing gives deviation >s0 with
probability <=2 exp(-J s0^2/32).

Take s0=tau/16. On both class bounds the first term
of D is within 3 s0+1/(J-1) of its reference, and
the squared empirical mean within 2 s0. This gives
|D-V|<=tau/2 eventually. There are at most
2n(1+n+n^2+n^3)^L possible signs including polarity
and padding positions, so by (F1) the probability of
any failure is exp(-Omega(J tau^2)), negligible in N.
This proof does not treat the pairs as independent
after rounding. Nor does it disregard the small negative
finite-population correction in the formula above.

All sampling can use common integer denominators. A
two-coordinate step changes the numerators by an integer
amount, without increasing the denominator. Draw the
endpoint coin and permutation indices by rejection from
the next power of two, n^2 attempts per draw then give
blank. There are O(N) draws, hence negligible exhaustion.
For the actual w below the bit bound is polynomial in N.
All genuine panels are disjoint; no repetition penalty
of order J^2 max mu is needed.

## 3. From votes to literal words

On each call validate (205.1), length, syntax and (F3)
directly. The success probability of one fresh attempt
is >=N^(-C)/2 eventually, increasing C to a nonnegative
integer if needed. This also follows for success averaged
over the ideal panel law by subtracting the atypical and
exhaustion probabilities. Use ceil(4 n^2 N^C) attempts
per call with fresh randomness. For the averaged version
the lower bound is required for every reached w, not just
at the first uniform call.

Independently for each of the 2n designated bits, run
the capped update of [capped-parity](capped-parity.md)
Section 2 with cap 1/(N omega), rate eta=rho/4 and

    q=ceil(64(n+1)/rho^2)

votes. Namely multiply by 1-eta f H, renormalize, then
rescale with clipping at the cap to sum to one. For
clarity, for any comparator distribution a below the
same cap, the divergence from a drops at least
eta rho - eta E_a f H - eta^2. Before clipping this
uses ln(1-z)>=-z-z^2 for |z|<=1/2. For the intermediate
law v and clipped law w' the function log(w'/v) is
constant off the saturated entries and smaller on them.
There a<=w', so its a-mean is at least its w'-mean,
which is nonnegative. On N omega or more tied or losing
points for the final majority a uniform comparator there
would lose more than its initial divergence <=ln N,
impossible. Common integer denominators gain O(n) bits
per update by the sorted saturation calculation there;
N omega is integral eventually. Thus each bit has
<N omega errors. No classifier needs a weight input in
the printed circuit.

Combine the bits into one forward and one backward map.
The simultaneous loss after pulling back by P is at
most 2n N omega <= N^(1-alpha/50) eventually. Each bit
at a requested injective affine address uses the Q193
Section 3 counter argument for q signs, with Q134 word
probes and constant leaves. The total integer threshold
weight has O(n) bits. The prime-power counters, residue
tests and final depth-O(log n) comparison pay poly(n)
copies per vote, specializing O(log n) more context bits
if needed for space and restoring them on every pattern.
Thus even counting every copy, each bit costs

    2^o(n) q (L+1) <= N^(1/2-2 alpha).

Use Q185 singleton maps and the forward map as V. The
deterministic choices in q185-audit Section 5 suffice.
Use the same Q110/Q24 assembly, verification, positive
padding and finite conventions, including the one-wire
exception to a common length. Every large-size choice up
to a failure symbol depends only on the table, fixed
parameters and public coins. A union bound over 2n q
calls costs only poly(N) times exp(-2 n^2) at exhaustion.
Couple equivalent inputs by the same coins, charging
only actual failure for the verified padded source
fallback, then union bound over fresh calls. This proves
Section 1 without a comparison requirement on any solver
that receives **only** the matching.

## 4. Limits and a second task

An alternative, also without labels, is J disjoint pairs
with a promised short sign **opposite** on every pair.
Ask for a sign with pair-product mean <=-tau. Pair a
uniform permutation of the selected plus set with the
selected minus set instead. The expected empirical
product conditional on the sets is the product of their
means and the same transposition bound suffices. Thus
a_+ a_- <= -tau/2 on the simultaneous event. This implies
((a_+-a_-)/2)^2 >= tau/2 by the arithmetic-geometric
mean inequality. Use (F3) unchanged. There is no mean
subtraction in this second task; it is not an inference
from a negative score in the first one.

The near-full-panel choice does not make arbitrary
memorization affordable. In particular (F1) pays for
the logarithm of the number of possible outputs **before**
seeing any samples. No table-only construction of an
eligible sign on every such matching or on the required
panel laws is proved here. This is the first open step.
