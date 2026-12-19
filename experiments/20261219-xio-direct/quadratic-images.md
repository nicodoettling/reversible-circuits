# Q5. Quadratic images, including arbitrary quadratic permutations

19 December 2026. **Author proof, unconditional, restricted.** This is a
new alternative to Q2's bounded local tests. A quadratic coordinate can
involve quadratically many terms and all the input bits. There is no
restriction on the degree of the inverse. The routing dependency is the
same P7 sections 3-7 as in [Q2](local-graphs.md), with smaller bucket
parameters. [Q4](parity-atlas.md) explains why parity queries suffice.

## 1. Statement

Use the conventions and comparison B in [the plan](plan.md). Put
beta = 1/1000000. For every fixed polynomial source bound s(n), on
every sufficiently large n there is a uniform poly(N,s) compiler with
same wires, length 2^floor((1-beta/10)n), every-tape exact correctness
and **zero** complete-word comparison gap for every pair whose common
permutation is quadratic in either orientation over F_2. The tests can
have arbitrary size, see both descriptions and receive any number of
fresh calls; their entire views agree. On other legal inputs length and
correctness are still required, not this gap. This does not claim
statistical proximity to uniform on a fiber.

Here is the more general semantic condition proved below. A chart has
r bits t with n-floor(beta n) <= r <= 3n. It gives 2n quadratic or
lower-degree coordinates (X(t),Y(t)) and a conjunction of at most
floor(beta n) equations of degree <=2 on t. Its column at (x,y) is
the parity of t passing these equations with (X(t),Y(t))=(x,y).
Permit the graph indicator to be a binary sum of at most
2^floor(beta n) such columns. No chart need be injective. For example
if X and Y are two quadratic permutations and pi=Y X^(-1), one chart
works. This last assertion concerns representation, not discovery.

The chart list must be chosen by a fixed deterministic poly(N,s)
procedure from the permutation table and public parameters alone.
As in Q4, check all columns by enumeration and solve for coefficients
by elimination with fixed tie rules. One may try polynomially many
lists in fixed order. Only the selected successful list needs to fit
the count bound. To include every quadratic permutation unconditionally,
first test both orientations by computing the unique squarefree
polynomial of each coordinate by binary subset inversion. For a passing
orientation take X(t)=t, Y(t)=pi(t), or X(t)=pi^(-1)(t), Y(t)=t.
Thus no quadratic spelling, direction or hidden choice of coordinates
is needed. No claim is made for all short NCT words.

## 2. A parity query as a polynomial of the address

Choose the P7 affine input and output labels for the **true** graph,
using b=floor(beta n) slot bits, M=2^b, h=b+ceil(beta n/2) tag bits,
and integer d>4/beta, K=2^d. The expected collision count is bounded
by 16 n 2^(n-d(ceil(beta n/2)-1))=o(1); the conditional expectations,
dyadic discrepancy and deletions of P7 apply. At an endpoint e=n
coordinates are specified. At a transition the common address and tag
specify e=n-b-1+h coordinates. Thus n<=e<=(1+beta)n eventually.

First treat all e specified values z as variables, even the ones that
will be pinned. In a fixed chart the e left sides Q_i(t) are quadratic,
because the two label changes are affine. Each needed parity filter is
a sum of at most four products of at most 2b+2K+10 affine factors on
(x,y): expand the two complements of the all-ones patterns in the
deletion rule, and include the pattern and single-bit factors of P7
section 3. See Q4 section 2. Substitute the chart and include its
equations as zero indicators. For one term call the resulting product
H(t); it has at most 3b+2K+10 factors of degree <=2.

The desired contribution is the Boolean polynomial

    P(z) = XOR_t H(t) product_{i=1}^e (1+z_i+Q_i(t)).

All sums and products in the proof are over F_2 except for counts.
In particular its coefficient at z^S is

    c_S = XOR_t H(t) product_{i not in S} (1+Q_i(t)).                 (5.1)

This identity follows by selecting exactly those z_i in S. It counts
even a repeated preimage with the correct parity. The compiler can
precompute every c_S and every value P(z) in poly(N) by enumeration.
The issue is what can be printed as a five-state whole-product list.

## 3. Avoiding the middle layer of the coefficient table

Use three parts. The thresholds below are rational comparisons against n,
not against an unspecified number of free wires.

* Print all monomials with |S| < .495 n and their known coefficients.
* For |supp(z)| > .51 n print exact point tests for the high-degree
  remainder only. Compute these bits offline as P(z) plus the low part.
* On the other inputs each potentially contributing high monomial has
  S = supp(z) minus A, with A a subset of supp(z) of size <= .015 n.
  Loop over all such sizes and all subsets of [e] of these sizes.
  Require A contained in the support, the weight at most .51 n and the
  remaining size at least .495 n. Compute (5.1) **for this variable S**
  by section 4. Each contributing S appears exactly once.

For the first two parts the binomial tail bound gives at most
2^((1-60 beta)n) terms each eventually. In detail the smaller distance
from e/2 is at least .005 n in the first case, and at least .009 n
in the second. The fraction in either tail at distance a is at most
exp(-2a^2/e): apply the exponential moment bound
cosh(u/2)^e <= exp(e u^2/8) and optimize u. Account for all 2^e
possibilities with e<=(1+beta)n. Each term costs poly(n) instructions.
Using a full table for the whole band of central degrees would not
give this saving.

## 4. A variable coefficient in the high band

The total number m of quadratic-or-lower factors in (5.1) satisfies

    m <= e - .495 n + 3b + 2K+10 <= .506 n,

and in fact 2m-r <= .011 n eventually. Set s=2m-r. If s<0 return
zero. For this calculation expand the product **formally**, with no
Boolean reduction across factors. Use squarefree representatives of
the individual factors. A monomial contributes to the sum over t
exactly when it contains every variable: an absent variable pairs its two
values, and a positive power sums to one. Hence all contributing
monomials repeat at most s different variables.

For R subset [r] of size <=s define P_R as the sum of coefficients
of monomials with every variable outside R appearing exactly once
and every variable in R appearing at least once. Let a subset of size
j have weight w_j, computed backwards by

    w_s=1,   w_j=1+sum_{k=j+1}^s binom(r-j,k-j) w_k.

Then (5.1) is the sum of w_|R| P_R over these R: a full-support
monomial with j repeated variables is included exactly for supersets
of its repeated set, of total weight one. Others never contribute.
All weights for possible m are prepared by the compiler.

Compute P_R by summing over assignments to R the coefficient of the
ordinary, squarefree, full monomial on the remaining variables. Here
"ordinary" means no Boolean reduction of the product. Each factor is
still squarefree internally. Split each factor into its constant, linear
and homogeneous quadratic parts after substitution. To reach degree
r-|R|, at most s+|R| <= .022 n factors can use their lower parts.
Enumerate this exceptional subset of factors and one of the two lower
degrees for each, rejecting wrong total degrees. Multiply out the
constant factors as scalars. Multiply each selected linear form by a
fresh separate dummy variable, and seek the full monomial also in the
dummies. This changes neither the requested coefficient nor the count
of nonconstant factors.

It remains to extract the full monomial from l homogeneous squarefree
quadratics on 2l variables, l<=m. Regard their coefficients as symmetric
zero-diagonal matrices B_1,...,B_l (one copy per unordered edge). The
answer is

    XOR_{D subset [l]} det(sum_{i in D} B_i).                        (5.2)

Indeed for a symmetric zero-diagonal matrix over F_2 the determinant is
the matching polynomial evaluated on the entries: permutations with a
cycle of length >=3 cancel in pairs by reversing the first such cycle,
fixed points vanish, and the two copies of each matched edge multiply
to its bit. Expanding the matching products at the matrix sum labels
each edge by one chosen index. On summation over D, an assignment
missing even one index cancels; the other assignments use every index
exactly once. They are exactly the terms of the requested coefficient.
Use determinant one on the empty matrix. This proof uses evaluation on
bits, not the false formal identity that squaring is the identity on
polynomial indeterminates.

### Size of the variable computation

Use independent index loops of fixed maximum sizes. Compact the variable
factor list in order by prefix counts. Enumerate R inside the first
min(r,floor(1.012 n)) positions, with dummy rejection if r>2m.
Use a padded assignment counter of floor(.011 n) bits with zeros
outside |R|, and similarly pad lower-part choices and D with zeros
outside their actual counts. Invalid indices give zero, never multiple
copies of a term. All matrix dimensions, including the number l of
chosen factors, are polynomial; one can pad determinants by identity
blocks after forming the active sum. Each single index tuple, including
m, the assignments, H, the homogeneous pieces, the validity bits and
the determinant, has bounded fan-in polylog(n) depth. Use parallel
prefix counts for all variable compactions and the division-free
determinant recurrence of Q2 section 2. No search over variable-size
loop bounds is performed by the decoder.

Using sum_{i<=a} binom(L,i) <= (exp(1) L/a)^a for a<=L/2, the log2
counts divided by n, up to o(1), are at most

    A choices                         .114
    R choices                         .089
    assignments on R                  .011
    exceptional factor subsets        .154
    linear or constant choices        .022
    determinant subsets               .506
    total                             .896.

The bound on exceptional subsets even uses n possible indices instead
of .506 n. R uses at most 1.012 n, irrespective of how large the
original chart is. If r is larger and the coefficient must vanish,
the same zero slots work. All sums are parities: flatten the index
loops into a single parity, with non-index-dependent tests repeated
inside if needed. By P7 section 3 each entry needs 2^o(n) instructions
by commutator expansion and their parity costs linear in the total
length. In particular no repeated nonlinear computation of the
exponentially long sum is required.

## 5. Compilation and scope

XOR all the chart and filter contributions before using the bounded
matching-set claims. Even with the chart count, the two tails and the
variable computation together cost at most B=2^((1-50 beta)n)
per parity eventually. P7 section 3 on the true graph now recovers
the desired individual labels and rank tests with polynomial overhead
at fixed K. At an endpoint recover the unique record by individual
bit parities. The rest of P7 incurs

    poly(n)(N/sqrt(M) + M^5 B + M 2^h B)

literal symbols including repair, with a fixed polynomial allowed to
depend on K. This fits 2^floor((1-beta/10)n) with slack. Chart generation,
all finite tables, parity expansions, routing, exact repair and padding
are deterministic polynomial in N and the input bound. In particular
the cost of precomputing the tail is charged to generation, not ignored.
Use P7's fallback to the original input on unrecognized tables, its
finite-dimension conventions and identical padding for passing pairs.
Every gate acts on the original n bits. No extra variables, dummy
vertices or labels are physical wires.

The proof is about a partial class only. A map known to have a short
NCT implementation need not itself have low degree in either orientation.
The existence of a short spelling gives no general method here to
produce a suitable parity chart. No computational assumption, security
test, or all-length sampling claim is made.
