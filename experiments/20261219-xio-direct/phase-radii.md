# Q176. Optimize the geometric cost of a folded diagram

21 December 2026 on 146675c with the direct drafts.
[Q175](log-price.md), [Q174](zero-fold.md), [cyclic
zero checkpoint](discovery-resume/cyclic-zero-checkpoint.md),
[slot paths](discovery-resume/path-slots.md), [contract](plan.md).
**Unconditional optimization and a decision test for one
family. No theorem that a good family always exists.**
The following proof of convexity and bounded running time
is included to specify precisely what can be optimized in
the search. No coefficient enumeration is needed.

## 1. Trial family

Use Q175 at one reached non-exit state with M=||A||^2>1/4
in counting measure. Let r>=1 and for each whole word w
consider the finite Laurent polynomial

    Y_w(Z) = sum_v C_(w,v) Z^v,      v in Z^r, ||v||_1<=p.

Here Z is a vector of r nonzero complex parameters. The
family is given implicitly by products of letter matrices
in a Q171 admissible order, of width at most the permanent
D. For example each site entry may be an explicit sum
of monomials of bounded total absolute degree; use the
sum of the site bounds as p. All these bounds are polynomial
in N,s with fixed exponents. A polynomial menu and fixed
polynomial-bit coefficient and dimension caps are required
before a new trial. All input data are from the table and
the search, not a designated genuine word.

Use independent uniform angles, Z_j=exp(x_j+i phi_j), with
x in [-L,L]^r, L>=1 polynomial integer. Suppose the ideal
change has the clipped witness-log guarantee for **every**
such x. Here is a sufficient certificate. On each genuine
word the expansion has constant coefficient A(w) and
all other nonzero exponents have strictly positive dot
product with some integer vector g(w). The vector may
depend on the word and is used only in the proof. Rotate
the Z_j by exp(i t g_j) with a single uniform angle t.
The absolute radii are immaterial and the joint phase
law is unchanged. The resulting polynomial in exp(i t)
has constant A(w), so the circle log inequality applies.

For a concrete family use a public directed graph on r
vertices. The original matrix is the constant site term.
Each additional matrix term at that site is enabled by
the local symbol and marked by Z_destination/Z_source.
It may have arbitrary entries, including fixed signs.
Require the graph of **all** enabled edges to be acyclic
on each genuine word. Then topological numbers supply
g(w), even for a graph reusing the same variables at
many sites. The proof does not need to find a single
order that works for different histories.

For example, for all but the last site use the edges
of the actual running permutation from layer t-1 to t
on N states. At the final site with local permutation
Q, allow an edge from b to an initial state a precisely
when P^(-1)(Q(b))<a. On a genuine word, one full
traversal from x can therefore return only to a>x.
All edges go to the next layer modulo the length, so
a cycle is impossible. The reverse order works separately.
This is the cyclic-zero construction of the role note.
The test for Q175 needs only a single contraction for
each draw, not the distribution of all combinations
of repeated vertex variables.

## 2. Convexity, with the same lower clipping

For the fixed state define the ideal objective

    F(x) = E_phi log max(2^(-c), ||Y(exp(x+i phi))||^2/M).

It is convex on real r-space and W-Lipschitz in Euclidean
distance for W=max(1,2p). Here is a direct proof. First
replace the integrand by

    (1/s) log [ 2^(-c s) + (||Y||^2/M)^s ]

for an integer s>=1, a uniform change <=log(2)/s. For
any real direction a, along x+u a with u complex the
expression inside the logarithm is a sum of squares of
absolute values of analytic functions: take the constant
and the products of s components of Y with the indicated
normalization. This is only a proof identity. No tuple
of s words is enumerated by the algorithm. The Laplacian
of log ||G(u)||^2 for this analytic vector G is

    4 (||G||^2 ||G'||^2 - |<G,G'>|^2) / ||G||^4 >= 0.

The constant term prevents division by zero. Integrate
over the angles. On any compact subset the smooth
derivatives are bounded, so the averaged Laplacian is
nonnegative. The average is independent of Im(u) by
translation of the angles. Its second derivative in
Re(u) is therefore nonnegative. Let s increase to prove
convexity of F on every real line.

On the line in a unit direction, the absolute value of
each monomial grows by at most exp(p |u|) for real u.
The sum-of-absolute-coefficients bound therefore gives
F(x+u a)<=C_x+2p|u| with C_x finite, even if Y vanishes
identically. Convexity bounds each secant slope from
above and below by the two asymptotic slopes, hence by
2p in absolute value. No quantitative separation from
a zero of a component or of the whole product is used.

## 3. Finding a nearly optimal point and pricing failure

Let 0<delta<=1 be inverse polynomial. The following
bounded polynomial algorithm approximates min F on the
box to additive delta with error probability at most
2^(-n^2) divided by a prescribed polynomial outer cap.
Set

    B0=2rL,      sigma=delta/(64 W r),
    h=delta/(8(W+1)^2),
    J0=ceil(4 B0^2/(h delta))+1.

Use the smoothed function F0(x) equal to the average
of F on x+[-sigma,sigma]^r. It is convex and differs
from F by at most delta/64. Its gradient exists with
coordinate j equal to the difference of the mean
values on the positive and negative j faces divided
by 2 sigma, by integrating in the j coordinate first.
Its norm is <=W by the same Lipschitz bound. All face
queries are within [-L-1,L+1]^r.

Start at zero. At each x_i estimate the face means
to sigma delta/(64 B0 r); call the resulting gradient
g_i. Also estimate F(x_i) by v_i to delta/16. On
simultaneous accuracy ||g_i-grad F0(x_i)||<=delta/(64 B0).
Project x_i-h g_i coordinatewise to the box, then round
to a dyadic point in the box within h delta/(32 B0)
in Euclidean norm. For all y in the box, convexity and
the diameter bound give

    F(y) >= v_i + g_i dot (y-x_i) - delta/8.                    (176.1)

Indeed the two smoothing errors, the value error and
the gradient error total at most 7 delta/64. By the
squared distance identity and clipping before rounding,

    mean_i g_i dot (x_i-y)
       <= B0^2/(2 h J0) + h (W+1)^2/2 + delta/32
       <= delta/4.

The rounding contribution uses that both rounded and
unrounded points lie in the box, so squared distance
increases by at most twice its diameter times the
displacement. In particular with bar denoting the mean
over the J0 iterates, report

    lower = mean_i (v_i-g_i dot x_i) - L ||bar g||_1 - delta/8,
    upper = min_i v_i + delta/16.                             (176.2)

On the stated accuracy event these bracket the optimum.
The first follows by averaging (176.1) and minimizing a
linear function on the box. For the width take in the
regret bound a y minimizing bar g dot y. Then
lower >= mean v_i - 3 delta/8, so upper-lower<delta.
The best observed iterate is a feasible candidate with
that upper bound. This is a statistical price certificate
for the prescribed box and coefficient family only.

## 4. Precision, costs and use with Q175

There are polynomially many face and value estimates.
A coefficient bound from the actual representation is
enough; do not assume one can enumerate the Laurent
polynomial on words. For example, bound the absolute
sum of coefficients of each site entry by the number
of terms times the largest absolute coefficient, take
the maximum per site and multiply over sites, paying
D per interior contraction. Include exp((L+1)p) and
2^B for the counting norm. The resulting norm bound
has polynomial logarithm on the enlarged box. Use a
public bound 2^b after normalization by sqrt(M), with b
chosen from the fixed pre-step parameter bounds as in
Q175. Its Lipschitz bound in angles is at most p times
the same absolute-sum bound by differentiation; the
same holds for log radii. The scalar function

    a -> log max(2^(-c),a^2),       a>=0

is 2^(1+c/2)-Lipschitz. Thus a polynomial number of
fractional bits suffices to approximate every integrand
to any of the prescribed inverse-polynomial tolerances.
Sample box faces by fair-bit prefixes of independent
uniform coordinates. Approximate exp of arguments
bounded by a polynomial via argument reduction to
[-1,1], Taylor series and repeated squaring with
polynomial guard precision. For negative powers use
negated exponents and phases, not division by a
rounded small complex entry. Use Q170's angle
calculation and Q175's mass and log evaluation.
A telescoping bound on factors as in Q172 allows
rounding the sites even when the exact mass is zero.

For definiteness let a0 be a required face or value
tolerance and let K0>=1 bound the absolute integrand
by the preceding estimates. Make each sampled value
within a0/4 of its coupled ideal value. In a group of
ceil(64 K0^2/a0^2) draws the ideal mean is within
a0/2 except with probability <=1/16. The median of
an odd g>=n^2+ceil(log2(total query cap))+2 groups
suffices by the same union argument as Q175. Charge
the first discrepancy against an ideal accurate
rule, not the distribution conditioned on future
accuracy.

To use the result one may optimize to delta=gamma/4
and pass a candidate through Q175's fresh diagnostic
procedure. Require that pointwise the implementation
and reset differ from the ideal normalized output in
counting norm by at most gamma 2^(-c/2)/8 in addition
to the witness-log tolerance. Its price discrepancy
is then <=gamma/4. The extra precision has polynomial
bit cost. If the ideal optimum is <=-3 gamma, an
accurately optimized candidate has implementation
mean <=-2 gamma, so it qualifies on accurate
diagnostics. As in Q175 the actual change uses
independent output coins.

The first gap is to choose a legal graph, order and
site terms with sufficiently negative optimum at
every failed price exit. This method optimizes the
real vertex weights for one such proposal. It does
not choose the site matrices optimally, compress the
truth table by itself or establish the unrestricted
B comparison.

## 5. Finite checks and scope of the graph condition

For the specific graph in Section 1 acyclicity actually
characterizes the genuine words. As in [cyclic zero](
discovery-resume/cyclic-zero.md) Section 2, if P^(-1) Q_w
differs from identity it strictly decreases at some x by
preservation of the sum of ranks. Following x through
one traversal then closes back to x. An enabled cycle
does not by itself imply a negative price.

[Check](check_phase_radii.py), [output](phase-radii-results.json).
All triples of permutations and all prescribed endpoints
on two and three symbols gave 224 genuine acyclic graphs
and 1,088 other graphs, each cyclic. On the analytic
profile log(exp(2x)+3 exp(-2x)) on [-1,1], delta=1/2,
4,609 steps with face values computed directly and dyadic
iterate rounding gave bounds [1.173144,1.2737033] after
rounding, enclosing log(2 sqrt(3)). This is a check of
the update and bound formulas, not of a sampling oracle.
