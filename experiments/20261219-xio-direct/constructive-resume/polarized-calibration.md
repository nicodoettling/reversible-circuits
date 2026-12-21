# Statistical calibration of the polarized common-probe vote

Role 2, 21 December 2026 on 146675c with shared drafts.
[Q161 audit](weak-pool-audit.md), [polarization](
polarized-publisher.md) Sections 3-5, [Q160](../fair-tiles.md).
**Unconditional utility calculation for a particular positive
construction.** Not a bound on general calibrated algorithms.
No ordinary premise, private-data inference or security testing.
The full B objective is open.

There are two distinct options. For (5) of the polarized note
the unflipped signal is already >=1-2d/k by (7). The missing
quantity is the literal comparison, not the sign. For the
common linear probes of (10) one can go further: make both
tracks fair from the start. Only common Y is needed by the
calibration, so this version has **identical** literal laws.
Here there is an exact way to treat orientation and compute
how much the best absolute-sign calibration buys. It does
not give a large enough signal for Q161.

## 1. Two orientations, no latent input

Let S be the public span in (2) **without U**, including D,
with fair public dictionaries sampled independently of X0,X1,
z,U given D. More generally any such simultaneous public
linear reader span of dimension <=u works with this analysis.
Use a fixed linear projection P onto S, for instance the
independent-column and independent-row evaluation/extension
in the polarization note. Thus P is fixed before U, and
P D=D. Compute two candidate readers

    V_b=P(Y+b U)+b U,       b=0,1.                              (C1)

At generation use the actual common Y computed from the
available input products. Both candidates use the short
forward linear extension on the supplied probe bits; U
is one common control. Choose either parity and either
global sign by their agreement with Y, using fixed ties.
This choice only needs comparisons of candidate readings
with the intended output, never a private tape from a
table. All issued data, choices and controls have the same
law given both full X's, D,U,z. In fact one may couple all
public coins literally. Extending an already selected basis
by U with one additional pivot also gives a member of this
list: the residual direction is (I+P)U, with multiplier
zero or one. If it vanishes the two candidates coincide.

Put J0=I+P (I here means identity). As an **unordered pair**
the error tables of (C1) are exactly

    { J0 F(X0), J0 F(X1) }.                                    (C2)

Indeed J0 D=0, Y differs from F(X0) by a column combination
of D and possibly U, and J0 U=J0(F(X0)+F(X1)). Neither side
of that unordered identity needs to be identified. This step
is why we can use the iid law below despite U depending on
both inputs. Merely treating all of H as independent would
not work.

## 2. Exact moments on the full law

Let m=M/W^2, l=T R2 and l'=2T h0. For a fixed binary
linear form a on the table let r_t be its binary matrix
rank on tile t after arranging its coefficients on that grid.
On **fresh forward uniform inputs** X, independence gives

    phi(a) = E (-1)^(a F(X))
           = product_{t=1}^m
               2^(-l r_t) ((1+2^(-r_t))/2)^l'.                (C3)

For one always-on term x y^tr the inner expectation over x
is 1 when the fixed coefficient matrix times y vanishes,
zero otherwise. The probability is 2^(-r_t) by uniformity.
A fresh fair switch averages that number with one. Thus
phi(0)=1 and 0<=phi(a)<=2^(-l) for every nonzero a, even
a form involving just one cell. This uses exactly (160.5),
not random independent table bits.

Write j_i for row i of J0. For Z=M^(-1) sum_i
(-1)^(j_i F(X)), the first and second moments given P,D
are the averages of phi(j_i) and phi(j_i+j_j) respectively.
If u0=rank P then J0 has rank M-u0. There are at least
M-u0 distinct rows unless u0=M, hence at most
M+u0(u0+1) ordered equal pairs (put all excess multiplicity
in one class). For the coordinate-probe extension the u0
pivot rows of J0 are zero. Consequently the expected best
calibrated sign of (C1), given that extension, lies between

    u0/M   and   sqrt(2 [1/M + u0(u0+1)/M^2 + 2^(-l)]).        (C4)

The lower bound uses the unflipped mean of one member of
(C2). The upper bound uses max(|Z0|,|Z1|)^2<=Z0^2+Z1^2.
The pivot contribution is a genuine positive signal but it
is proportional to the fraction of independently provided
coordinates. This is an accuracy statement only.

## 3. Allowing a private polynomial-size choice of probe layouts

The same scale persists for an arbitrary list of N^O(1)
such choices fixed given D and independent coins *before*
the two X's. For each layout take M-u0 linearly independent
rows of J0. In the 2s-th moment of the signed sum on these
rows every tuple with any odd multiplicity has a nonzero
form and contributes <=2^(-l). Tuples with all multiplicities
even have a pairing; there are at most (2s)^s M^s of them.
Dividing by M^(2s), the moment is <=(2s/M)^s+2^(-l).
The remaining u0 rows cost at most u0/M deterministically.
For a list of size h' combine (C2) with the sum of those
moments and take s=n. The expected maximum absolute sign
is at most

    u/M + (2h')^(1/(2n)) [sqrt(2n/M)+2^(-l/(2n))].            (C5)

At u<=poly(n) M/sqrt(T) this is o(T^(-1/4096)). In particular
the very short polarization span with both tracks fair and
the above calibration does not meet the rate. The estimate
does **not** address adaptive nonlinear layouts using U,
additional structure tied to private generation, a selection
from exponentially many correlated choices, or the sparse
paired shift problem in (8).

## 4. A higher signal from many cheap local signs

Here is a positive baseline independent of (C1). One can
also apply it to a fixed common reader's residual. Split M
into binary intervals of length s=2^ceil(v/2), choose one
fresh iid sign table per group shared across slots, and
calibrate a separate flip bit per interval at each slot
by agreement with its common Y. Emit the selected flips
and use one group control and M/s prefix tests. These fit
Q161. At every fixed Y, averaging the fair signs, the mean
correlation is E|Z_s|/s where Z_s is a sum of s independent
fair signs. Its second and fourth moments are s and
3s^2-2s. Interpolation gives

    1/sqrt(3s) <= E|Z_s|/s <= 1/sqrt(s).

The selection now ranges over exponentially many sign
patterns and actually improves the linear-probe scale.
The public sign table is refreshed per vote and available
to all peers. Its literal comparison remains exact. But
the resulting Theta(T^(-1/4)) is still too small. This is
why I would not rely on sign calibration alone to close
the polarization gap. The real open step is retaining
substantial signal **and** the joint comparison. No claim
is made about the strength of any primitive.
