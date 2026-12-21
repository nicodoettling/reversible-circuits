# Q146. Finite questions and rare usable rows

21 December 2026. **Author proof of a constructive reduction.
The unrestricted discovery algorithm is missing.** [Contract](plan.md),
[Q145](bundle-hits.md), [Q117](compact-parity.md), [Q135](flat-vote.md),
[Q134](component-probes.md), [Q32](fixed-subcubes.md).

This is a deterministic table-only route. Instead of one large
random binary matrix use a question with O(n) bits in total,
including its geometry. A row is useful if a single-bit predictor
has noticeable correlation on questions about **that row**.
It suffices for an exponentially small fraction of rows to be
useful. Neither average inverse-polynomial correlation nor high
accuracy on the other rows is required. The price is near the
size of the useful part of a truth table, not a poly(n) circuit
bound. This is different from the one-shot large-alphabet
criterion of Q145. There is no reduction here from one
predictor to the other at the stated costs.

## 1. The finite target

Use N=2^n, any fixed polynomial size bound s on positive n-wire
NOT/CNOT/Toffoli words (distinct wires, rightmost gate first).
Let P be the given endpoint table. Independently for each of the
n bits f of either P or its inverse, do the following. Fix
rational 0<lambda<=1/4 and a positive integer c. Put

    r=floor(n/128),     J=2^r,      h=61r,       H=2^h,
    k=62r,              l=63r,      L=H/J,       rho=(n+1)^(-c),
    tau=2^(-floor((1-lambda)r)).

Read the statement for sufficiently large n. Identify J slots
with the field E of J elements in a fixed binary basis. Form
the **ambient** space B=E^129. Let pi be the binary projection
onto the first n bits (129r>=n eventually). A frame is

    F(w)=pi(b+C w),       w=(u,i) in E^61 x E,

where b is uniform in B, and C is a uniform ordered independent
62-frame in B. An independent frame here means linearly
independent over E. There is no restriction depending on pi;
a frame that loses rank after projection may be scored as all
bad. All of these choices together use O(n) bits. A full
uniform binary k-frame would not give this enumeration bound.
The word sizes here and below refer to the **original** n wires.

Identify i with its r-bit label. Let g=ceil(log2(n+2)),
p=ceil(r/g). Split its bits into consecutive chunks of at most
g bits. In a separate field K of q elements, q the least
power of two >=2^22 (n+1)^3 rho^(-4), assign distinct fixed
field labels to the strings of each chunk. Write I(i) for the
resulting p-tuple of field elements. On each row u define

    D_u(Z) = sum_i f(F(u,i)) product_{a=1}^p L_(a,i)(Z_a),

where L_(a,i) is the cardinal Lagrange polynomial for chunk a
of i on that chunk's labels. Its value is one at that chunk
and zero at the other labels. Thus D_u(I(i)) is the desired
bit, and total degree is <=R=p 2^g <= (n+1)^3 eventually.
Both fields may use the deterministic construction in Q115
Section 1. The question beyond F consists of Z in K^p and a
nonzero binary linear form v on K, uniform independently.
These too take O_c(n) bits.

**Sufficient task.** In bounded poly(N,s) work from the table
alone, provide a bit of an n-wire positive word of length <=L
for each F,Z,v. A constant bit is allowed. Write the bit on
input (u,z), |z|=n-h, as a_(F,Z,v)(u,z). A deterministic bank
is sought, with no restriction on how the responses at different
questions are coordinated. For fixed F and u set

    m(F,u)=E_(Z,v,z) (-1)^(a_(F,Z,v)(u,z) + v(D_u(Z))).

Call the row good for this bit if |m(F,u)|>=rho. Require

    Pr_(F,u)[good] >= tau.                                     (146.1)

This is required separately for each direction and each bit.
All scores, including the individual good-row flags, are
exactly decidable in poly(N,s) by enumeration. In particular
one can use different candidate banks for different bits and
search a polynomial-size family of banks by this score.
Selection and all ties must depend only on public parameters
and the table. The bank need not provide an independent
description of P. A response taken directly from one spelling
is not such a bank.

**Conclusion.** On passing tables a deterministic compiler
produces the identical complete word for every spelling at
eventual public length 2^floor((1-lambda/2^20)n), exact on
n wires in bounded poly(N,s) work. Thus comparison B has gap
zero for known equivalent spellings, including unequal lengths,
and any number of fresh calls. On a failed test there is a
verified fallback with no comparison claim.

## 2. Turning a row flag into an exact reader

For each frame and its bit, store the H good flags and signs
of m. We can print, as a conditional triple on local labels,
the value

    [good at u] AND f(F(u,i))

at cost (H+J(L+1)) 2^o(n). As in Q135 Section 5 the external
query may be any injective affine substitution into the full
(u,i,junk) address, with O(n) specified local bits as in Q32.
The reader works simultaneously for *all* settings of junk.
The proof never asks an n-wire word to erase bits of its input.

Here are details. In the trial use a single uniform anchor
Z0 in K^p and a uniform shift c0 of n-h bits. For each slot i
put I=I(i). Abstain if Z0=I. Otherwise use every nonzero t
and every nonzero v in the corresponding sets, querying the
fixed bank at

    Z=I+t(Z0-I),    v,      address (u,(i,junk) + c0).

The addition in the address is binary XOR. Reverse all these
bits on rows with m<0 by the stored sign. For fixed u,i,junk
on a good row, averaging the signed correctness over the
anchor, shift, t and form is |m|>=rho before dropping Z0=I:
for fixed t!=0 the map Z0 to Z is invertible. This statement
is per row, not conditioned on a favorable line or a respondent
succeeding elsewhere.

Use Q117 Sections 2-3 on the line with R replacing its r.
Normalize the direction V by its first nonzero coordinate
and write Z0=I+t_* V. Reindex the samples by t'=t t_*.
Conditional on the direction and shift the reindexed readings
are fixed independently of the uniform nonzero t_*: they
come from the bank at I+t' V. Neither the good flag nor the
stored sign depends on this anchor. At each t' keep all y in
K whose average signed agreement with the form readings is
>=rho/4. Orthogonality gives at most 32/rho^2 choices. With
W=floor(rho q/64), take a nonzero polynomial in T,Y of least
weighted degree (weights 1,R) through all pairs (t',y), using
fixed ties. The monomial count at W exceeds 32q/rho^2. The
calculation does not use t_* or D_u(Z0).

The genuine curve d(T)=D_u(I+T V) has degree <=R. On a line
with mean signed correctness >=rho/2 it hits more than W pairs,
so Y-d(T) divides the polynomial. It cannot divide twice,
since removing one copy would preserve all constraints at lower
weight. Now use the true row table D_u(Z0) at t_* to lift a
simple root and check it as in Q117. Failure or ambiguity gives
an abstention. When the curve is a factor, a wrong answer is
impossible and at most W values of t_* are derivative zeros.
Otherwise at most W values can pass the initial substitution
test on d. The mean condition occurs with probability >=rho/4
including the loss q^(-p) for degeneracy, by boundedness.
Thus for every (u,i,junk) on good rows the expectation of the
vote (+1 correct, -1 incorrect, 0 abstention) is >=rho/8.

This last uniform statement permits *deterministic* selection
of poly(n) trials **per frame**, independent of the actual
address at reading time. For clarity, start with all good
addresses at weight one. Take the anchor and shift maximizing
the weighted vote by full scans, so the normalized utility is
>=rho/8. For vote v use multiplier 1-(rho/32) v. After
ceil(2048(n+1)/rho^2) rounds every total vote is positive.
Indeed total weight is at most N exp(-T rho^2/256), and a
nonpositive total vote would leave a weight at least
exp(-T rho^2/1024) by log(1-x)>=-x-x^2 for |x|<=1/2.
All denominators have polynomial bit length. With no good
addresses return the zero reader.

For literal cost use Q117 Section 5: before interpolation,
multiplex the readings by the active slot and supply its public
line parameters. In the call itself the actual i stays live
even off the requested slot. Use Q134 on the full injective
address and balanced logic for the guards, then XOR across
slots. The common sign and each anchor's reference are tables
on u alone, used **after** the slot choice. Each costs poly(n) H.
The polynomial-size interpolation, rank tests, series lifting,
trial counting and final good flag have polylog(n) Boolean
depth above those inputs, by the explicit binary rank and lift
construction of Q117. This costs 2^o(n) duplication of each
input by the triple commutator rules. Thus the stated price
includes every copy even though the trial selection used all
N addresses. It is not necessary to certify a low probability
of a wrong vote on a bad row; the printed flag removes it.

## 3. Finite geometry for the exponentially small density

For one fixed bit let mu be its good probability. For uniform
ambient x and independent uniform 63-space S over E let p(x,S)
be the probability a uniformly parameterized affine 62-flat
through x with direction inside S is good on the row containing
x. Write a frame before projection as b+Cw. To parameterize
through x take w uniform and b=x-Cw. The frame and u marginal
are therefore the ones in (146.1). Equivalently first take a
uniform affine bijection of E^63 onto x+S, written with input
(t,u,i), then take the slice at the t of x. The offset is
determined by the address of x, the k-frame columns are
uniform in S, and the extra column is uniform among all
completions. This proves the equivalence even with the whole
ordered parameterization in a bank query.

The following version of Q135's variance bound uses only this
enumerable geometry:

    E_(x,S) (p(x,S)-mu)^2 <= 2 mu / J.                         (146.2)

First average over S. The row containing x is a uniform affine
E-line through x. Given the unpointed row, the distribution
of the frame and row index is the one obtained by choosing
a row at random and then a uniform point on it: every row has
exactly J points. The slot is not an argument of the good
flag. Thus average the flag first onto the unpointed line.
Point to line averaging has squared norm on centered functions
at most 1/J, by the two-step walk which stays with probability
1/J and otherwise goes uniformly to a different point. This
contributes at most mu/J.

For the conditional variance at x, first average the flag at
a fixed 62-direction through x over its parameterizations.
Averaging functions of j-spaces up to (j+1)-spaces has centered
squared norm <=1/J for 1<=j<129/2. To see it use Q135 Section 3
over E. Going up then down stays with probability
a=(J-1)/(J^(j+1)-1); going down then up stays with probability
b=(J-1)/(J^(129-j+1)-1). Both use the same uniform neighbor
of intersection dimension j-1 off the diagonal, by symmetry.
If lambda_j denotes the squared centered norm, equality of
the two nonzero singular spectra for an averaging operator
and its adjoint gives

    1-lambda_j >= ((1-a)/(1-b)) (1-lambda_(j-1)),  lambda_0=0.

The product of 1-a through j telescopes to
J^j (J-1)/(J^(j+1)-1)>1-1/J, and 1-b<=1. This bounds the
conditional contribution by another mu/J after averaging
over x, using that conditional means of zero-one flags have
second moment <=mu. This proves (146.2).

All this took place before projection. A random S fails to
project injectively with probability at most

    (J^63-1) (2^(129r-n)-1)/(J^129-1) <= 2^(1+63r-n)

by counting nonzero points. No incidence estimate conditional
on injectivity was used. For each direction of P choose a
**single** passing S for all n bits. By (146.2) the joint mean
fraction of ambient points with p<tau/2 for any bit is at most
8n/(J tau) <= 8n J^(-lambda). Consequently one injective S
has at most 16n J^(-lambda) such exceptional ambient points
as a fraction. Find it by enumeration. For each projected
coset of pi(S) choose the ambient coset above it with the fewest
exceptions. The projections there are bijective, and every
projected coset has the same number of lifts. Thus the bound
on the fraction survives, despite projection possibly having
a nontrivial kernel globally.

## 4. Cover, do not vote again

In each chosen lift and for each bit greedily choose affine
parameterizations of the whole coset by (t,u,i). For each t
use the frame with that fixed slice and its actual offset.
A nonexceptional point is in a good row with probability
>=tau/2 over parameterizations. Thus one parameterization
covers that fraction of any remaining nonexceptional set.
After ceil(4(n+1)/tau) choices none remain. Every test uses
the original finite bank and its true row flags. The family
of affine bijections here has size J^O(1) with an absolute,
potentially very large, exponent.

On projected points the coordinates (t,u,i) are invertible
affine binary coordinates in the chosen coset. Use Q135
Section 5 to complete the external chart query to an injection
with the same extra bits for all parameterizations. Indeed
l=63r<=floor((1/2-eta)n) at eta=lambda/2048, and the slot
bits reserved by Q32 exceed the three lost pins at the
endpoint sorts. For each choice and slice print the reader
of Section 2, conditioned on the live t being that slice.
Take the OR across choices and slices, using Q141 Section 3
to count the terms at a cost polynomial in n times their
total price. All nonzero outputs are correct; overlaps do
not matter. Every nonexceptional one is covered. For the
exceptions scan the true table and add precisely the missing
ones by local equality tests. The OR already has no false
positives, including on exceptional points, and the good
reader works for all settings of the extra bits.

Summing over 2^(n-l) cosets and J slices, per bit the price
including actual copies is at most

    2^o(n) [ 2^(n-k) tau^(-1) (H+J(L+1)) + N J^(-lambda) ]
                <= N J^(-lambda+o(1)).

Use Q32 with b0=floor(eta n/16) local bits, so routing and
repair cost at most poly(n) times N 2^(-b0/2) plus
2^(5b0+o(n)) N J^(-lambda). Both fit the claimed length
with slack. Verify all images, use the public maximum with
s(n)+6 for n>=2, padding identities of lengths two and five,
common finite enumeration before the fixed cutoffs, n=0
empty and the unavoidable parity convention at n=1. The
ambient coordinates, anchors and masks are **offline** data
and never additional initialized wires.

## 5. What changed

Q117-Q121 already give interpolation with a hidden reference
location. The point here is not a new interpolation algorithm.
Their inverse-polynomial *global* score is not required: the
bank need only correlate on a fraction J^(-1+lambda) of rows
up to rounding. Good flags and the reference values are
cheap relative to the total number of original points.
Q145 does not require coherent responses at different masks
on one row, but uses an exponentially long random mask;
here one can examine all questions, select every trial
deterministically and measure the exact success set.

The remaining task is actual discovery at price L=H/J.
For comparison a direct table of just the useful rows at
density tau already has tau H >= J^lambda L entries. Knowing
the input has a short spelling does not itself give a common
algorithm finding the bank. This result uses neither a
cryptographic assumption nor an algorithm for recovering
an input spelling.

## 6. Check

Base 146675c with the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_rare_rows.py

[Script](check_rare_rows.py), [raw counts](rare-rows-results.json).
On E=GF(4) in dimension four with a one-bit projection kernel,
the check enumerates 85 lines through zero, 357 two-spaces
and 85 three-spaces. Its flags depend on the two-space,
line direction and line offset; they are constant over the
parameterizations of that data. Across 21,760 point-space
pairs both contributions in (146.2) are positive and within
their separate bounds. All 64 injective three-spaces passed
the lifted-coset and greedy progress checks. That model
uses the middle dimension j=2, for which a=b in the norm
calculation; the same inequality applies there.

For the finite weighted votes one of 25 banks had not made
every total positive at a trial truncation of 64 steps.
The regression now checks for that event and continues
until all totals are positive or the proved bound is reached;
the last first success at or after 64 took 71 steps. There
are also 7,680 leading-exponent checks. These are not tests
of general discovery or of the borrowed circuit compiler.
The interpolation and lifting calculation is the existing
Q117 proof with R as degree bound; it was not reimplemented
in this test.
