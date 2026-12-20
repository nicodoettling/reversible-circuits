# Q83. Random parities, one input format, constant tolerances

20 December 2026. **Author proof of a conditional reduction.**
[December B](plan.md), through the [two-leg construction](review-q9-q11/plain-iid.md).
This is an alternative to [Q82](row-marks.md), not a claim
about a sparse-label issuer. Here the desired program takes
**one binary string, no mode, no error positions, no auxiliary
witness**. Both accuracy and the allowed comparison gap can
be constants. The output is read at a uniformly random address
for the accuracy requirement. Nothing in this note treats
the missing algorithm as a hardness assumption.

We use only the ordinary width-k term of the two-leg
construction and the unchanged separate outer terms. All
matrices, shifts, shares and vector products below are binary.
Use the word, fair-tape, sized nonuniform and enlarged poly(N)
conventions of [Q80](quadratic-blocks.md).

## 1. Sufficient task

Use n,h,b,J of Q80. Use the two-leg parameters with d=1/2:

    M=2^ceil(log2(1024 J n^2)),    k=2^(2 floor(b/5)),
    p=1/sqrt(k),     t=p+(1-2p)(1-(1-p)^4)/2,
    r=2t(1-t),       D0=k^2+2k+2.

Take depth l=2 ceil(log2(n+2)), D_i=4^i D0 and D=D_l.
Thus D=M^(4/5+o(1)), r=2^(-Omega(n)).
Fix any **constant** dyadic 0<tau<=1 and 0<c<1/2.
Let lambda=(1-2c) tau. Let m be an odd constant
>=1024/lambda^2 (one may take the smallest one). Set
C0=16 m^2. The following two conditions suffice.

* At an iid fair M by D matrix A and an independent uniform
  D-bit z, the sign read at a uniform address j by the
  publication on (A;z) must have mean correlation >=tau
  with (-1)^(A z)_j, averaging all these variables and
  the coins.
* Draw a uniform nonzero D-bit difference d0, uniform
  independent z and iid rate-c bits f of length M. Draw A
  uniformly subject to A d0=f. This is simply independence
  of rows with the indicated parity. Compare publications
  on (A;z) and (A;z+d0). Give the observer A,z,d0,f and
  the public setup coins. Require absolute gap at most

      1/(32 C0)

  eventually for each enlarged nonuniform poly(N) size.

Use the Q80 packed bank and whole-product sign convention,
with the bank computed from A and public coins only. Count
all permitted choices summed over positions, at most
M^(1-gamma) 2^o(n), any constant gamma>0. All program and
bank sizes are worst case. This is a task to **construct**
a short randomized program and prove its security, not an
extra assumption on its inputs. In particular no uniformity
of the published words or exactness in the second experiment
is requested. Direct parity costs O(D) options and suffices
for utility only.

## 2. Source of the comparison and its orientation

Use [the two-leg proof](review-q9-q11/plain-iid.md)
Sections 1-5. A single input is z=(u,mu), public matrix
A=[X | W], and the desired sign for a real reading is
approximated by (-1)^(A z)_j. Disregard E in the publisher.
In the comparison of the two openings we have (counting
both the final zero column in the two-leg tensor and W)

    z=(u,0),    d0=(u+v,1),     f=E+E',    A d0=f.

Conditional on d0,f the first D0-1 columns of A are
independent uniform and determine the last. The bits of f
are iid rate r. The observer retains both complete openings.
On either side the new procedure only uses A and its own
input.

The intermediate comparison at width d' will have uniform
nonzero d0, independent uniform z and f uniform of fixed
weight w, where

    |w-Mr| <= n sqrt(M r).                                         (83.1)

A is uniform with A d0=f. We require negligible gap uniformly
in these w, **averaged**, not for each matrix separately.
By the binomial tail inequality (83.1) fails with probability
at most 2 exp(-n^2/3) eventually, since n<=sqrt(Mr).
We will actually obtain at the root a uniform bound for
each fixed d0,z,f of this weight, averaging over A. This
suffices for the displayed source orientation: even the
two entire error tapes can be fixed in the reduction, as
A then has exactly this conditional law. Root accuracy will
be at least 7/8 at uniform A for either fixed input, including
the marked one. Since t=o(1), the mean marked correlation
with the actual bit is then at least 3/4-2t>=1/2. Taking
absolute values inside the matrix and address average can
only improve it. This supplies d=1/2 above.

## 3. Converting the last constant-noise test to fixed weights

First make one call of Section 1 at width D after the following
public preprocessing of the actual matrix A. Take a uniform
row permutation P and a uniform invertible D by D matrix Q.
Mark each row independently with probability 2h, where

    h=(c-r)/(1-2r).

Eventually 0<h<1/2. Draw an M by D matrix B whose unmarked
rows are zero and marked rows are independent uniform. Put

    A'=(P A+B) Q^(-1),        z'=Q z+V,

with V a fresh uniform D-bit vector released by the response.
All other choices above except z,z' are public. Use the child
sign at P j corrected by (-1)^(A' V)_(P j) on unmarked rows;
on marked rows use one fresh independent fair sign (one coin
for the entire program suffices). When A is uniform, A' is
uniform independently of P,Q,B and the marks. Similarly z'
is uniform by V. Thus even for fixed z,j the mean gain is
at least (1-2h) tau>=lambda. The uniform address comes from P.
This assertion is for a uniform parent A; no fixed-matrix
utility assumption has entered.

For the comparison fix a parent d0!=0,z,f of weight w as
in (83.1). Set d'=Q d0, f'=P f+B d0. Then d' is uniform
nonzero, and f' is a uniform weight-w set XOR iid rate-h
bits. They are independent. The two child inputs are z'
and z'+d', using the same released V. At fixed P,Q,B,marks
and f, A' is uniform subject to A' d'=f', because the
transformation is a bijection of affine fibers. The child
z' is uniform independent of this data. In particular we
can reconstruct the whole parent context given the child
comparison record without knowing which response was issued.

Here are explicit conditional sampling details. Draw Q
uniform subject to Q d0=d' by extending the two nonzero
vectors to bases and choosing the free image basis vectors
successively uniformly outside the previous span. Draw
a weight-w string l0 with masses proportional to

    h^wt(f'+l0) (1-h)^(M-wt(f'+l0)).

This just uses the overlap size i of its support with
that of f': multiply the weight for i by
binom(wt(f'),i) binom(M-wt(f'),w-i), then select the two
subsets uniformly. Draw P uniformly with P f=l0. At an
entry where f'+l0=1 the row is marked, with the corresponding
B row uniform of parity one against the **supplied** d0.
At zero it is marked with probability h/(1-h), in which
case use uniform parity zero, and otherwise B is zero.
Complete A=P^(-1)(A' Q+B), V=z'+Q z. This uses the
child record's common z', not its actual selected input.
It remains a valid conditional kernel even when applied
to a different marginal on f'. All probabilities are
explicit rational numbers, not computed from a test.

**Cost of the different law of f'.** It is o(1) in TV
from iid rate c, uniformly in (83.1). Both laws are
exchangeable. Mix the construction instead over
w'~Bin(M,r) to get exactly iid rate c. At weight w the
output count is the sum of independent Bin(w,1-h) and
Bin(M-w,h). On passing from w to w+1 change just one
summand. The common M-1 summands include at least
(M-1)/2 copies of the same Bernoulli parameter. The TV
of a unimodal integer law from its unit shift is its largest
atom by telescoping the two monotone parts. A binomial on
that many trials has largest atom O_c(M^(-1/2)), since
h tends to c in (0,1/2) (or apply Stirling at the mode).
Adding the remaining summands cannot increase TV. Thus
the cost at weight w is at most

    O_c(E|w-w'|/sqrt(M)) = O_c((n+1) sqrt(r)) = o(1).

Lift this bound through the conditional sampler on each
side. The gap at width D is therefore <=1/(16 C0)
eventually for every typical w. The o(1) was charged
**once before amplification**; adding it at the very top
would not give the needed negligible final gap.

## 4. A binary lift and its two directions

Work at any width d=D_i, i<l. For each of two shares and
each of m repetitions use independent public branches:
take a uniform row permutation P, an independent uniform
full-column-rank 4d by d matrix U, and a uniform M by 4d
matrix A' satisfying

    A' U = P A.                                                   (83.2)

Complete each row with fresh independent uniform bits on
a complementary basis. Prepare each child's public bank
on A' by the corresponding next-level recipe. All public
branches are reusable exactly as in Q80.

Take z_1 uniform, z_2=z+z_1. Use the same share z_i
at its m repetitions. At a repetition release a fresh
uniform 4d-bit V and invoke the child at

    z'=U z_i + V.

Correct its sign at P j by multiplying by (-1)^(A' V)_(P j).
Return the product of the two majority signs, one per share.
The correction is exact by (83.2) before child errors, and
any fixed Boolean operations on whole-product signs are
available at constant copy cost.

We give the concentration and conditional sampling arguments
explicitly. They use the projection method of
[Q54](counter-product.md), now **on a fiber**.

* On an ordinary uniform A, A' is iid uniform independent
  of U,P. The reverse operation given A' draws U,P freely
  and takes A=P^(-1) A'U. For two independent such reverse
  draws at the same A', the two projections of A' are
  independent uniform except for the rank exception that
  the two d-spaces meet nontrivially. Its probability is
  at most 2^(-2d+1): for a fixed nonzero vector the second
  space contains it with probability (2^d-1)/(2^(4d)-1).
  Even on a bad pair both marginals are uniform at fixed
  U's and P's. Consequently the reverse conditional
  expectation operator on centered functions has squared
  L2 norm at most 2^(-2d+1), by expanding its square and
  using Cauchy-Schwarz on the exception. Its transpose
  has the same norm. This argument also holds for fixed P.
* In the comparison fix a parent d0!=0,z,f of weight w
  in (83.1), leaving A uniform subject to A d0=f. One
  child **label** is (A',d',f') with d'=U d0, f'=P f.
  These last two are independent uniform nonzero and
  uniform weight w, respectively. A' is uniform subject
  to A'd'=f': at fixed U,P the unused columns are free,
  and A varies uniformly on its parent constraint. The
  reverse sampler given the label draws P uniformly with
  P f=f', U uniformly injective with U d0=d', then takes
  A=P^(-1) A'U. None of this requires two given projections
  to have a jointly supplied completion.
* Conditional on one such label's d',f', take two independent
  reverse draws at the same A'. In the quotient by the
  fixed line spanned by d', their image spaces are independent
  uniform (d-1)-spaces in dimension 4d-1. The probability
  they intersect nontrivially is at most

      (2^(d-1)-1)^2/(2^(4d-1)-1) <= 2^(-2d).

  Outside this event the two projected matrices are
  independent uniform **subject to the same parent condition**:
  extend d0 to a basis at each copy. Its first image is
  already fixed at both evaluations, and the remaining
  vectors are jointly independent modulo the common line.
  Hence their evaluated columns are independent uniform
  even at fixed U's,P's,d',f'. Marginals are uniform on the
  same fiber also on the exception. This proves the
  reverse squared-norm bound 2^(-2d) as above. For two
  independent forward branches given A, the centered
  conditional expectation between their labels is the
  composition of this operator and its transpose. Thus
  (54.1) holds with rho=2^(-2d), by L2 then L1. The
  parent d0,z,f were fixed, **not** the parent matrix.

### Accuracy

At a fixed parent address j and fixed share, the mean
corrected sign times the intended sign, conditional on
A,U,P,A', equals the mean signed correlation of the child
at (A',P j) with a fresh uniform child input. This holds
because V is fresh, and the child sees neither V nor U.
By the first norm estimate at each fixed P, and Jensen
over P, the variance over A of the conditional mean of a
fresh trial given A is at most 2^(-2d+1). The global mean
is at least lambda, initially from Section 3, then by the
induction below (use min(lambda,1/2) as explained below).

For precision take the per-level lower bound
lambda0=min(lambda,1/2). Except with probability at most
4 times 2^(-2d+1)/lambda0^2, this conditional mean is at
least lambda0/2. For either fixed share, repetitions are
independent given the parent A; the bank of each repetition
is fresh in this marginal. A majority errs with probability
at most exp(-m lambda0^2/8). Union over two shares gives
failure <1/8 for large n, since m lambda0^2>=256. This
proves gain >=3/4 at the parent, including at a fixed
address and input averaged over the ordinary parent A.
The argument integrates over sibling coins; no simultaneous
promise on all uses of a particular bank is asserted.

## 5. The comparison at an internal vertex

Still fix the parent d0,z,f as above. Compare input z
to z+d0, with observer given all of them and A. In the
proof let a be the parent mode, choose uniform bits b1,b2
subject to b1+b2=a, take x1 uniform, x2=z+x1, and give
share i the value x_i+b_i d0. This is exactly the honest
split. At each repetition name the *neutral* child input
z'=U x_i+V, drawing it independently uniform first, then
rebuilding V=z'+U x_i. The actual input is z'+b_i d'.
Thus even the V's are generated from the common data alone.
The only dependence on b_i is inside the child publications.

For each share let F_i(b) be its joint conditional law at
bit b, conditioning on the neutral data but leaving child
issuer coins fresh. The even-minus-odd parent difference is

    (F_1(0)-F_1(1)) tensor (F_2(0)-F_2(1)) / 2.

Telescope each difference over the m repetitions. In one
of the m^2 terms the two challenged records are the labels
above, independent uniform neutral z' values, child banks
and publications with the selected signs. Each channel
given its label and sign uses only that label and independent
coins. Put the parent data, lift choices, remaining sibling
records in their designated telescope modes and all other
public fields into the edge context of Q54. To simulate an
incident edge given one record, use the reverse sampler of
Section 4, then draw the other lift on the reconstructed A,
and draw all remaining data including x1 and recover V for
the supplied record. The supplied bank serves every outside
use of that child. No bit of the challenged pair is needed
to generate this context. Each estimation in Q54 gets fresh
independent incident data as required there.

Let b_next bound the next comparison at this weight at the
needed enlarged sizes, averaged over its uniform labels and
neutral input. By (54.2) and the difference-to-sign conversion,
including the factor 1/2 above, each Boolean term contributes
at most

    b_next^2 + 4 rho + 2/(Q+1) + 2/sqrt(Q),

for any integer proof budget Q>=1. Thus a sufficient bound
for the whole parent comparison, uniformly even at its fixed
d0,z,f, is

    b_parent <= C0 (b_next^2 + Q^(-1/2) + 2^(-2d)).                (83.3)

A direct coupling that flips just b2 and telescopes gives
also b_parent<=m b_next using the same single-record sampler.
Neither calculation multiplies by a reciprocal probability
of a particular weight or matrix. The uniformity over
parent d0,z,f follows because each can be hardwired into
the incident sampler; the challenged child label itself
has its full prescribed marginal.

## 6. Amplification, implementation and cost

Apply [Q55 Section 6](counter-recursion.md)'s schedule
to (83.3). For any desired exponent a>=1 take the deepest

    j0=ceil(log2((a+4)n))

layers, eventually no more than l. Count upwards from
the leaf. Put g_j=2^(-2^j)/(4 C0), including j=0, and
Q_j=ceil((4 C0/g_j)^2). Section 3 gives <=g_0 uniformly
over (83.1). If the child gap is <=g_(j-1), its squared
term times C0 is g_j/4; the estimation term is at most
g_j/4 and the rank term is smaller still for large n.
This gives <=g_j by induction. At j0 the gap is at most
N^(-(a+4)). Use the linear bound m b_next at the remaining
layers for an extra m^l=poly(n). Finally add the atypical
weight probability of Section 2. This gives negligible gap
in N. The algorithm contains no a or Q_j.

For bounded tapes use sequential basis extension, choosing
a uniform vector outside a span by indexing the nonzero
complementary coordinates and the free inside coordinates.
Permutations, prescribed supports, hypergeometric sums and
row marks use only finite rational choices with poly(N)
bit lengths. For a discrete draw on q choices round cumulative
masses with n^2+ceil(log2 q) bits; TV per common prefix
is <=2^(-n^2). If the public bank includes raw uniform
tapes also, reconstruct them conditional on the public
outcomes. For each indexed draw use a uniform position
in its corresponding rounding interval, with the same
precision rule. Use a fixed dummy for an empty interval;
the total mass of such outcomes is within the rounding
charge. This also works for the proof conditionals
and Q54 estimates (the latter use bounded integer counts).
Couple all ideal calls to these implementations up to the
first mismatch. Q54 requires at most a constant times
(Q+1)^3 (S+A(N)) gates in one descent from test size S
for some fixed polynomial A(N) covering auxiliary work.
This is by direct duplication of the original circuit,
not by raising S to another power. The sum of log2(Q_j+1)
is O_a(n), and there are O(log n) remaining levels with
constant overhead. Thus all reductions at each prescribed
decay exponent use only enlarged poly(N) sizes and the
total rounding charge stays poly(N) 2^(-n^2). Any resulting
slack in the initial constant comparison is absorbed in
g_0. There are also only (2m)^(l+1)=poly(n) actual nodes.

Bank data at each node, including each new matrix and
permutation, are common preprocessing of its parent matrix
and fresh public coins. Precompose the permitted lookup
tables with the permutations along the path, charging each
result at each use. A response correction at an address
needs the parity of <=D terms, with a choice between zero
and an addressed bit of a public column by the corresponding
released bit. No table of private dot products is stored.
The controlled involution parity conversion of
[Q80](quadratic-blocks.md) has linear cost in the terms.
Each fixed-size majority and the other Boolean operations
on whole products multiply the price per level by only
a constant depending on m. Consequently all alternatives
over all positions cost at most

    poly_m(n) (D + M^(1-gamma) 2^o(n)).

The result supplies the iid issuer of [the two-leg proof](review-q9-q11/plain-iid.md)
with any strict saving below min(gamma,1/5). Use its (P4)
and Q80 for the rest: the gain d=1/2 is for the marked
law with uniform Y, and not necessarily for every matrix.
Their pilot, all rows, physical handoff, separate ordinary
inputs, exact check, fixed length fallback and comparison
with both input descriptions and fresh calls are unchanged.

**First open step.** The single private string publisher
of Section 1. This is a fixed-tolerance intermediate
security proof obligation. No such general algorithm is
established here, and no new assumption is used in its
place.
