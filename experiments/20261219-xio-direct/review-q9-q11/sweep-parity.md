# Conditional equation routing via a diagonal completion

20 December 2026. **Proved, unconditional, restricted.** Follow the
[December B](../plan.md) convention, N=2^n, positive n-wire NOT,
CNOT and two-control Toffoli with distinct wires, rightmost acts first.
For any fixed polynomial bound s on the supplied lengths the generator
is deterministic bounded poly(N,s). The target on passing endpoints
is identical complete words, including across unequal spellings, not
a uniform law on words. No assumptions or experiments.

## 1. Sufficient condition and application

Fix even R>=2 and integer D>=1, both constants. In **each** orientation
write the endpoint as y=P(x) (renaming for the inverse). Suppose its
graph is exactly the common zero set over F2 of equations

    Q(y) + sum_j a_j(x) y_j + b(x) = 0,                             (1)

with squarefree quadratic part Q of polar rank <=R, and a_j,b of
degree <=D. The bound is **per equation**. The mixed part can have
full rank; there is no bound on the joint span of the Q's, nor an
ordering requirement. The systems need not be the same in reverse.

Put chi=1/[10^6 (R+1)^2]. The same-wire length and comparison
conclusion of [Q22](../threshold-layers.md) holds at rho=chi, in
particular eventual length 2^floor((1-chi/200)n), exact functionality
on every tape, and zero comparison gap on these endpoints. Finite
conventions and correct padded fallback outside the class as in Q22.

**Application.** In arbitrary unknown invertible affine input and output
coordinates, sweep through all n distinct targets once in any order.
Flip each by an arbitrary quadratic on the other current wires, with
the following restriction at that step. The quadratic inside the
already updated wires and that inside the not-yet-updated wires each
has polar rank <=R. Between the two sets allow a completely arbitrary
matrix, separately at every step. Linear terms and constants are free.
This allows Theta(n^3) literal elementary gates, long chains, arbitrary
reuse and high rank on the whole control set at many consecutive steps.
For example at each internal cut take any full possible rank rectangular
matrix between the two sides, plus an arbitrary product of two parities
within each side. Each target update expands directly into positive
NCT gates, since none of its controls uses that target. Affine maps
use ordinary binary elimination and translations.

The forward equation for the new target uses the final values of earlier
targets and the initial values of later ones. These n triangular tests
determine exactly one output. In reverse the roles swap. Affine changes
on the two sides preserve the rank bounds and fit D=2. This application
needs neither a prescribed order at compilation nor any bound on the
size of pending products under recursive substitution. In particular
the controls need not have bounded rank as functions on all current
wires. This is a different sufficient condition from
[binary-route/project](../binary-route/project.md) Section 7.

## 2. Selecting independent packets

On the true graph find a spanning list of valid equations of type (1).
Enumerate Q as sums of R/2 products of binary linear forms on y,
discarding the affine terms of the products. This takes N^R choices.
Indeed a polar form splits into two-dimensional pairs by selecting
two vectors with pairing one, restricting to their orthogonal
complement and repeating. The remaining zero-polar polynomial is
affine. For each Q solve for the other coefficients on the graph by
linear elimination. Keep one solution and use a basis of the homogeneous
freedom at Q=0. Retain an independent sublist in deterministic order,
not linear combinations in its place: the retained equations still
have small individual rank. There are poly(n) of them. Check the
common zero set on all pairs; decline on failure. Balanced conjunction
of these literal polynomial tests gives an exact whole-product
five-state graph test of polynomial length for fixed D.

Let

    r=floor(n/[100(R+1)^2]),       t=floor(r/64).

We treat sufficiently large n, so t>=1. Start with an empty independent
list H of linear forms on y, to be guessed. On fixing H, in fixed
complementary coordinates, the residual quadratic polar matrices
are independent of the guessed values. For each matrix take its row
space as its support in the quotient of forms by span H. In coordinates
adapted to that support the only quadratic terms are within it:
complementary directions are in the polar radical.

Greedily take nonzero supports in direct sum, adding a support only
when its intersection with the sum so far is zero. Stop if r have
been taken. Otherwise append bases of all the selected supports to
H, by fixed lifts, and repeat. Every previously nonzero support
then loses at least one dimension: it met the appended space, and
restriction puts the new support inside its projected image. Thus
there are <=R appending stages. If all residuals vanish, use the
linear case below. Otherwise we have r equations with mutually
independent support packets, each of dimension between 2 and R.
Total header plus all packet coordinates is <=(R+1)Rr<=n/100.

**Linear case.** Guess H. At each x all remaining equations are affine
in the remaining y coordinates. On the true branch their coefficient
rank is full on those coordinates: otherwise there would be two
outputs for this x. Select the first t independent rows modulo H,
declining the branch if impossible. Use the high-rank enumeration
in Section 4 with g=dim H. No consistency decision is needed yet.

## 3. Packet case: two complementary enumerations

In each packet use a symplectic basis of forms (as in Section 2)
and designate one product u_i v_i. Guess H and all packet bits except
v_1,...,v_r. Call this list of g<=n/100 guessed forms G. Complete by
the v's and further coordinates z. For fixed x and guesses, the r
selected equations are affine in (v,z), with v matrix

    M = A + diag(u_1,...,u_r).                                     (2)

Here A is available from x and H **before** guessing any u_i. Indeed,
after fixing H all quadratic terms of the selected equation lie in
its own packet, and the other products in that packet avoid v_i.
Contributions from restricted header terms are affine. The equations
can still have arbitrary linear terms across the packets and z.

If rank M>=t, use the high-rank enumeration with the first t rows
independent on the v columns. Their full equations are independent
modulo G. The complementary branch uses the following exact code
for low rank. Guess G excluding the r mates u. Enumerate

    0<=j<t,   |I|=|J|=j in [r],   u restricted to I union J.

The rows I and columns J of M are now known in full, even before
the remaining u are set. Require M[I,J] invertible and form

    B=M[:,J] M[I,J]^(-1) M[I,:].

For j=0 take B=0. Set u=diag(B+A), check the specified mate bits,
B=M, rank M=j, and require I,J to be the greedy first independent
rows and columns of M respectively. Every low-rank choice is obtained
exactly once: any row and column bases give an invertible intersection
and recover the matrix by that formula. No randomness, including no
uniformity of a mate conditional on x, is involved. The number of
codes in addition to the g-r bits is at most

    sum_(j<t) binom(r,j)^2 2^(2j) <= 2^(r/2)

eventually, since 2 H_2(1/64)+2/64 < 1/2 by the binary entropy bound.
This saves r/2 bits even if the entire graph takes this branch.
Use just the g fixed forms for the low-rank enumeration below.

## 4. Charts, parity and length

Use [Q23](../parallel-graph.md) Sections 2-3 at chi (including its
P7 dependency and end sorts). At each shape orient so y has the
fewer specified chart bits. Write e_x,e_y for the specified counts,
e=e_x+e_y>=n and e_y<=3n/5 eventually. At the ends these counts in
the chosen orientation are n,0. Each true record determines, before
any chart choice, a space W of y forms: the g guessed forms, plus
the t selected row coefficients on high branches, lifted by zero
in the guessed coordinates. These spaces can vary with the record.
For a low branch W consists of the g forms only. In every case
dim W<=n/50. Use both orientations' data separately.

Require few incidences of nonzero vectors of W with the span of
the e_y chart forms. Count with multiplicity over true records
and shapes. Its expected count under the initial charts is at most

    (n+2) N 2^(n/50) 2^(3n/5)/(2^n-1) = o(2^(4n/5)).

Add the count divided by 2^ceil(4n/5) to Q23's original P7 objective
V/(4 V0)+Z in place of its fixed-space term. The expected objective
is <1 eventually; Q23 Section 2 computes the added conditional
expectations vector by vector, with poly(N) total work. Thus all
old routing conclusions hold and <2^ceil(4n/5) records counted
over shapes can fail independence. W for a record depends on x,
the true guesses and the fixed row rule, **not** on any chart
values. Compile the exact list of failures for each shape.

For each parity on a shape, enumerate the n-e_x unspecified input
bits. Now x is available as an affine function of the external
address. In the high case enumerate all g guess bits, require the
high test and select the rows as above. Combine e_y chart equations,
the g guesses and t selected affine equations, including all biases
and specialized constants. If dependent, skip. Complete the y forms
to a basis by first independent standard coordinates and enumerate
the n-e_y-g-t remaining bits. Solve for y. In the low case enumerate
the compressed guesses of Section 3, require the low checks and
perform the same operation with no extra t equations. The two
candidate counts per query are at most

    2^(2n-e-t),    2^(2n-e-r/2),

respectively. The second branch is absent in the linear case.
The numbers of free bits do not depend on x; failed checks can
always gate off a dummy candidate.

Test exact graph membership and the full Q23 requested filter on
each proposed pair. Every nonexceptional true pair matching the
specifications occurs exactly once: it determines x, the guesses,
case, unique code if needed, and all free bits. Exceptional true
pairs are skipped by dependence and cannot occur with different
guesses. Wrong guesses need not be refuted by the selected rows.
XOR in the actual skipped records by matching the address and the
same filter, once per parity, **before** isolation. At the end
sorts obtain the true record before retention as in Q23.

All row, code and completion calculations are on polynomial-size
binary matrices. Use the parallel rank proof in binary-route/project
Section 2, greedy membership by prefix ranks in parallel, and prefix
counts to place selected rows and extra coordinates. Inverses use
minors or Cramer's rule. There are constantly many successive
rank/selection stages, not one per guessed bit. Thus per candidate
the whole-product price is 2^O(log^2 n) for fixed parameters by
bounded fan-in unfolding, including the polynomial graph and filter
tests. The XOR rule of Q23 charges the sum, not its square. Total
length per parity including correction is

    2^(n-t+o(n)) + 2^(4n/5+o(n)) <= 2^(n-chi floor(n/3))

eventually. This supplies Q23's label budget after its polynomial
isolation and deduplication costs, with slack. Apply the same P7
routing and Q22 verification, padding and finite fallback. The
calculation describes programs on external labels, not new NCT
wires. All choices, including tables of exceptions, are deterministic
from the endpoint. The generation cost including printing and
checking is bounded poly(N,s) for fixed R,D.

## 5. Scope

This replaces an early-prediction or bounded substitution-width
condition by a per-equation restriction on only one side at a time.
The header is not a separate expense against the saving. In particular
the conclusion does not require the true branches to be typical.
The proof does not cover arbitrary dense same-side quadratics: if
the individual supports grow, the direct-sum step need not supply
linearly many packets at bounded header cost. Nor does an arbitrary
polynomial NCT spelling supply a polynomial list of equations (1)
on the two endpoints by this argument. Unrestricted B remains open
here.
