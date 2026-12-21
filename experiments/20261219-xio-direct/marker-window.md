# Q219. One exact local angle and a longer-window certificate

21 December, 146675c with direct drafts. [Q217](marker-bath.md),
[spatial certificate](discovery-resume/spatial-issuer.md) (A2)-(A5),
[Q218](rewrite-balls.md). **Author result on the pair kernel.**
The short certificate fails already for a reachable configuration.
A separate longer-window sufficient test works even at equality in
its threshold. No assertion that this test passes in general.

Use the Q217 line, n>=12, N=2^n, exact uniform same-product
pair resampling on the positive alphabet of that note. Products
act rightmost first. Use the same fixed T=(0 1)(3 4) on the
low three bits, and use X_0 for the low bit of weight one.
A gate acts on all points at once; a slot bearing a double swap
acts on only four points. Statistically comparing the resulting
lines from every required pair at polynomial time would suffice
as in Q217; comparison B does not require the stationary law.

## 1. A three-slot component with 23 words

Let g toggle the high wire of weight 8 controlled by X_0's bit.
Let A be the marker at the all-zero prefix of length n-4
(two rows, 0 and 1). Let H mark the parent and B the other
two-row child, so H B=B H=A. Fix product g A. For each of the
six ways of splitting the four disjoint swaps in A between two
ordered double swaps X,Y write X'=g X g, Y'=g Y g. All swaps
of A cross the two values of the low bit of weight one.
Thus all the conjugated swaps change a high bit.

The full local pair component containing (g,A,I) consists of

    (g,X,Y),  (X',g,Y),  (X',Y',g)        for the six splits;
    (g,H,B),  (g,B,H);
    (g,I,A),  (g,A,I),  (I,g,A).

Here are details justifying closure, not just reachability.
The used adjacent products have the following factorizations:

* g A has just (g,A). For g X the choices are (g,X),(X',g);
  likewise for Y. For g itself use (g,I),(I,g). Indeed the
  high bit changes on N/2 points in these targets. Without
  a high-target gate there can be at most eight such points.
  With two ordinary gates, a nonzero disagreement with g
  has size >=N/8 by Q218, excluding the perturbed cases.
  Two ordinary nonidentity gates cannot give g: for equal
  targets their positive monomials cancel on all ones; for
  distinct targets both have an effect on some inputs.
  In a product of one high gate with a double swap, that
  gate agrees with g off <=12 points and hence is g. In
  a product with a prefix marker the high target and the
  low action force the marker first if matching g A in
  execution order: an output-side marker would require
  g A g to be row preserving once the gate is identified.
  More explicitly, on the output side the high increment
  is that of the gate alone, forcing g, and on the input
  side cancel the forced low action A. A larger marker
  cannot account for only four low changes. The same
  reasoning applies to g H and g B, with <=16 low
  changes instead of eight.
* The factorizations of A are the six splits, the two
  parent pairs and the two placements of a blank. For two
  double swaps all eight moved points must be disjoint.
  For two prefix markers the symmetric difference of their
  row sets must be exactly the specified two rows. A single
  larger marker and one double swap cannot do this: after
  multiplying by the marker the required row difference
  would have size one, possible here only for a one-row
  child (already a double swap). An elementary gate cannot
  account for a subset of full marker rows as it has one
  target, and one combined with a double swap would still
  move >=N/4-4 points. Two ordinary gates cannot change
  all three low directions.
* For g A g there are just the six conjugated splits. All
  eight moved points change the high part. Without a high
  gate and with at most one double swap, at most four can.
  A high gate with a row-preserving marker changes at
  least N/4 high parts; with a double swap at least N/4-4.
  A product of two gates cannot have support eight.

All the stated pairs can be refreshed and reach precisely
the displayed component. It occurs in a Q217 line starting
with W=g g, an allowed identity spelling. Split the leftmost
branch down to A, leaving the adjacent g and sliding a blank
to the other side of A. Thus the local example is relevant
even if one checks only neighborhoods arising from some
permitted starts.

## 2. Exact overlap of the two projections

Allow a weight w>0 per blank, all other weights one, on the
local component. Given the first (or last) letter the other
two resample over the whole incident set with proportional
mass. The bipartite graph of first and last letters has two
hubs g, six paths of length three joining them, one path
of length two out of the first hub, and three additional
edges incident to that hub. Give the six X' the same color
and keep g and I as two more first-letter colors. The
first-to-last-to-first transition on these colors has matrix

    [ (5+3w/2)/(8+2w)   3/(8+2w)  (w/2)/(8+2w) ]
    [ 1/4               3/4       0             ]
    [ 1/2               0         1/2           ].

The sum-zero contrasts of the six X' have eigenvalue 1/4:
they are averaged away at the common last g and otherwise
return privately with half probability. The displayed matrix
has eigenvalue one. Its other two eigenvalues have sum
s=(7+2w)/(8+2w) and product 3/16. Thus the squared largest
nontrivial singular value of the pair projections is

    r^2=(s+sqrt(s^2-3/4))/2.
    At w=1: r^2=(9+sqrt(6))/20 > 1/2.

Here s>7/8 for every w>0, so r^2>1/2 throughout, increasing
with w. In particular favoring blanks does not give the
one-half *singular value* required for the uniform spatial
certificate. More precisely, every triple in the full product
test sees this example. In the tridiagonal matrix (A3) an
all-ones vector gives a negative form already for four or
more cuts if all r_h>1/sqrt(2). This rejects that sufficient
test, **not** polynomial mixing.

Write D_i=I-P_i for the complement of the pair projection.
On this triple the bottom positive eigenvalue of a D_1+b D_2
for a,b>0 is

    (a+b-sqrt((a-b)^2+4ab r^2))/2,

by restricting to the two-dimensional singular planes as
in (A2); unmatched directions have eigenvalue at least
min(a,b). Equivalently for a,b>1 the threshold one is met
iff r^2<=(1-1/a)(1-1/b). This fails at (3,4) and passes at
(4,6) for uniform weights. At (4,6) it passes precisely for
w<=8/3, since the threshold is 5/8. This last assertion is
only for the displayed component.

## 3. A critical open-line window criterion

Let there be L pair positions, and any orthogonal projections
D_i, commuting at separations >=2. Put H0=sum_i D_i.
Choose a fixed integer b>=2 and form windows

    c_j=j(b+1-j) on 1<=j<=b, zero elsewhere,
    W_s=sum_(i=1)^L c_(i-s) D_i,      1-b<=s<=L-1.

Include the **truncated** windows at both ends. Put
a=sum_j c_j c_(j+1) and R=4 a (L+b)^2. We prove

    if W_s^2 >= W_s for all s, then
    H0^2 >= H0 / (2(R+1)).                                    (219.1)

The comparison remains polynomial at equality in the test.
In fact W_s^2 >= (1-eta) W_s suffices, with right-hand
constant at least 1/(4(R+1)) whenever
eta R sum_j c_j <= a/4.

**Proof.** Write z_i=i-(L+1)/2, y_j=j-(b+1)/2 and define

    p_s=R-(s+(b+1)/2-(L+1)/2)^2,
    V=sum_j c_j c_(j+1) (y_j+1/2)^2,
    u_i=a(R-z_i^2+1/4)-V,        H_u=sum_i u_i D_i.

All p_s are positive and 0<u_i<=a(R+1). In the square
sum with weights p_s, the coefficient of an adjacent
anticommutator is

    sum_s p_s c_(i-s) c_(i+1-s) = (u_i+u_(i+1))/2.

Indeed average the square centered between i and i+1,
using symmetry in j. At distance k>=2 the corresponding
coefficient is at most R sum_j c_j c_(j+k) <= R(a-1).
The autocorrelations are decreasing through the support:
write c as a sum of indicators of nested centered intervals,
whose pairwise overlap decreases weakly with shift; the
full-length interval paired with itself decreases strictly
from 1 to 2. Use integrality and zero past the support.
Each u_i >= a(R-(L+b)^2)>R(a-1), so these terms may be
increased to (u_i+u_(i+k))/2, since disjoint products of
commuting projections are positive.

Finally c_j-1=(c_(j-1)+c_(j+1))/2 on its support. Hence

    sum_s p_s c_(i-s)(c_(i-s)-1)
       = a(R-z_i^2)-V-a/4 = u_i-a/2.

Here the average of y_j^2 and y_(j+1)^2 is
(y_j+1/2)^2+1/4. The end truncations are why the whole
coefficient identity holds at *every* i. Combining terms,

    0 <= sum_s p_s (W_s^2-W_s)
       <= (H_u H0+H0 H_u)/2 - (a/2) H0.

For an eigenvector of H0 of eigenvalue lambda>0, the
expectation of the anticommutator divided by two is lambda
times that of H_u, at most lambda a(R+1) times that of H0.
This proves (219.1). For the relaxed test add
eta sum_s p_s W_s <= eta R (sum_j c_j) H0, giving the
second assertion. No cyclic boundary or translational
invariance has been used.

## 4. Implication and remaining test

For the Q217 line, the gap under (219.1) would be at least
1/(2 L(R+1)) on every nonsingleton component. This is
sufficient by Q217 Section 5 with polynomial overhead in N.
Each fixed-b test is a matrix on at most |alphabet|^(b+1)
local words. One may check the quadratic form directly with
rational elimination; there is no need to identify the
global component. Passing some finite n would not establish
the asymptotic statement. A verified sufficient test at each
n is not a new cryptographic assumption.

For b=2 the interior weights are (2,2). For b=3 the open
boundary presents (3,4) and its reverse. Both window sizes
therefore fail for this certificate on the uniform alphabet.
At b=4 the boundary includes (4,6), for which this particular
example no longer rejects the test. The tests on all other
components and the longer windows, including (4,6,6,4),
remain unproved. This paper calculation concerns the
original pair chain, not the enlarged full-triple chain
of Q218. A block bath restricted to the component of
pair moves is a different update again.

## 5. Reproduction

On 146675c plus direct drafts, Python 3.14.4, no dependencies
or randomness, run from the project root:

    python3 -B experiments/20261219-xio-direct/check_marker_window.py

[Output](marker-window-results.json). Breadth or depth first
closure from (g,A,I) gives exactly 23 words, eight first
letters and eleven last letters at n=6,7,8,9. The script
checks the compressed matrix with exact fractions, and the
parabolic identities and comparison of coefficients for
520 pairs L=2,...,41 and b=2,...,14. These checks are
separate from the general proofs. They do not measure
cryptographic security or global convergence.
