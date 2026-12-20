# Q56: signed sine and a binary-matrix implementation target

20 December 2026. **Keep, conditional, internal review.** [December
B](../plan.md), N=2^n, rightmost first. Reviewed [Q56](../counter-bit.md)
(SHA256 e37155e4c7feb2aa41ecabdab60d8b8ecf134fcd0dbfd3c26679ebd89799133a)
with [Q54](../counter-product.md), [Q55](../counter-recursion.md)
and [Q19](../phase.md). No blocking error found. In particular the
sign is correct. Use the shared-public-preprocessing interpretation
below, not an isolated reader restricted to the raw row alone.
Sections 3-5 give a further constructive implication, not a premise.
I do not have the short issuer meeting both rates.

## 1. Sine and utility

**Checked.** Use Q56's parameters, including fixed rational tau,
the same p along each tree, q=2^p. In (56.2) the integer identity
k b'=b-f gives z'=s z+e0+b'h at the shifted address. With angular
arguments in turns, F=(-1)^B, and i the imaginary unit,

    Z / chi(z) = F [sin(2 pi z'/q) + i s cos(2 pi z'/q)] chi(s b'h).

At z'=q/4 the bracket is +1 for both signs; at z'=0 the two
brackets cancel. Dropping the last factor costs <=2 pi H_(i+1)/q
at level i. Since 4td=o(n^2), even p=p0 leaves H_d/q<=2^(-n^2/2).
The fresh V makes u' uniform at fixed public lift and u_cj.
The child uses only its own inputs and descendant randomness,
not the parent's s,V or lift. Thus at a **global uniform child
law**, for fixed P,f the real output and z' have the same joint
law at both signs. The cosine cancels there; it need not cancel
conditionally on a given parent. Averaging P,f gives exactly c
even at fixed parent l,b.

For fixed P,f,s the base [P A | s k 2^j P y+h] is uniform:
2^j divides H_(i+1), and h fills all low residues evenly.
After removing the small rotation, the conditional trial mean
uses only this base in Q54's last lift. The two projections
modulo two leave D_i+1 independent uniform difference columns
on 3D_i rows after pivoting, so the exceptional probability is
<=2^(1-2D_i). Apply the variance bound per coordinate, with
factor four for [-1,1], then Jensen over h and P,f,s about
their respective global means. With coordinate threshold
tau delta_j/128 this gives Q56:109, and sqrt(2)/128 leaves
room for the dropped rotation within 1/32. The exception is
uniform in u_cj. Repetitions are independent given the parent
inputs and private choices through the counter masks, **before**
sampling the independent trial banks. Their joint reuses for
other keys cost marginal union bounds, not a product of success
probabilities. No conditioning on a successful child or a
particular preprocessed bank enters the comparison.

Hoeffding at coordinate threshold tau delta_j/(16 sqrt(2))
gives Q56:123 with exponent magnitude >=2^10 (j+1)^2. Sum
over both counters and all positions, plus the 2t parent
exceptions for a fixed address. The total is <1/128 eventually.
The dyadic reading adds <=(pi+1) tau delta_j^2/2^16 to vector
error, within the slack between 3/32 and 1/8 times tau delta_j.
The normalized direction costs <=delta_j/4 in chord; the
approximate maximum-dot choice adds at most
sqrt((pi/G_j)^2+4 tau delta_j^2/2^16). These imply the stated
turn error; handle zero and ties by fixed rules. The two sums
lose <=2 sum_j delta_j<=1/256 turns. The residual is
A r0 **minus** w M0 y. At honest uniform inputs and fixed l,
the lower bound on correlation is

    (1-2^(-D_i))/2 - 4 pi/256 - 2/128 > 1/4

eventually: use odd u, and p>=2, for the squared sine mean.
The 7/8 example in Section 1 gives every fixed tau<1/4 by
the stated argument; the internal induction includes equality.

## 2. Comparison and price

**Checked.** In Q55's comparison the parent private vector is
u-a theta. Put u_cj=v_cj-b 2^j theta. Then

    r0=u-sum v_cj+w M0 theta,
    theta'=s k 2^j U theta+rho,    e'=s k 2^j P e+h,
    u'=v'-b' theta',              v'=s U v_cj+V-s f 2^j U theta.

Use independent centered child boxes and reconstruct the printed
h=e'-s k 2^j P e (full residue encodings); variation per side
per trial <=L 2^(-3t). Replace w by one in both fields at cost
<=2/M0 per side. In particular the sign s does not reverse the
bit comparison. Its orientation comes from f and the direction
of the flip. The counter identity (55.7) uses
2 Delta_s=Delta_(2s)-Delta_s^2, cyclically. Each selected pair
comes from two different counters. Undo the algebraic conditioning
before applying Q54. Only the two A' matrices are labels. Given
either, draw its P,S freely and set A=P^(-1) A'U, then sample
the opposite lift. For each supplied record use its theta',e',v'
to reconstruct rho,h,V by subtraction. Neither challenge sign
is used. The shared v_cj and remaining public flags are ordinary
context; siblings use their actual hybrid bits, other keys use
the same supplied banks and fresh private tapes. Q54 estimates
use fresh incident edges, not an edge cached by the outer test.
The two labels have the stated rho<=2^(-2D_i) by the two adjoint
projections, also with P. This uses no conditional single-record
gap at fixed parent data.

For r or -r uniform modulo M0 the flip probability at j+k on
adding 2^j is 2^(-k), including the top bit. Minkowski gives
the L2 bound at Q56:186; Cauchy-Schwarz, not independence of
r and -r, pays its square. Using (j+1)^12<=12! binom(j+12,12)
gives the claimed weighted bound. Indeed

    (6! 4^7)^2 12! 2^12 < 2^90 < 2^96.

Thus C1 covers the factor two for a difference product and
2/(Q+1)+2/sqrt(Q)<=3/sqrt(Q) in Q54 (Q here a proof budget).
The linear telescope costs <=16 K(t+1)^7 as stated. Box, wrap
and projection charges fit 2^(-t/2). With C1 substituted into
Q55:339-351, the initial bound 1/(16 C1) is below a_0, the
smallest a_j used is >=2^(-2(c+4)n)/(4 C1), and the sum of
log proof budgets is O_c(n). Hence the enlarged tests remain
poly(N) for each desired decay c; neither c nor those budgets
enter generation. The remaining linear factors total N^o(1).

**Interface.** Use one independent public tree per indexed
Q19 pair/precision/trial, reused on all keys there, including
if two different indices happen to have equal entries (keep
their trees distinct). The root comparison includes this bank.
The Q19 embedding reuses the supplied bank, and (19.8) charges
g T0 (beta_root+2L/J); (19.7) uses marginal correlation 1/4,
not an all-address Q56 success event. These are Q19 and Q18
with augmented public row fields as in Q10 Section 6, also
noted in [the Q55 review](../binary-route/counters.md).
Compose address permutations in the public tables. There are
2^O(log^2 n) nodes, D_d=D poly(n); public storage is at most
2^O(log^2 n) (I/B) L D up to polynomial factors. Each fixed
instruction uses its scheduled control. All residual dots run
in parallel with child programs, not substituted into them;
price per dot <=2^o(n) D^128<=2^o(n) L^(1/4). Count the fixed
whole-product bit test even on invalid readings. Bounded-fan-in
depth O(log n) per layer above these leaves and Q19's outer
arithmetic preserve 2^o(n)(L^(1-gamma)+L^(1/4)). Absorb into
any fixed smaller saving than min(gamma,3/4) for Q18, then
use Q18's reduction of the saving in Q17. The leading slot
term saves the resulting exponent times m/2 in log length.
Q17's outside comparisons, Q9 and the array/outer dependencies,
full verification, same-length fallback, finite prefix and fresh
call hybrids remain separate. This does not certify those inputs.

## 3. One fixed modulus, binary matrix and one public bit

**New conditional reduction.** Here is a different bottom target.
It needs a **single** cosine call per Q56 leaf, for every p, with
independent fair *bits* for the entire query matrix. Its modulus
has O(log L) bits. Unlike [Q20](../binary-phase.md), it needs only
a small constant full comparison bound. Rounding private digits
is permissible: the comparison uses the difference of the two
actual rounded vectors, not the rounding of their difference.
There is no carry assertion.

Write d*=D_d, R=d* p1 (a dimension), and use Q for the **new**
power-of-two modulus, not the proof budget of Section 2. Choose
either version; ceil2 denotes the least power of two at least
its argument. Define a public-bit probability on turns by

    hard:   Q=ceil2(n L (R+2)),       p_b(x)=1_{[1/4,3/4)}(x mod 1);
    soft:   Q=ceil2(n sqrt(L(R+2))),  p_b(x)=1/4+dist(x,Z).

Thus Q|q eventually for all p and R=D poly(n). In the second
version Q<=L^(1/2+1/1024) poly(n). On the Q-grid both rules
are balanced and p_b(x+1/2)=1-p_b(x). The soft rule uses one
uniform integer in [0,Q) per row compared with Q p_b(x).

The remaining task has public X in {0,1}^(L by R), public bit
column b, private V in (Z/Q)^R and bit c. Its sign F_l is
the totalized whole-product test. Use exactly the length,
generation and public schedules in Q56, with X_l,b_l as the
public row. For a known fixed rational 0<lambda<=1/2 request:

1. On independent uniform X,b,V,c,l and fresh coins,

       E F_l (-1)^(c b_l) cos(2 pi X_l V/Q) >= lambda.             (A)

2. On independent uniform X,V0,V1 draw each b_l independently
   given them with probability p_b(X_l(V0-V1)/Q) of one.
   Given X,b,V0,V1 (even the public bit coins if desired)
   compare the complete programs on (V0,0) and (V1,1).
   Require gap <=1/(32 C1(tau)) at all enlarged nonuniform
   poly(N) sizes, where tau=lambda/2 for hard, lambda/3 for
   soft, and C1 is Q56's constant computed with this tau.

Only X,b,V,c and fresh coins go to the issuer. These are two
algorithm requirements, not assumptions. No comparison across
the two input laws is needed.

**Construction from one such call.** Expand each entry A_li
of the Q56 bottom matrix into p bits X_lij of weights 2^j,
and append independent fair columns to reach R. For each
coordinate (i,j) define W(u)_ij modulo Q by rounding

    Q 2^j u_i / q

to an integer; use zero in the padding. Use nearest with fixed
ties for hard. For soft use independent unbiased rounding
(floor plus a bit of probability the fractional part); exact
with p random bits each. Use fresh rounding tapes per key.
Write yhat for entrywise nearest rounding of Q y/q modulo Q,
with ties upward. Thus yhat is uniform for uniform y.

Once per public leaf draw uniform sigma in (Z/Q)^R and form

    Y=yhat+X sigma mod Q,       b_l drawn with probability p_b(Y_l/Q).

Keep X,sigma,Y,b and public tapes in the comparison. Per private
use draw and allow release of independent uniform rho in (Z/Q)^R,
eta in {+1,-1} and f in {0,1}. Call the issuer once on

    V=rho+eta (W(u)-a sigma),           c=a XOR f.

For S(x) equal to +1 on the first half turn and -1 on the
second (left endpoints included), output the sign

    G_l=(-1)^(f b_l) F_l S(-eta X_l rho/Q).                        (B)

In particular there is no y-dependent adjustment involving a
private mode outside the issuer. No private vector of L offsets
is printed.

## 4. Why one square wave suffices

**Proof of utility.** Fix l. For honest data, after changing
variables from rho to V, condition on X,A,y,sigma,Y,b,a,f,eta,V
and the issuer tape. Then F_l is fixed and u remains uniform;
do **not** condition on rho. Set

    x=(Au+a y)_l/q,       k=-a Y_l/Q-eta X_l V/Q.

The argument of S in (B) equals x+k up to circular error
<=epsilon=(R+1)/Q, even for stochastic rounding. Whenever
A_l contains an odd entry, x is uniform on the q-grid. Couple
to a continuous uniform turn by adding an independent [0,1/q)
offset. The sine changes by <=2 pi/q; a square-wave change
requires the continuous turn plus k within epsilon+1/q of
one of two boundaries. Thus the conditional mean of
sin(2 pi x) S(-eta X_l rho/Q) differs from

    integral_0^1 sin(2 pi t) S(t+k) dt = (2/pi) cos(2 pi k)

by <=2 pi/q+8(epsilon+1/q). This argument does not require the
rounding error independent of x. Charge an additional 2*2^(-d*)
after averaging for the other rows in the law of A.

Now eta is fair independently of V,c and the issuer. Its average
turns cos(2 pi k) into cos(2 pi a Y_l/Q) cos(2 pi X_l V/Q).
Use (-1)^(f b_l)=(-1)^(c b_l)(-1)^(a b_l). In this integral
term c is fair independently of a. Y is uniform independently
of X, and b is independent uniform given X. Given the entire
X,b the mean of (-1)^b_l cos(2 pi Y_l/Q) equals the constant

    kappa_Q = E_t [(1-2 p_b(t)) cos(2 pi t)]

for t uniform on the Q-grid, by the half-turn symmetry and
independent row coins. This conditioning does not involve the
issuer or V. Averaging a and then l gives the Q56 correlation

    >= (1+kappa_Q) lambda/pi
         - 2*2^(-d*) - 2 pi/q - 8(epsilon+1/q).

For hard, kappa_Q tends to the integral of |cos|, namely 2/pi.
For soft it tends to twice the integral from 0 to 1/2 of
(1/2-2t) cos(2 pi t), namely 2/pi^2. The two limiting factors
are strictly greater than 1/2 and 1/3 respectively. Since
R/Q=o(1) even for soft, this proves (56.1) with the claimed
fixed tau uniformly in p,h. This is a marginal identity using
uniform *parent u*, not a fixed-key phase estimator.

## 5. Full comparison of the rounded call

**Proof.** Use Q56's supplied A,y,theta,e,u law. Call the two
rounded vectors W0=W(u), W1=W(u-theta), with fresh independent
rounding tapes where applicable. These are proof variables;
the real issuer uses just its own vector. Put Delta=W0-W1 and
h=(-1)^f eta. Index V0,V1 by the child mode c. Then

    V0-V1=h(Delta+sigma),   V_f=rho+eta W0.

They are independent uniform conditional on the original data,
rounding tapes, f,eta and padding columns **before** drawing
sigma,rho. Conversely given X,V0,V1 take A from the unpadded
bits, sample theta,e,u in the parent law, form y, sample f,eta
and the two rounding tapes and set

    sigma=h(V0-V1)-Delta,          rho=V_f-eta W0.

This is the inverse bijection, not a claim about a fixed
preprocessed sigma. Reverse the comparison for f=1. The public
column for the real algorithm uses

    Y-h X(V0-V1)=yhat-X Delta mod Q.

In turns the l-th difference on the right has a lift d_l
equal to e_l/q plus one rounding error for y and the signed
sum of at most 2R rounding errors for W0,W1. This follows by
expanding A in binary at the **two** original residues and
subtracting modulo one, even across a wrap.

* **Hard.** Here |d_l|<=r=H_d/(2q)+(R+1)/Q. For a nonzero X_l,
  X_l(V0-V1) is uniform given X. Reflection preserves the bit
  except at a tie. Counting both boundaries and their endpoints,
  the probability of any mismatch is at most
  L (2^(-R)+4r+4/Q)=o(1). Use a common dummy on mismatch and
  charge each side, without conditioning the challenge on a hit.
* **Soft.** The function p_b is even and 1-Lipschitz. Conditional
  on the neutral data above except for b and its coins, the
  probabilities in each Bernoulli pair differ by <=|d_l| and
  lie in [1/4,3/4]. Each squared distance between square-root
  probability vectors is <=2 d_l^2. For products these squared
  distances are subadditive by multiplying affinities, and TV
  is at most the square-root-vector distance by Cauchy-Schwarz.
  The unbiased rounding errors are independent and centered
  given the parent inputs. Before any b conditioning,

      E d_l^2 <= (H_d/(2q)+1/Q)^2 + 2R/Q^2.

  Thus the mean TV of the two entire b laws is at most
  sqrt(2L ((H_d/(2q)+1/Q)^2+2R/Q^2))=o(1). Include the real
  public generating coins by applying the **same kernel** to
  both bit laws: for each given bit draw a uniform integer in
  its corresponding part of [0,Q) under the real Y threshold.
  This reproduces the real coins exactly on the real bit law.
  On the supplied challenge ignore any extra generating coins
  and apply that kernel to the supplied bits. Both intervals
  have size at least Q/4. Use n^2 independent attempts per row
  and a total default, adding at most L (3/4)^(n^2) per side.
  Simply reusing the reference coin at the shifted threshold
  would not justify the square-root bound.

Use the supplied X,b for **all** other calls at this leaf.
Everything else, including the displayed public data and the
correction in (B), is common postprocessing of the record and
the sampled neutral fields. The comparison gap is at most the
requested one plus twice the corresponding o(1). This fits
1/(16 C1(tau)) eventually. The o(1) charge belongs **inside
the bottom gap before Q56 amplification**; it would not be a
negligible error for a final union over compiler calls.

Place the extra public fields in the same indexed banks as
Section 2. X costs L R bits per bank, b one per row. The
correction is a single parallel dot and sign, priced at
2^o(n) D^128; none of the public preparations is computed
inside every issuer instruction. This implements the augmented
Q56 interface at the same effective price, with bounded poly(N)
generation and all-tape syntax. No test or assumption about a
primitive is used here. **First open step:** a short algorithm
for (A) and the paired program law of Section 3 together, for
either bit rule. The square-wave implementation and the smaller
modulus do not themselves give that algorithm.
