# Averaged phase reader: Q19 check and a one-bit-column corollary

2026-12-20. **Keep, conditional reduction.** Checked against the
coordinator's Q19 draft in the request, [Q18](../plain-linear.md)
(two counters, K=5 n^2), [Q17](../rectangle.md) and [Q7](../weak-prediction.md)
Section 4. December B, whole five-state programs, not a uniform
bridge. Sections 1-5 check the draft. Section 6 combines it with
[the digit construction](plain.md) to give a further sufficient
task at **one modulus, one public column bit and global mean only**.
No new premise or external cryptographic input is used here.

**Interface qualification.** The proof gives an implementation
with shared preprocessing per public A,y, which fits the actual
Q17-18 assembly. It does not directly implement a standalone Plain
whose only available row variables are the original A_l,y_l and
the address and whose *entire* preprocessing counts against the
single-call bound. In particular X alone has 3LD residues. Treat
the result as a shared-input variant of Q18, explicitly charging
the new tables once and reusing them in every comparison.

**Cross-check of the subsequently available [Q19](../phase.md).**
Its (19.6) is valid with the sharper exponent (see Section 2 below).
Its larger output grid and 1/8 tolerance, versus the 1/32 version
below, also work: the sampling, mean and table errors sum to at
most (1+sqrt(2)) tau/256 + 8/K < tau/32. The nearest grid point
beats a direction at distance >=1/8 since
tau (cos(pi/K)-cos(pi/4)) > 2 (tau/32+2/K). The consecutive
rounding error is <3/8, and K eventually divides J'. The stated
trial count gives exponent at least 32 n^2 per real coordinate.
I find no additional price or comparison loss beyond the shared
input qualification above.

## 1. Phase identity

Use N=2^n, L=2^(m/2), D=2^floor(m/1024), m as in Q17,
D'=4D, p0=n^4+8n^2, p1=2n^4+1, q=2^p1, J=2^(n^4+7n^2),
J'=2^p0. Write e(x)=exp(2 pi i x). At each p in [p0,p1] put
Q=2^p, reducing A,y,u modulo Q. Assume only as an algorithmic
input a Bit issuer at this width and D', with Q18's whole
comparison (18.2) using the same J, gap beta_p, and fixed schedule
of length <=L^(1-gamma). Its interpreted sign F=(-1)^bit uses
the same fixed test of the whole product on every tape. Require

    c_p = E F sin(2 pi (A' V+c y')_r/Q) >= tau,

for independent uniform A',y',V,c,r and fresh issuer coins. Use
a common inverse polynomial lower bound tau and fixed gamma>0,
uniform negligible gaps and bounded poly(N) generation at all p.
Uniformity in the counter/bucket context follows by simulating it,
not by strengthening that accuracy condition.

One public trial independently draws s uniform in {-1,1}, f fair,
P a uniform XOR shift on the log2 L address bits, X uniform L by
3D, S uniform 3D by D, rho uniform of length 4D. Write

    g=(-1)^f s,    C0=[I;S],    A'=[P A-X S | X],
    y'=g P y+A' rho.

Here (P v)_(P l)=v_l. In each key use draw fresh uniform R of
length 4D, also revealable, and fresh Bit coins. Issue with

    c=a XOR f,             V=s C0 u+R-c rho.

Do not separately emit V or c. At r=P l, with z=(Au+a y)_l,

    z'=(A' V+c y')_r=s z+d,       d=(A' R)_r-f s y_l.

Indeed A'C0=P A, and c(-1)^f=a-f as integers. The observable

    i s F e(-s d/Q)
      = e(z/Q) F [ sin(2 pi z'/Q) + i s cos(2 pi z'/Q) ]          (19a)

has modulus one (i here is the imaginary unit). The sign of the
sine term is positive for both signs of s. Conditional on the
public trial and original operands, V is uniform over R. Thus the
conditional expectation after removing e(z/Q) depends on A',y',
r,c,s, not on u or d. It is important that the Bit algorithm sees
only its specified inputs and fresh coins.

## 2. Why a global mean suffices

Fix l,P,s,f,a, hence r,c. Let G(M) be the expectation over fresh
uniform V and Bit coins of the bracketed expression **times F**
in (19a), M=[A' | y']. Then |G|<=1. Put B=[P A | P y]. For
uniform original A,y reduced modulo Q, B is uniform. Set

                [ C0   -g rho ]
    H=H(S,rho)= [  0      g   ],       M H = B.

For fixed H and B, the trial samples M uniformly on that fiber:
the last 3D columns of A' are free X, the first D are forced,
then y' is forced. Equivalently a uniform M projects to uniform
B. The following bound is for arbitrary such bounded G, including
nonlinear dependence on the full M.

Two independent H1,H2 give a full column rank concatenation mod 2
except with probability <=2^(1-2D). In a mod-2 relation the two
last coefficients agree. If both are zero, the top D coordinates
force equal coefficient vectors v; a nonzero v must satisfy
(S1+S2)v=0, costing <2^D 2^(-3D). If both are one, rho1+rho2 must
belong to the span of the two C0 matrices, costing <=2^(-2D).
A maximal odd minor is invertible modulo Q. Hence on full rank
the pair (M H1,M H2) is independent uniform for uniform M,
row by row.

One must compare functions on the correct spaces: independence
of those two projections does not directly give independence for
two draws from fibers over the **same** B. Center G to G0 and set

    h_H(B)=E[G0(M) | M H=B],       U(M)=E_H h_H(M H).

Then ||G0||_2<=1, ||h_H||_2<=1. Expanding ||U||_2^2, full-rank
pairs contribute zero by the preceding independence and centering.
The other inner products have absolute value <=1. Therefore

    E_B |E_H h_H(B)|^2
      <= E_H ||h_H||_2^2
       = E_M G0(M) conjugate(U(M))
      <= 2^(1/2-D).                                                (19b)

This proves the needed conditional-mean bound via Jensen and
Cauchy-Schwarz, with no union over functions.

In fact Q19 (19.6) improves (19b) to 2^(1-2D). To check the
stronger calculation, let h(B)=E_H h_H(B) and use the same
function h for both projections. Full-rank pairs again vanish;
the exceptional inner products are now bounded by ||h||_2^2.
Consequently ||E_H h(M H)||_2 <= 2^(1/2-D) ||h||_2, while its
inner product with G0 is ||h||_2^2 by conditioning. Divide by
||h||_2 if nonzero and square. Here the posterior law of H given
B is still its prior since each fixed H maps uniform M onto
uniform B. This verifies the sharper bound, not needed below.

For fixed l,a, average over the public P,s,f. Row r becomes uniform,
c becomes fair and s kills the imaginary part of the unconditioned
mean. By Jensen again, the conditional trial mean given the
original A,y,u,a,l differs from c_p e(z/Q) in squared L2 over
A,y by at most (19b). Here P changes B but preserves its uniform
law. No assertion conditional on particular preprocessed tables is
necessary. This use of R removes the fixed u exactly.

## 3. Precision and reconstruction

For concreteness replace tau by a known lower bound n^(-b0) with
fixed integer b0>=0. Use H0=n^(2b0+4) trials per width, independent
through the public preprocessing, with fresh R and Bit coins per
use. At one honest call and address, the chance the conditional
mean error exceeds tau/1024 is at most 1024^2 2^(1/2-D)/tau^2.
Conditional on the original operands, the H0 observations are
independent. For a real variable in [-1,1], the centered log mgf
has second derivative equal to the variance under exponential
tilting, at most one; integration and exponential Markov give
two-sided tail <=2 exp(-H0 t^2/2) for the mean. Apply this to
both coordinates at t=tau/2048. Thus the simultaneous failure
probability per Plain is at most

    L (p1-p0+1) [1024^2 2^(1/2-D)/tau^2
                        + 4 exp(-H0 tau^2/(2*2048^2))].            (19c)

This is negligible in N uniformly in fixed a. Trials are independent
within this marginal experiment, not necessarily across addresses,
widths or calls after reuse. Q18's honest A,y_i marginals are uniform
and its call keys and choices do not use the trial preprocessing;
union bounds across the polynomially many uses suffice.

Take a 256-point grid in turns. Approximate each sample phasor
and each unit grid vector to Euclidean error <=tau/4096. Use the
grid maximizing dot product with the empirical sum, ties fixed.
The best ideal grid point beats every point at circular distance
>=1/32 by at least

    tau (cos(2 pi/512)-cos(2 pi/32)) > tau/64.

On success in (19c) the total error per candidate after dividing
by H0 is <tau/256, including sampling, conditional mean and both
dyadic approximations. Thus h_p, the signed or unsigned grid
estimate, has circular error <1/32. The estimator never has to
divide by the mean or compute an inverse trigonometric function.

Use one integer representative z modulo q for all widths. Write
h_p=z/2^p-k_p+err_p with integer k_p. Then

    round(2h_(p+1)-h_p)=k_p-2k_(p+1)

since 3/32<1/2. The proposed output

    2^p0 h_p0 + sum_{p0<=p<p1} 2^p round(2h_(p+1)-h_p) mod q

is z-q k_p1+J' err_p0 modulo q. The first term is integral since
256 divides J'. This handles crossing zero, an exact grid value,
and the single-width boundary without an iterative carry decision.
Off success every tie and rounding still has a fixed convention.

## 4. Comparison, with preprocessing retained

Write the two Q18 keys as u-b theta with private control b=0,1,
and y=A theta+e0 at full q, e0 in J-boxes. In a single trial

    theta'=g C0 theta+rho,         y'=A' theta'+g P e0.

The original side b=f has transformed control zero. Its transformed
key minus the other transformed key is theta' for both f. For one
Bit comparison take the supplied A',y',theta',e*,V0. Choose P,s,f,S
as in the trial, use the last 3D columns of A' for X and put

    A mod Q = P^(-1) A' C0,         e0 = g P^(-1) e*,
    rho = theta'-g C0 theta,        R = V0-s C0(u-f theta).

Take independent uniform upper lifts of A to q and independent
full-width u,theta; set y=A theta+e0 at q. The last two equations
are modulo Q. Given P,S the map between (A mod Q,X) and A' is a
bijection. The two mask equations are translations of independent
uniform columns given the other context. Thus all fields, including
R and the complete coarse and fine public inputs, have the intended
joint law apart from the box endpoint. Reflecting [-J/2,J/2)
costs 1/J per coordinate when g=-1 and zero otherwise. Use a total
signed encoding on the extra endpoint, not an abort conditioned
on the challenge. Reduction to Q does not identify endpoints here.

Generate every other trial, width and use with that same original
context; **reuse** this trial's preprocessing in other calls that
share it, drawing independent call masks. For f=1 reverse the Bit
comparison. Orientation can be fixed and averaged, or the test
complemented on that public branch. The challenged tapes are never
needed. Telescope only over the changed Bit lists. Including the
complete preprocessing, a sufficient loss for (18.2) is

    beta0 <= H0 sum_{p=p0}^{p1} (beta_p + 2 L/J).                  (19d)

This is for one change with other calls generable in context, as
in Q18 Section 3, not for fresh preprocessing secretly substituted
in a shared table. In particular the Q18 counter reduction can use
this expanded observation directly.

## 5. Printed length and actual reader

* Precompute A'[P l,:], y'[P l] as shared row tables for each
  width and trial per Q18 public pair. A Bit address instruction
  for r=P l just swaps its two permutation choices when the
  corresponding public XOR-shift bit is one. Equivalently use
  shifted address bits in the shared table. The schedule on the
  underlying row variables is fixed; s,f can be public constants
  at fixed slots. The full product sign is tested by [Q7 Section
  4](../weak-prediction.md) using constantly many copies and
  inverses, including on invalid products.
* In parallel compute d from the shared row, the per-key R and
  y_l. With D'=4D the [Q10](../point-slot.md) arithmetic bound is
  64 log2(4D+2)+O(log n) fan-in-two levels, hence flattened cost
  poly(n) (4D+2)^128 <= poly(n) L^(1/4). Use p-bit partial products,
  carry-save compression and final prefix carries. The sign and
  residue negations fit this bound. This arithmetic is **not**
  inside each Bit instruction.
* The leading O(log n) phase bits with a sufficient constant
  determine a phasor to the required precision by a polynomial
  table, since angular error is <=2 pi times truncation. Compute
  dyadic constants with extra guard bits (the arctangent series
  for pi/4 and the bounded-argument Taylor series suffice in
  poly(n) at inverse polynomial accuracy). Sums and dot products
  of these dyadics can then be exact, working with integer
  numerators. Grid selection, comparisons, signed local rounding
  and modular sum have depth O(log n) by balanced tests, parallel
  products, carry-save trees and prefix carries. A constant grid
  allows all scores in parallel. There are polynomially many
  trials, phases, mask bits per coordinate and final output bits.

Above the separate Bit products and d computations there are only
O(log n) levels, so commutator expansion and bit duplication give
per-key price poly(n)(L^(1-gamma)+L^(1/4)) for all output bits.
All branches implement identity or the desired 5-cycle on all
states, rightmost acting first. R itself has O(D poly(n)) bits
per use. All tables and compiler work are bounded poly(N).

Including raw shared X,S,rho and transformed rows for both axes
and all Q18 counter bits costs at most

    poly(n) (I/B0) (L D + D^2 + L),       B0=L^2.

This replaces a smaller preprocessing count in Q18. In Q17 the
choice pair uses (bucket, column, other local index), and a
scheduled public bit uses at most the whole row. Lookup cost
including all multiplicities is bounded by

    poly(n) ((I/B0) M_outer L + I) (L^(1-gamma)+L^(1/4)),

where M_outer is Q17's column count. The raw shared count fits
inside this bound. No factor D is charged per Bit instruction:
each reads one predetermined bit, not a multiplexer over the
whole new row. The original slot saving therefore persists with
any fixed effective exponent below min(gamma,3/4). In contrast,
printing X afresh per key or trying to supply its independent
row entries from just the original row variables is not justified
by this accounting. Use the existing finite canonical cutoff.

## 6. Further reduction: one bit of the public column

The subsequently available [Q20](../binary-phase.md) reaches
this same target with a different, more efficient estimator.
Its half-open residual average is indeed
(2/q)(cot(pi/q)+i): summing cosines symmetrically leaves the
real part indicated, and the sole unpaired endpoint is +q/4.
There the sign reflection is applied to the key before averaging,
so the residual depends on the original a, not the randomized c.
Its real mean >=tau/2 is preferable to the Omega(tau^2) guarantee
below. The following is an alternative proof from the Q19 trial.

**Proved implication, conditional only on constructing the smaller
issuer.** One can keep the *global* average and still remove the
width family, the explicit error variable and all but one bit per
row of the extra public column. Keep shared preprocessing. Use q
alone and D'=4D. Set B(x)=1[x mod 1 in [1/4,3/4)].

Seek a Bit list with the same price and normalized sign F, but
on public A',b (one bit b_r per row), private V,c, with V given
as ordinary binary digits of D' residues. The only comparison is:
draw A',V0,V1 independent uniform, put

    b_r=B((A'(V0-V1))_r/q),

retain A',b,V0,V1 and compare complete lists on (V0,0) and
(V1,1). Require negligible gap beta. On independent uniform
A',b,V,c,r and fresh tapes require only

    E F (-1)^(c b_r) cos(2 pi (A' V)_r/q) >= tau.                 (19e)

This is the cosine convention of [plain.md](plain.md), but **no
per-matrix or per-row** qualification on the mean. The input
digits multiply publicly shifted columns, not fresh independent
columns at each digit.

For the level formerly at p take w=2^(p1-p). Once per shared
level draw an independent L-column h of uniform integers in
[0,w) and put Y=w y+h mod q. On honest data A,Y are uniform
independent: the random low digits fill exactly the missing
digits of w y. This includes w=1 with h=0. Run the Section 1
preprocessing at **q** with Y in place of y and private w u.
Use b_r=B(y'_r/q) as the sole extra Bit input. Now

    z'=s(w z+a h_l)+d,      d=(A' R)_r-f s Y_l.

Use the observable

    W F e(-s d/q),   W=1[dist(y'_r/q,b_r/2)<delta],

with dyadic tau/256 <= delta <= tau/128. This is a public multiplier
after the Bit call, not a rejection step. Conditional on the
original operands and h the factored phase is e((w z+a h_l)/q).
The remaining bounded function again satisfies (19b) over uniform
A,Y. Averaging the signs now gives a cosine, not a sine.

Under the uniform enlarged matrix law, conditional on A',b,V,c,r,
the probability pi0 of W=1 is the same for either bit and at least
delta eventually. Indeed y'_r is uniform on the corresponding
half circle, and translation by 1/2 exchanges the halves. The
issuer sees only b, so its sign is independent of the residual
within the half given those inputs. On W=1 the cosine of z'/q
in turns differs from (-1)^(c b_r) cos(2 pi (A' V)_r/q) by at
most 2 pi delta. Thus the global real mean is at least

    pi0 (tau-2 pi delta) = Omega(tau^2).

Apply Sections 2-3 with this lower bound instead, keeping h fixed
within each level and averaging over it for (19b). The extra phase
a h_l/q has magnitude <=1/J', so the final phase errors relative
to z/2^p are <1/16 eventually. The same rounding identities work.
W, h and Y are shared inputs of the same or smaller price.

For comparison use the supplied V0,V1, put theta'=V0-V1 and
generate A=P^(-1) A'C0, X from A', and independent original
theta,u,e0,h. Take

    rho=theta'-g C0 w theta,   R=V0-s C0 w(u-f theta).

These are uniform independent translations even though w need
not be a unit. The actual extra column is

    y'=A' theta'+g P(w e0+h).

The Bit column in the comparison agrees with the actual one
except near the two quarter boundaries. Unless every coordinate
of theta' is even (probability 2^(-4D)), A' theta' is uniform
given theta'. The union cost, including endpoint ties, is at most

    2^(-4D) + L (4 w (J/2+1)/q + 4/q).

This is negligible since w<=q/J' and J/J'=2^(-n^2). Generate
all other calls with the actual context and charge this probability
on each side of a challenged call, exactly as in Section 4. No
uniformity of a hidden preimage is required: the two keys are
supplied by the comparison and all transformations use known
operands. The shared preprocessing stays public even here.

**First open step.** Construct the short issuer with (19e) and
its complete comparison, or the draft's Bit family. Neither is
asserted to exist here. The reductions are internal positive
implications only; they do not supply Q18 unconditionally.
