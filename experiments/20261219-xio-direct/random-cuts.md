# Q149. Randomizing a cut while protecting just one correct path

21 December 2026, 146675c with the experiment delta.
[Contract](plan.md), [Q142](frequency-transport.md),
[Q148](witness-envelope.md). **Author result. Conditional compiler,
unconditional stopping alternative. No general budget guarantee.**
No cryptographic assumption. This is a different algorithm, not
an inference from successful Q148 runs.

At any cut retain a large part exactly and randomly project the
remainder to a smaller space. A naive second-moment estimate on
the change of the whole matrix does not preserve a rare entry.
A naive relative estimate on the remainder alone does not suffice
either: the retained part and remainder may almost cancel. Two
complex coefficients solve the latter issue for a logarithmic
estimate. No knowledge of a correct description is needed.

## 1. Statement

Use the positive n-wire NOT/CNOT/Toffoli model of Q148 Section 1,
distinct wires, rightmost gate first, N=2^n, any fixed polynomial
source bound s, T=max(1,s(n)), alphabet size a including blank,
b=T ceil(log2 a), 0<eta<=1/16 rational, W=2^floor((1/2-eta)n).
Fix D=floor(N^c) for any fixed rational c>0. Work at sufficiently
large n, W>=8. Use 12(b+1) rounds per attempt.

Each round uses the Gram filter Z of Q148 Section 2 with

    mu(d) = |A(d)|^2,   M = sum_d mu(d),

A a **complex** matrix product on letters with no hidden indices,
initially one. All weights, filter coefficients and output signed
masses are real rationals in the actual algorithm. All tensor
contractions for squared magnitudes pair a copy with its conjugate.
As in Q148, if the mass m after multiplying A by Z is >=M/W^2
and M>0, extract a signed list of actual words implementing P
at price <=W by prefix elimination. Otherwise Z(d*)=1 for every
true spelling d*, and m<M/W^2. If M=0 take Z=1 and continue with
zero weights; do not extract a list. A true d* exists by assumption.

Apply the following operation to each internal cut after the
multiplication. At a cut let X be the current amplitude matrix on
prefixes and suffixes, of rank <=R=D(1+N^2). If rank <=D keep the
matrix exactly before rounding. Otherwise project onto

    k=floor(D/2) selected columns,    h=floor((D-k)/2),

leaving residual C of rank t and squared mass e. Use the Q148
selection rule or any public bounded rational choice with the
stated widths. Use the factorization C=U V in Q148 Section 3
with squared column norms of U in [1,4) and orthogonal columns
(over the complex numbers). Charge

    phi = 1 + ||U||_F^2 ||V||_F^2 / (h ||X||_F^2)
        <= 1 + 4 t e / (h ||X||_F^2).                            (149.1)

An exact cut costs phi=1. Halt as expensive *before* an operation
that takes the product of these predicted factors above W^2/4
in its round. Reset the budget at each new round.

**Conclusion.** The probability of finishing all rounds without
either a signed list or an expensive halt is <=1/4. Thus it is
enough, for instance, to prove probability <=1/2 of an expensive
halt on every short endpoint. Then n^2 independent attempts with
the first verified success suffice for negligible failure in N.
More generally any fixed inverse-polynomial lower bound on
success suffices with the corresponding polynomial repetition.
Everything including all cuts and bit precision is bounded
poly(N,s,D). Q142 gives exact same-wire verified output, common
eventual length 2^floor((1-eta/400)n) and all small-n and padding
conventions of Q148. Couple all attempts by their random bits
for two equivalent inputs: even given both spellings of unequal
length, the full word agrees unless no list was found. Charge
a union bound for poly(N) calls. Padded-source fallback remains
exact for every tape. Without the budget/success estimate there
is **no** unrestricted comparison claim.

Compared with the pointwise reset, the extra charge for the
residual in (149.1) is divided by h. In particular with T>=2 it
suffices at every nontrivial cut that

    e/||X||_F^2 <= h / (8 T R).                                 (149.2)

Then the round cost is <=exp(1/2). A measured expensive round
must violate (149.2) somewhere. The bounds refer to the current
random matrices, not to the initial target table.

## 2. A two-copy projection

For the mathematical analysis take two independent h by t
matrices S_1,S_2 of standard complex normals (independent real
and imaginary parts of variance 1/2, density exp(-|z|^2)/pi).
Write * for conjugate transpose. With i the imaginary unit set

    w_1=(1+i)/2,  w_2=(1-i)/2,
    J = sum_j w_j S_j^* S_j / h,
    X' = (X-C) + U J V.                                         (149.3)

Rank is <=k+2h<=D. As in Q148 the new factors use just the two
sites adjacent to the cut. For any row u and column v the scalar
u S_j^* S_j v/h has mean u v and centered second absolute moment
||u||^2 ||v||^2/h. To see it, rotate u to a multiple of the first
basis row using unitary invariance. The squared length of the
first column is a sum of h independent unit exponentials, each
of variance one. The independent remaining columns contribute
the complementary squared length of v by conditional variance.
Since w_1+w_2=1 and |w_1|^2+|w_2|^2=1, summing over entries gives

    E ||X'||_F^2 = phi ||X||_F^2.                              (149.4)

**Entrywise logarithm.** For any fixed entry x of X, corresponding
entry x' of X', and any 0<epsilon<=1, uniformly in the input,

    E log max(epsilon, |x'|^2)
       >= log max(epsilon, |x|^2) - O(h^(-1/16)).                (149.5)

Use natural logarithms. It is enough to consider |x|^2>epsilon,
u and v the row and column of the tail factors, u nonzero. Put
z=u v, and rotate as above. Conditional on the two first
columns, the contributions of the other columns form a centered
circular Gaussian (possibly zero). For any complex a and an
independent rotationally symmetric displacement, the expected
log magnitude is at least log|a|: at fixed radius r the circular
average is log max(r,|a|), by the power series for log(1-z)
inside the unit disk, or radial limiting at equality. The
logarithmic singularity on a circle is integrable. Thus before
clipping we can lower bound the expected log magnitude by

    E log |x + z B/sqrt(h)|,     B=w_1 G_1 + w_2 G_2,

where G_j=(||S_j[:,1]||^2-h)/sqrt(h) are independent centered,
variance-one standardized Gamma variables. If z=0 the bound is
already sufficient. For z nonzero compare the log potential of
B at -sqrt(h) x/z to that of a standard circular complex normal.
The comparison is **uniform** in that evaluation point.

Here are elementary details of the uniform estimate.

* The density of G_j is proportional, on y> -sqrt(h), to
  exp((h-1) log(1+y/sqrt(h))-sqrt(h)y). This follows by convolving
  the exponential density h times, or integrating over the
  simplex. On |y|<=h^(1/16) the exponent is
  -y^2/2+O(h^(-5/16)) by the cubic remainder. Both this law
  and a real standard normal have outside mass <=h^(-1/8)
  by second moments. Integrating on the interval fixes the
  normalizing constant within relative O(h^(-1/8)) of the
  Gaussian one. This proves TV O(h^(-1/8)); it also gives
  bounded density everywhere since the maximum is at
  y=-1/sqrt(h) for h>1.
* The map (G_1,G_2) to (Re B,Im B) has determinant of absolute
  value 1/2. For independent standard real normals it gives the
  standard complex normal. Hence both planar densities are
  bounded, both second moments are one and their TV distance
  is O(h^(-1/8)). This two-dimensional step is the reason for
  the complex weights; a real multiplier need not give the
  circular average inequality.
* For either variable Y, the function
  log(|Y-a|/(1+|a|)) has uniformly bounded second moment for
  every complex a. Its positive part is <=log(1+|Y|). For
  0<r<1/4, the probability of |Y-a|<r(1+|a|) is O(r):
  for |a|<=r^(-1/2) use disk area and bounded density, otherwise
  the disk implies |Y|>=|a|/2 and use the second moment.
  Integrating this exponential tail proves the assertion.
  Cauchy-Schwarz against the absolute difference of densities
  therefore costs O(h^(-1/16)) in the expectation, uniformly
  in a. The removed constant cancels.

For the complex normal the desired lower bound log|x| follows
again by circular averaging. Restoring the square and clipping
can only improve the lower bound in the case under consideration.
In particular no bound on |z/x| was used.

## 3. Bounded fair bits and rational sites

Here are implementation details so that the ideal Gaussian is
only an analysis tool. Take

    K=12(b+1)T,   B=(K+n+ceil(log2(R+1))+64)^4,
    epsilon=2^(-8(b+1)),     delta=2^(-B).

There are at most K cut steps, counting a trivial stabilization
for T=1. Use 100 B^2 bits per uniform scalar, midpoint grid on
(0,1). With independent such U_0,V_0 form a dyadic approximation
to sqrt(-log U_0) exp(2 pi i V_0) with absolute error <=2^(-B^2).
Use fresh bits for every entry. This is bounded polynomial bit
work: scale U_0 by powers of two to [1,2], evaluate log by twice
the odd-power series at (x-1)/(x+1) (also for log 2), and take
the square root by bisection. For the angle, for example use
pi=16 atan(1/5)-4 atan(1/239) by the tangent addition identity,
the alternating series and the bounded-argument sine and cosine
series. Computing the scalar functions to 4 B^2+O(log B) bits
of absolute precision before final rounding suffices by the
square-root modulus of continuity. All output magnitudes are
<=16 B.

Couple U_0,V_0 to actual independent uniforms by their grid cells.
The corresponding ideal polar variable has the density of Section
2 by the radial change of variables. Except on the event that
the true radial uniform is <2^(-40 B^2), log changes by at most
2^(-59 B^2) for large n, and the square root and rotation then
give total error <=2^(1-B^2). On the exceptional event use
Cauchy-Schwarz, the finite bound and the finite eighth moment
of the ideal magnitude. Thus the L4 norm of the entrywise error
is <=2^(-B^2/2). No conditioning or retry occurs in generation.

Rebase after each step as in Q148 Section 4, now over rational
real and imaginary parts. Pivot by **absolute** determinant;
use squared absolute values for comparisons. There is no hidden
alphabet compression. Round both parts of each rebased site to
a grid of spacing 2^(-B^2). Zero amplitude can be kept exactly
if its norm vanishes.

For clarity the following bounds ensure adequate precision even
on bad tapes.

* Before each round or cut, and before its final rebase, the
  actual amplitude norm is <=2^B. Indeed filtering does not
  increase it. By the column scaling, ||U||_F ||V||_F
  <=2 sqrt(R) ||X||_F. The bounded matrices in (149.3) have
  ||J||_F<=512 R B^2, by the Frobenius product bound. Hence
  each cut multiplies amplitude norm by at most
  1+1024 R^(3/2) B^2 before rounding. Allowing an additive one
  after each step still fits 2^B from 2^(b/2) in K steps, by
  the definition of B. To justify this induction the rebased
  internal entries have magnitude <=2, and final entries
  <=2^B; the telescoping bound on norm error is at most
  2^(b/2) T R^(T-1) (2^B+2)^(T-1) 2^(1-B^2).
  This is <=2^(-B^2/2) eventually. Exact dependence, Gram and
  volume computations between rebasings have polynomial bit
  size by the same minors argument as Q148.
* For **one cut given its actual history**, ideal and finite
  projected amplitudes before rounding differ in L2 Frobenius
  norm by <=2^(-B^2/3). Expand each of the two products in
  (149.3) by differences and use L4 Cauchy-Schwarz on the
  entries. This costs a polynomial in R,B times the entry
  error bound, times <=2 sqrt(R) 2^B. The same estimate with
  exponent B^2/4 includes rounding. By (149.4) the ideal L2
  norm is <=sqrt(1+4R) 2^B. For squared masses, Cauchy-Schwarz
  now gives an expected absolute change <=delta epsilon, also
  bounding the change of any single squared entry. The function
  log max(epsilon,x) on nonnegative x is 1/epsilon-Lipschitz.
  Thus (149.4) holds as an upper bound with additive delta and
  (149.5) as a lower bound with extra loss delta. Trivial
  retention has the same bounds by rounding alone.

Only one-step conditional estimates are needed; the algorithm
never needs to follow the same rank decisions as a continuous
ideal run.

## 4. Bill versus progress, including early exits

Hold the process fixed once it returns a list or halts as expensive.
In a filtering round divide the running mass by the product of
the **already incurred** factors, which are >=1. By (149.4) and
Section 3, at any executed step its conditional expected increase
is <=delta, since the next factor is determined *before* its
projection. The same bound holds at a frozen step. If M was
the initial mass in that round, its conditional expected final
mass (including early expensive exits) is at most

    (W^2/4) (M/W^2 + T delta) <= M/4 + T W^2 delta.

Here a list is extracted before filtering; for such a halt simply
keep its old mass. With J0=12(b+1) rounds the expected mass of
the stopped process is <=2^b+K W^2 delta. On the event F of
finishing without either kind of halt,

    E[1_F M_final] <= 2^b 4^(-J0) + K W^2 delta.                (149.6)

For the latter recurrence set mass to zero on all halted
branches; nonnegativity permits dropping them. Both estimates
hold for history-dependent cuts, not just independent bills.

Fix any one genuine spelling d* in the proof, with blanks as
necessary. Follow the clipped potential

    Psi = log max(epsilon, |A(d*)|^2).

Initially zero, it is unchanged by the filters. By (149.5)
and Section 3 its final expectation is >=-1 for large n:
K is polynomial in n and h grows exponentially in n. On F,
Psi <= log epsilon + M_final/epsilon. On the complement use
Psi <= log(1+M_final). Thus (149.6) and concavity give

    -1 <= Pr[F] log epsilon
         + (2^b 4^(-J0)+K W^2 delta)/epsilon
         + log(1 + 2^b + K W^2 delta).

This implies Pr[F]<=1/4 eventually. In particular neither an
exponentially large union bound over descriptions nor an
assumption of a new favorable witness after each projection
was used. The result remains valid for a unique correct word,
multiple words, blanks, a zero tail entry, or cancellation of
two arbitrarily large terms at the chosen entry. For T=1 no
nontrivial cut is needed. Small n can always use the finite
convention in Q148.

**Gap.** The inexpensive event has not been proved sufficiently
likely for arbitrary short endpoints. In particular small
*absolute* error at one cut is not the relative bound (149.2).
A simple fixed schedule of orthogonal projections that deletes
part of C has no analogue of (149.5) just from an average
squared error guarantee. The next design question is whether
the filter and the order or representation of cuts can be
chosen together to control the product in (149.1).

## 5. Checks and scope

At 146675c plus the experiment delta, standard library, Python
3.14.4, no random choices:

    python3 -B experiments/20261219-xio-direct/check_random_cuts.py

[Script](check_random_cuts.py), [results](random-cuts-results.json).
A five-atom distribution with mass 1/2 at zero and 1/8 at each
of +/-1 +/- i has the required centered complex moments through
degree four for (149.4). We enumerated its product on four
entries for 64 two-coordinate cases with h=1, including exact
cancellation. Arithmetic on these small integer complex values
and halves is exact. This distribution is **not** used in
(149.5): it has atoms and need not protect a witness. The script
also checks the sufficient budget in 2,895 cases and the stopped
mass calculation in 297 cases. It is not a full implementation
or an empirical estimate of success.

The independent [sphere checkpoint](discovery-resume/sphere-checkpoint.md)
suggests changing the law of the projection and adding a small
random scalar perturbation to the tail. That is a separate route;
the estimates here use (149.3).
