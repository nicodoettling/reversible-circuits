# Q172. Width reduction with an arbitrary protected part

21 December 2026 on 146675c with the direct drafts.
[Q170](biased-tangent.md), [Q171](mixed-tangent.md),
[phase sweep](discovery-resume/phase-sweep.md),
[contract](plan.md). **Unconditional compression lemma.**
This removes the unique-suffix condition of the phase sweep
for a different random folding. In particular it works for
*every* amplitude with arbitrary cancellations, not merely
for marked histories. Its expected squared cost is explicit
and still needs to be paid. No general gain is claimed.

## 1. One dimension less

Write h(z)=log max(f,|z|) for any fixed f>0. Let d=k+1,
k>=2. Let u be uniform on the unit sphere of complex d-space.
Independently draw an angle phi of density 1+cos(phi) relative
to the uniform angular measure. Define

    P = I - u u*,        t = 1 + (2/k) exp(i phi),      J=t P.

For arbitrary complex a and d-columns p,q,

    E J = I,
    E h(a+p*J q) >= h(a+p*q).                                 (172.1)

Thus we can leave unrelated coordinates alone: their combined
contribution is just a, potentially almost canceling p*q.
J has rank at most d-1 on *every* tape. The expectation of
the matrix is clear since E t=1+1/k and E P=(k/d)I. Matrix
unbiasedness by itself would not imply the log inequality.

Here is a proof including the scalar integration. The mean
of h on every circle is at least h at its center, by the
degree-one log identity in Q170 with the floor. The same
is true of h composed with any complex affine map. For a
fixed center the circle mean of each such function increases
weakly with radius: for a smooth function with nonnegative
Laplacian its radial derivative is the disk integral of
the Laplacian divided by the circumference. For the present
functions take instead

    h_s(z)=log(f^(2s)+|z|^(2s))/(2s),     s=1,2,...

with uniform error <=log(2)/(2s). The radial Laplacian is
2s f^(2s) |z|^(2s-2)/(f^(2s)+|z|^(2s))^2 >=0, and a complex
affine substitution multiplies the Laplacian by the squared
modulus of its slope. This also proves the circle and disk
inequalities needed below without any differentiability at
the clipping boundary.

Assume p nonzero and rotate so p is in the first coordinate.
Conditional on c=P_11=1-|u_1|^2, the contribution to p*P q
from the other coordinates is circular about zero, while
the diagonal contribution is c p*q. This follows by a
common phase rotation of u_2,...,u_d with u_1 held fixed.
After averaging on that phase it suffices to show

    E H(c t) >= H(1),             H(v)=h(a+(p*q)v).

The density of c on [0,1] is k c^(k-1). For example take
independent complex coordinates of density exp(-|z|^2)/pi
and normalize the vector. The direction is unitary invariant
by change of variables, phases are independent uniform, and
the squared moduli before normalization are independent
unit exponentials. Changing to their sum and proportions
gives a density proportional to exp(-s) s^(d-1) times
constant density on the simplex. The volume with first
proportion >=1-c scales by c^(d-1), proving the claim.
The zero-p case is immediate.

Put r=2/k and first use smooth H as above. Write D(c) and
C(c) for the disk and circle means of H about the real
point c at radius rc. Put L(c) for the circle mean of
cos(phi) H(c+rc exp(i phi)). Direct differentiation gives

    c D'(c) = (2/r) L(c) + 2(C(c)-D(c)).

Indeed moving the center gives the average horizontal
derivative over the disk; by integration on horizontal
segments this is 2 L(c)/(rc). Differentiating the radius
gives 2(C-D)/c by the radial integral. Because 2/r=k,

    integral_0^1 k c^(k-1) (C(c)+L(c)) dc
      = D(1) + (k-2) integral_0^1 c^(k-1) (C(c)-D(c)) dc
      >= H(1).                                                 (172.2)

The boundary term at zero vanishes. The sign of k-2 and
monotonicity of the circular means are important. Take
the uniform limit to prove (172.1). At k=2 the second
term vanishes. This proof makes no claim at k=1.

## 2. Arbitrary dimension drops and the exact price

For 2<=k<d, take a uniform rank-k orthogonal projection P
on complex d-space. Scale it by

    t = product_(j=k)^(d-1) [1+(2/j) exp(i phi_j)],     J=t P

with independent biased angles as above, also independent
of P. This is obtained by removing one uniform direction
at a time in the remaining subspace. The resulting subspace
law is invariant under every fixed unitary by induction.
The rank-one proof can be applied conditionally in each
remaining space, absorbing the previous scalar into the
left or right operand. This proves (172.1) again. The
unconditional mean is I by multiplying the conditional
expectations. On every tape,

    |t| <= d(d+1)/(k(k+1)),
    E |t|^2 = s = product_(j=k)^(d-1) (1+2/j+4/j^2).

There is an exact formula for the added mass. Define

    A0 = k(d k - 1)/(d(d^2-1)),
    B0 = k(d-k)/(d(d^2-1)).

Then

    E |a+p*J q|^2 = |a+p*q|^2
                  + (s A0-1)|p*q|^2 + s B0 ||p||^2 ||q||^2.  (172.3)

To verify the projection moments, unitary invariance gives
E P_11=k/d. Let x=E P_11^2, y=E |P_12|^2 and b=E P_11 P_22.
The identities P^2=P and trace P=k give x+(d-1)y=k/d
and x+(d-1)b=k^2/d. Rotating the first coordinate to
(e_1+e_2)/sqrt(2) gives x=(x+b+y)/2: the mixed terms
with unequal phase exponents vanish. Thus b=x-y=A0
and y=B0. Rotate p onto the first coordinate and expand
in q to obtain the second moment (172.3). The cross term
with a is unchanged by unbiasedness.

For one deletion, with d=k+1, the numbers simplify to

    A0=(k^2+k-1)/((k+1)(k+2)),   B0=1/((k+1)(k+2)),
    s A0-1 = (3 k^2 + 2 k - 4)/(k^2 (k+1)(k+2)).             (172.4)

Both coefficients of the excess in (172.3) are O(1/k^2).
For a matrix cut with an arbitrary protected part and
tail L R, the summed excess is exactly

    (s A0-1) ||L R||_F^2 + s B0 ||L||_F^2 ||R||_F^2.            (172.5)

Only the tail enters this price. For instance, for a
rational factorization of an actual tail of rank d one
can balance as in Q169 Section 3 (use adjoints), giving
||L||_F^2 ||R||_F^2 <= (1+eps)d ||L R||_F^2. A single
deletion then costs at most O(1/d) of the *tail mass*,
even with cancellations against the protected part.
One must not substitute this estimate for the actual
cost of several simultaneous bond changes.

## 3. A test at all the bonds

Apply this to a polynomial-width trial X on T slots, initially
agreeing with the current amplitude A on genuine words. For
example take X(w)=A(w)[Q_w(x)=P(x)] using one record selected
by the actual miss mass, as in phase sweep (F1). At each bond
choose a basis, a protected block, and a tail d to be reduced
to k>=2 coordinates. Use independent projections at different
bonds. Choose widths so the protected dimension plus k is
<=D, the prescribed permanent cap. Bonds already within D
may be left alone. All choices of bases and blocks in this
test are fixed before the fresh projection draws.

The conditional inequality (172.1) applies to a whole scalar
entry given **all other bonds**. Indeed freeze their values;
the contribution via the protected coordinates is a and the
remaining bilinear form has the stated p,q. Remove random
projections from the log inequality in any order. Consequently

    E h(output(w)) >= h(X(w))

for every word, with no suffix assumption and no orientation
restriction. In particular use it at the true witness. It
also composes with the Q170 and Q171 log guarantees by taking
conditional expectations. Each rank-k matrix factors through
k coordinates, so even after absorption into adjacent tensors
the permanent caps hold simultaneously.

For the price, double each site with its conjugate on the same
letter and sum it over that letter. Between the doubled sites,
on a tail-tail pair of bonds the exact expectation is the
operator

    s A0 I + s B0 vec(I) vec(I)*,                              (172.6)

where vec(I) has ones at the d matched pairs and zeros
elsewhere. All other sectors (including a single tail)
get the identity, with no mixing between sectors. To see
(172.6), the entries of E[P_ij conjugate(P_lm)] vanish
unless {i,m}={j,l} as multisets by independent phase rotations.
The two possible matchings have values A0 and B0, and a
coincident matching has value x=A0+B0. Apply the scalar
second moment on the double tail and the first moment on
the mixed sectors. This contraction charges all interactions
of the different projections and is polynomial over rational
complex input data. It gives the *whole* expected squared mass
including the contribution of every true and false word.
If the initial site matrices are polynomials in a common
phase as in Q170, track both degrees in the doubled
contraction and apply (170.4) last. For a finite mixture,
price each layout and average. All post-change width costs
and the Gram tests use the chosen actual program.

Thus one may price trials larger than D **before** drawing a
single new representation. For the unscaled record filter,
a failed price exit leaves initial filtered mass at most
(1-3 mu/4)M. It suffices that (172.6) give total <=
(1-mu/4)M. This is a sufficient test, not a bound on (172.6)
for arbitrary choices of bases or caps.

## 4. A less demanding use of a compressed direction

Suppose the current product uses D0<D channels throughout.
Allow an auxiliary compressed product B with at most D-D0
channels on the same slots. It comes from an arbitrary
temporary marked product X by the preceding rule. Let
X agree with A on genuine words, and suppose

    E ||B||^2 <= C M,      Re <A,X> <= (1-b) M                 (172.7)

with 0<b<=1 and C>=1. The first is a doubled contraction;
the second is also computable when the two orders agree.
A polynomial upper bound C is sufficient here, even if the
auxiliary product would by itself have **more** expected
mass than A. With r=b/(4C) take

    A' = (1-r) A + r B.

The log argument works with every protected offset, so apply
it with the extra protected contribution (1-r)A(w). The
unprojected value is A(w) on genuine words. Expectations
of the projections give E B=X, hence

    E ||A'||^2/M <= 1 - 2r(1-r)b + r^2(C-1)
                  <= 1 - b^2/(4C).

For instance X can be the single-record filter above. A
second option is X=A z(w) in the signed-price notation:
on an extraction miss its norm is below theta sqrt(M) and
b=1-theta suffices, without any suffix constraint on its
auxiliary bonds. This second product uses the price circuit,
not an oracle for a witness. Direct sums cost actual
D0+(D-D0) channels. These statements do **not** show
that enough spare channels remain in subsequent rounds.
Section 3, not this cheaper inequality, can be used to
price a further reduction on the combined product.

## 5. Bounded fair-bit implementation

Use the stopping and clipping argument in Q170 Section 4.
Here are details on approximating the new draws without
ever increasing the actual rank. All site and gauge data
supplied to a plan have polynomially bounded bit length
at the reset precision and all dimensions are polynomial.
Use the exact rational doubled calculation before accepting.
As there, require a pass with H<=(1-gamma)M. For (172.7)
one may instead use its certified upper bound.

One exact ideal construction of a nested projection frame
is the following. In a j-dimensional space draw a uniform
unit vector recursively. At j=1 use a uniform circle phase.
For j>1 let c=U^(1/(j-1)) with U uniform on [0,1], choose
a uniform phase v, and return

    (v sqrt(1-c), sqrt(c) u'),

where u' is the independent uniform unit vector from
j-1 dimensions. This is exactly the sphere law by the
simplex proof in Section 1. Complete to a unitary with
this first column by applying first the real rotation
in coordinates 1,2 with first column (sqrt(1-c),sqrt(c)),
then diag(v,U') where U' is the recursively completed
unitary. Keep the remaining columns and repeat the
procedure in their span, using fresh draws for each
removed column. The final d by k frame Q gives P=Q Q*.
Use factors t Q and Q* in the two neighboring sites,
not a rounded d by d matrix. Protected coordinates pass
unchanged. This costs polynomially many elementary factors.

For phi/(2 pi), invert x+sin(2 pi x)/(2 pi). Although
the derivative vanishes at 1/2 it is >=8(x-1/2)^2.
Over any interval of length a the increase is therefore
>=2 a^3/3. Approximate bisection and dyadic uniform
midpoints as in Q170 consequently need only O(p+1)
bits for phase accuracy 2^(-p). The root for c and
both square roots can use dyadic bisection of the
powers. On [0,1], |x^(1/j)-y^(1/j)|<=|x-y|^(1/j),
so O(j(p+1)) bits suffice even at zero. No division
by a random length and no unbounded retry are needed.
Use rational real and imaginary parts. Regardless of
rounding, both factors still use exactly k inner slots.

For explicit uniform norm accounting, expand the trial
into a list of L elementary matrix factors including
the original site matrices, gauge factors, frame rotations,
scalar factors and their adjoints as used. A single
fixed word selects one list. Take an integer K>=2
bounding the operator norm of every exact factor on
every word, using e.g. dimension times maximum entry
bound plus 4. A scalar t can be split into d-k
factors of magnitude <=2; use the same bounds for
constant extensions with protected coordinates.
Both L and log K are polynomial. The entire ideal
counting norm is <=R0=2^B K^L. Pick a **public** upper
bound R>=R0+1 for all attempts from the polynomial
bit caps, including the initial amplitude. This bound
must not depend recursively on the precision chosen
for its own reset. One way to avoid that dependence
is to stop as overflow at a pre-step norm above
R1=2^(2B+10). Use R0 only to bound the immediate
unreset ideal product and the precision for its
evaluation. If the rounded evaluation is above R1,
stop **before** reset; the capped-norm pre-step
therefore always has a fixed reset precision.

More explicitly, use a per-step tolerance e0 with
2e0<=1/(64J) and (2R0+1)e0<=gamma/1024, and choose
input dyadics giving operator norm errors <=a<=1
where 2^B L a (K+1)^L<=e0/2. If no overflow, reset
as in Q170 to absolute error
min(1/(256J),gamma/(8192(R1+2))); in this last case
it is enough to use R1+2, not R0, in the squared
error estimate for the reset. This last grid is
fixed independently of any temporary factors.
Thus the two inequalities of (170.7) hold with
1/(32J) and gamma/512 in place of its tolerances.
If overflowed, freeze the **actual** rounded evaluation
without a reset. Its potentially large log is handled
by expectation, not by using its bit bound in the
attempt count.

Here are the resulting stop probabilities to avoid
a dependence on R0 in the number of attempts. With
J as in Q170, expected final mass of the frozen process
is <=2^B+J gamma/512, and the paths still active after
J have unnormalized expected mass <=2^B exp(-gamma J)
+1/512 <1/256. At the first overlarge evaluation
the mass exceeds R1^2. Thus the probability of such
a stop is <= (2^B+J gamma/512)/R1^2. Let p be the
probability of **any** stop, and fix one genuine word.
The clipped-log expectation is >=-1/32. Unstopped
paths contribute at most -(1-p)log 2 + 2/256.
On stopped paths the contribution is at most

    (p/2) log(1+(2^B+J gamma/512)/p)

by concavity of log(1+x), taking zero at p=0.
For example p>=1/(16(B+4)) follows for B>=1:
the upper bound is increasing in p and at the
proposed threshold its positive term is at most
[(B+2)log 2 + log(16(B+4))]/[32(B+4)] < 1/8.
Here J gamma<=4(B+3)+1 and 2^B+J gamma/512+1<=
2^(B+2). The overflow probability is less than
half this lower bound. If a reset raises the
norm just beyond R1, use R1+1 as the pre-step
bound; an actual overflow is tested only as
specified above. Thus polynomial repetition suffices
for a verified response **or** a failed plan. This
does not give a lower bound for the former alone.

The construction uses no observation of a private
spelling, and all final price responses are verified.
For the original complete-word goal we would still
need sufficient progress for arbitrary promised
tables and the physical transfer of signed powers.
No bound on the general cumulative cost of (172.6)
is claimed.

## 6. Finite checks

Commit 146675c with the drafts, Python 3.14.4, standard
library, deterministic inputs:

    python3 -B experiments/20261219-xio-direct/check_log_projection.py

[Output](log-projection-results.json) includes 3,003 dimension
pairs in the projector identities, 1,458 closed integrals
for monomials in v and its conjugate in (172.2), 36 offset
examples (including full cancellation) with 12,528 weighted
terms and 576 damping bounds. For the one-deletion moment
check the ray is uniform on the coordinate axes with total
mass 1/(d+1), otherwise flat with independent fourth-root
relative phases. This gives E |u_1|^4=2/(d(d+1)) and
E |u_1 u_2|^2=1/(d(d+1)), with unmatched phases vanishing.
The scalar phase there has masses 1/2,1/4,1/4 on 1,i,-i
for the exponential term. These finite laws are for the
first two moments **only**. The log proof and the actual
bounded approximation in Section 5 use the continuous
laws of Section 1.

## 7. A deterministic sufficient bound for a whole schedule

For a fixed nonzero X there is also a useful price test
depending only on its **original** ranks d_i at the cuts.
It requires no information about the true word and no
adaptation after random projections. Use the full log
projection at each cut with d_i>D>=2 down to D, leaving
other cuts alone. Let I be this set of cuts. For any
positive rational eps<=1 one may achieve

    E ||Y||^2 <= ||X||^2 product_(i in I)
      [(1+eps)^2 (d_i/D) exp(3(1/D-1/d_i))].                   (172.8)

Specifically do exact prefix-basis compression, then use
the rational orthogonal prefix gauge from Q170. Rescale
to norms in [1,1+eps] rather than [1,2), by square-root
bisection in the original Gram data for each cut, using
the same rounded scales for the inverse change. Each
solve has polynomial bit cost in the input sizes and
log(1/eps). Let B_i be the Gram matrix of the original
prefix columns, **before** the insertion at cut i. Thus
I_id <= B_i <= (1+eps)^2 I_id at each proper cut, in
positive semidefinite order. The terminal Gram is the
scalar ||X||^2.

At a cut suppose the expected prefix Gram is <=c B_i,
starting with c=1. Independence of its J from the past
gives the new expected Gram <=c E[J* B_i J]. At a
compressed cut this is bounded above by

    c (1+eps)^2 E[J* J] = c (1+eps)^2 s_i (D/d_i) I_id,

where s_i is s of Section 2 for d_i,D. This also bounds
the new Gram by that same scalar times B_i. Pay nothing
at an untouched cut. Passing through the next original
site is a positive linear map G -> sum_a M_a* G M_a,
so the induction continues with the new scalar. There
is no assumption of independence of the prefix columns.
Finally

    s_i (D/d_i) = (d_i/D) product_(j=D)^(d_i-1) (1+3/(j+1)^2)
                <= (d_i/D) exp(3(1/D-1/d_i)).

The last inequality uses 1/(j+1)^2 <= 1/j-1/(j+1).
Use the rational product before exponentiation in the
algorithm. This bound on the actual simultaneous schedule
does not multiply hypothetical single-bond Frobenius
bounds on the original diagram.

For example, at an extraction miss take X=A z(w) (the
word price, not a phase). It agrees with A on genuine
words and has squared mass <theta^2 M. With the original
ranks of this X and eps=1/(64T), the explicit condition

    product_(i in I) [(d_i/D) (1+eps)^2
                  product_(j=D)^(d_i-1) (1+3/(j+1)^2)]
                 <= 1/(2 theta^2)                              (172.9)

suffices for a **half-mass step without spare channels**.
At a zero product function take the exact zero update;
it agrees with A on genuine words in this case. In the
damped version the same estimate with the auxiliary cap
can instead be polynomially large. In particular the
sufficient condition does not require each rank <=D:
even a few large excesses are permissible, and a modest
relative excess at many cuts is also allowed.

Neither the input size promise nor (R4) alone has been
shown to imply (172.9). Needed is an efficient choice of
presentations or another continuation when their products
of ranks are large. [Tail merge](
discovery-resume/tail-merge-checkpoint.md) considers charging
singular tails instead of relying exclusively on this
rank-only bound.
