# Q105. Average bit prediction instead of the full row of estimates

20 December 2026. **Author proof of a quantitative transfer.**
[Plan](plan.md), [Q104](row-compression.md), [odd multiplier](
binary-route/print-composition.md). Here the code only has to
predict one bit on a **random batch**, with a small average
advantage, and preserve the integer label. There is still no
security requirement on the code. The success fraction in
Q104 is spent once, not once per query, scale, or copy.

The main calculation is a public generation procedure. Mask
each column by adding an independent uniform vector. Mix copies
of every column and a zero column in one secret random order.
Ask for one code on that entire public batch, **without telling
the encoder the masks, the grouping, or the permutations**.
Conditional on everything the code can use, each group is
a uniform sublist. The exact integer label serves to remove
the known masks afterwards. The zero group supplies the
common phase reference. This use of a reference does not
require that the prediction errors on different columns be
independent.

## 1. Sufficient code task

Use [Q104](row-compression.md) with the same m, k, Q, J, c,
a, s, t0, l and eps. In particular m is polynomial in n,
a is the desired bit saving (1 is allowed), and b is a uniform
m-bit row. Reset the public table precision and length. Fix an
integer e>=4, sigma=n^(-e), and put

    D1=n^2,  H=product of all positive odd numbers <= D1,
    tmax=ceil(log2(16 H/eps)),   G=4096,
    K=ceil(2^36 n^2/sigma^2),
    L0=K [1+(tmax+1) J],
    P=least power of two >= 2^18 m D1/sigma.

H is odd, with log2 H=O(n^2 log n)=o(ell). The precision
P and the overhead L0/J are polynomial in n. The batch law
is **independent sampling**:

* Draw a fair binary m by k matrix A. For each of L0
  positions v independently sample a uniform k-column z_v
  modulo Q. Take y_v to be A z_v rounded componentwise
  to P as in Q103 with step Q/P. Draw independent uniform
  offsets d_v modulo P.
* The visible batch is A and all (y_v,d_v), in the given
  order. The compressor receives this batch and b, not z.
  It emits a code of m-a bits. The decoder uses just the
  batch, the code and a position to return one bit, and
  gives an integer k-label Z from batch and code. Use the
  bounded generation, price and access conventions of
  Q104 Section 1. Private input-dependent auxiliary data
  must be counted. In particular Z is **not free**.

Write p_v in {+1,-1} for the sign of the predicted bit
(0 is +1). Write e(t)=exp(2 pi i t) in formulas involving
a turn, and theta_v=(b y_v+d_v)/P modulo one. A sufficient
success criterion is

    Z=b A exactly over the integers, and
    max_{q odd, 1<=q<=D1} |L0^(-1) sum_v p_v e(-q theta_v)|
        >= sigma.                                               (105.1)

Require that its probability over the whole batch, row and
compressor coins be >=2^(-a)+2 n^(-c) eventually. Section 5
gives the more elementary **high-bit prediction** version:
e=4 suffices if, with this much probability and a little
slack, Z is exact and the fraction correct on the high bit
of b y_v+d_v modulo P is >=1/2+1/sqrt(n).
There is no other condition, including on the behavior when
this joint event does not hold.

## 2. Batching and uniform sublists

In each ordinary Q104 block independently, given its original
uniform k by J matrix x, make one group of K slots for every
(t,j), 0<=t<=tmax, 1<=j<=J, and one reference group *.
Define the slot base X_{tj}=2^t x_j and X_*=0, all modulo Q.
Draw independent uniform k-column masks r_v, one per slot;
write z_v=X_group+r_v. Shuffle slots uniformly and prepare
the visible batch from these z's with fresh roundings and d's.
Use the same batch for **all** I rows. Each row makes one
compressor call with independent coins. Neither the order map
nor any r, x or z enters the code algorithm, including its
public preprocessing. They can otherwise be used as specified
below in the actual scalar generation.

Even conditional on A and x, the shuffled z's are iid uniform
and independent of the order map. Given them, the visible
batch, b and the complete code procedure, each group in the
shuffled order is a uniform size-K sample of these positions,
without replacement. This also holds if the compressor reads
the whole ordered batch to decide just one answer. It is not
a claim after conditioning on the masks. The masks will be
used in the public readout, **after** this probability argument.

For one fixed row with the true Z, let

    C_q = L0^(-1) sum_v p_v e(-q(d_v/P+Z z_v/Q)).

On (105.1) some |C_q|>=sigma-2 pi D1 m/P, by the all-tape
rounding bound. For each group g the **calculable** average is

    B_qg = K^(-1) sum_{v in g} p_v e(-q(d_v/P+Z r_v/Q)).
                                                                    (105.2)

The corresponding average with z_v instead of r_v differs
from C_q by at most sigma/1024, simultaneously over all
g and q, except with probability negligible in N. To check:
for a fixed real coordinate in [-1,1] the exponential moment
of its sum without replacement is at most the corresponding
moment with replacement. Indeed average the products of K
distinct positive weights exp(t x_i). Replacing two weights
by their average cannot decrease this elementary symmetric
mean: terms containing both increase and those containing
one have unchanged sum. Repeated averaging of the largest
and smallest converges to the common mean. The centered
one-draw log moment is <=t^2/2 by its second derivative
(a tilted variance <=1) and its value and derivative at zero.
Thus a deviation sigma/2048 in either real coordinate has
two-sided probability <=2 exp(-K sigma^2/(2*2048^2)).
Union over coordinates and the poly(N) groups, frequencies,
rows and blocks. This costs exp(-Omega(n^2)) even after the
union. In particular

    |B_qg - C_q e(q Z X_g/Q)| <= sigma/1024                        (105.3)

simultaneously. The sign of the phase is positive since
r_v=z_v-X_g. A calculation of (105.2) needs Z and the
known masks, not the original b or a field value from a
hidden input.

## 3. From an unknown frequency to an ordinary answer

Approximate each B_qg by a complex dyadic within sigma/1024.
Select the q maximizing the magnitude of the computed
reference average, ties by the least index. On (105.1) and
(105.3) the selected reference modulus is at least sigma/2.
At each (t,j), take the grid turn h_t in {0,1/G,...,(G-1)/G}
minimizing the distance between the computed B_{q,tj} and the
computed B_{q,*} times e(h_t), using dyadic roots within
sigma/1024, ties by first index. Use total defaults at every
other input. With z=Z x_j/Q, we get

    dist(h_t - q 2^t z, Z_integers) < 1/100.                     (105.4)

Indeed the two computed averages agree after true rotation
up to 4 sigma/1024. The rotation error at the nearest grid
point is <=pi/G times the computed reference modulus; the
root approximation costs another sigma/1024 times that
modulus. By minimizing, then comparing again to the true
rotation, the distance between the two unit-circle points
is <=16/1024 + pi/G + 2 sigma/1024 < 4/100. Chord length
is >=4 times circular turn distance for distances <=1/2.
No division by a vanishing reference is performed.

Write h_t=q 2^t z+k_t+u_t with integers k_t and |u_t|<1/100.
Then nearestInteger(2 h_t-h_{t+1})=2 k_t-k_{t+1}. The
following normalized estimate can be computed without k_t,u_t:

    E_j = (H/q) [ h_tmax/2^tmax
          + sum_{t<tmax} nearestInteger(2 h_t-h_{t+1})/2^(t+1)
          ] mod 1.                                              (105.5)

The sum alone equals k_0-k_tmax/2^tmax. Adding the finest
grid reading divided by 2^tmax gives exactly
q z+k_0+u_tmax/2^tmax. In particular starting at the coarsest
reading and subtracting the sum would retain the wrong error.
The multiplier H/q is an integer for every selectable q. Thus
E_j is within eps/16 of H z on the circle. Different rows
and blocks may use different q, but their final H is common.
All displayed dyadic turns at this last step have denominators
dividing Q eventually (G 2^tmax divides Q). See also [the
odd-multiplier rule](binary-route/print-composition.md);
here a **single** frequency works at all scales of a row.

**Bounded arithmetic.** All needed d/P+Z r/Q angles are
dyadic with denominator Q. After multiplying by q, round
to a grid of power-of-two size >=2^16/sigma, costing
<=2 pi sigma/2^16 in chord length. Precompute this public
grid of roots with dyadic errors <=sigma/2^14. For example
start at the half turn and use the cosine half-angle rule
with positive square roots to generate a positive small-angle
root, obtaining its sine by the half-angle formula. Fixed
dyadic bisection gives each square root to any requested
absolute precision. With B' bits of fractional error in the
cosines after the first exact quarter turn, subsequent cosine
errors are at most the previous error plus 2^(-B'); sine
error is at most the square root of the input error plus
2^(-B'). Take e.g. B'=100 ceil(log2(2^18/sigma))^2.
Successive complex multiplications to fill the grid, rounding
to B' bits, then add at most a polynomial in the grid size
times that initial root error: iterate
err_{i+1}<=(1+err_root)err_i+err_root+2^(1-B').
This gives the stated precision eventually; the G-grid is
a subset. Use the least sufficient power-of-two grid. For
the average, integer sums and comparison of magnitudes can
use a common denominator K; for a dyadic rounded result
multiply by a public dyadic approximation to 1/K within
sigma/(2^14 K). This stays within the stated sigma/1024.
Fixed-precision products, minima by parallel pairwise
comparisons, and sums have depth O(log^2 n) above the code
and lookups. The order map can be stored in public column
tables with all associated y,d,r at that slot and its
original batch index. For a decoder that additionally uses
public preprocessing, lay out the query-indexed parts in
the same way, without revealing the permutation to the
code generation. Only a polynomial number of slot reads
per address is needed. No circuit is asked to implement
real arithmetic or to compute roots by sequential iteration.

## 4. Fallback, comparison and price

Use another rounding, with precision P0 the least power
of two >=4096 H t0 (s+1)(m+l), on the original A x in
each block including the counter. This direct table is not
part of the batch passed to the compressor. P0 divides Q
eventually. For a given row verify the integer label and
check (105.5) on every j against H times the direct b reading
divided by P0, with circular tolerance eps. Use the success
flag and the m-a bit code only when these checks pass. On
failure use the original b and these direct H-scaled readings.
The latter have error <=H m/P0<=eps/2 even at a rounding
boundary. For the counter the corresponding bound is H l/P0.
Thus on (105.1),(105.3) the verification passes for all
columns. The success probability is >=2^(-a)+n^(-c)
eventually without requiring the issuer to recognize either
event. Even on failures the actual estimated turn differs
from H times the desired one by at most 3 eps/2 on all
ordinary blocks and eps/2 on the counter.

Apply Q104 Section 2 to the verified codes, with all
independent data fixed as there, now including mask and
shuffle data. Two successful rows with the same code have
exactly the same **issued estimates**, including the choice
of q. The counter is formed with independent weights as
before, not passed to any code, mask selection or check.
The independent s blocks still give (104.5); the table
tails used in verifying are not outputs of successful rows.
All public rounding tables are permitted. At the final
read multiply the entire raw part by H, using

    H (M T_raw - R0 Araw - sum_j Z_j C_j) - sum_j Q E_j mod Q,     (105.6)

where j now indexes blocks and E_j denotes the corresponding
turn estimate, including fallback or counter. Since H is odd,
H Q/2=Q/2 modulo Q. The lift error is bounded on every tape by

    H (M B^2+r D p) + t0 (s+1) Q 3 eps/2 < Q/4.

No sampling failure is used in this deterministic conclusion.

The ordinary selector comparisons on supplied A apply as
in Q104. For the spelling change use (104.9) and the very
same shifts of S and x, with uniform masks and their order
unchanged. In (104.10) replace the rounded-table charge
by the following upper bound, using W of that section:

    (s m+l) J P0 W/Q + s m L0 P 2^tmax W/Q.                      (105.7)

The first term includes all direct tables, the second all
masked tables. Use fresh rounding for each use, not a rescaling
of old rounded data. No unrounded query x or z appears in
the actual printed output apart from x's prescribed use
in C. In particular **do not** give the masks together with
the unrounded z's, or compute a verification statistic on
unrounded x. The order map, masks and offsets are independent
of these translations. All scanner answers, code checks and
the successful or fallback messages are computed anew from
the rounded data. The charge is negligible in N since
log2 H and tmax are O(n^2 log n). The signed-mean and
whole-bank proof now applies verbatim, not a separate
comparison for every shifted query.

For bounded fair tapes approximate a uniform permutation
by sorting independent n^3-bit keys with deterministic ties.
Conditional on no tie it is uniform and the tie probability
is <=L0^2 2^(-n^3) per block. This negligible cost affects
the success estimate only, and the algorithm can use the
same keys in every proof coupling. All readout prices are
(I+J)2^o(n), hence length 2^(h/2+o(n)) as in Q104. Generation,
shuffling and all-address verification use poly(N) bounded
work. The entire result remains conditional on constructing
the **code**, not on the security of an oracle for it.

## 5. A plain high-bit criterion

Take e=4. Suppose the exact Z and fraction >=1/2+1/sqrt(n)
correct signs for the high bit on the visible batch occur
with probability >=2^(-a)+3 n^(-c). There is no assumption
of independent correctness across positions. This suffices
for (105.1).

Indeed let f on the P residues be +1 below P/2 and -1 above
or at it. Its Fourier coefficient at l is
P^(-1) sum_y f(y)e(-l y/P). The zero and even terms vanish;
for odd centered l their magnitudes are <=1/|l| by the
geometric series and |1-e(l/P)|>=4 |l|/P. With f0 the sum
of modes |l|<=D1, the mean square of f-f0 under a uniform
residue is <=2/D1 by orthogonality and the integral bound.
The uniform offsets ensure the true residues b y_v+d_v
are iid uniform conditional on A,b and the rounded y's.
Their empirical mean squared residual is <=1/n except with
negligible probability in N: the squared residuals are
bounded by (1+2 D1)^2, and the same exponential-moment
bound as in Section 2 applies to this exponentially long
independent list. This conclusion concerns all predictions
simultaneously, not a fresh test on a held-out position.

On the specified success event outside this exception, the
empirical signed correlation with f is >=2/sqrt(n), so that
with f0 it is >=1/sqrt(n) by Cauchy-Schwarz. The triangle
inequality, using <=2 D1 terms of magnitude <=1 and conjugacy
of the positive and negative modes for real p_v, implies
(105.1), since 1/(2 D1 sqrt(n))>=sigma eventually.

**Remaining step.** The average prediction requirement,
rate and small decoder must still be attained together by
an actual construction. Merely printing the answers to
the batch or retaining all the row bits does not meet the
bit budget. This is a sufficient task for unrestricted
inputs; it is not a new primitive assumption or completion
of comparison B.
