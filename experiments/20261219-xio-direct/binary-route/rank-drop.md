# Selector-free row routing by descending the degree on exceptions

20 December 2026. **Keep, partial; author proof.** [December B](../plan.md),
same positive NCT conventions as [Q44](../visible-rank.md), rightmost
acts first, n wires, N=2^n, any fixed polynomial description bound s.
No cryptographic input. This is synthesis from the known table, not a
claim about a uniform law in a fiber.

## 1. Statement

Write G={(x,P(x))} on the full 2n-bit cube, even when k<n. For a
table T let I_j(T) be the space of binary multilinear polynomials of
degree <=j vanishing on all its rows. Fix an integer d>=1 and rational
0<delta<=1. Suppose

    dim I_d(G) >= delta n^d.                                    (1)

There is a constant sigma>0 depending only on d,delta below. Suppose
also G is cut out exactly by equations of degree <=floor(q n), for
any fixed 0<q<1/2 with 3 H_2(q)<sigma/8. In particular any fixed
degree suffices, not necessarily d. **Then** there is a bounded
deterministic poly(N,s) compiler giving identical full words on all
spellings of each such endpoint, exact, with eventual public length

    2^floor((1-theta/8)n),      theta=sigma/2^18.

There is **no** selector, direction of prediction, ordering of equations,
or restriction on k. In the quadratic case the extra condition is
Omega(n^2) independent relations, not just O(n). The relations need
not themselves define the graph. The second hypothesis can instead
be any deterministic table-only whole-product five-state membership
program of length <=2^(sigma n/4), constructed in poly(N,s).

More generally one may use a table T with e<=sigma n/8 extra bits
per record, deterministically constructed from P alone, exactly one
lift of every graph point and nothing else. Require (1) and the
membership condition on T. In particular (1) on G transfers for free.
The lift is compiler data, not advice or initialized wires. The
degree version of membership follows by [row-route](row-route.md)
Section 2: compute I by elimination, check its zero set on the whole
ambient cube, and halve the remaining false points with <=3n+1
linear combinations. Each has <=2^(3n H_2(q)) monomials even before
substitution. Balanced conjunction and linear-price XOR give the
stated program bound eventually.

## 2. A parity calculation on one switch

In the full ambient cube of dimension D=2n+e choose any m-1
independent affine address bits w, m=n-b and b=floor(theta n).
Complete them to coordinates (w,F), with l=n+e+b+1 free bits F.
Compute a fixed old/new name parity (R5) of the row note. The name
conditions are affine tests. The proof does not need a typical w
or a generic position of the free space. All polynomial spaces and
exceptional subsets below are computed by elimination and scans on
the **known rows**, separately per switch.

Start at j=d, delta_d=delta, with all of T. In descending order put

    alpha_j = delta_j/(100 * 4^j),     lambda_j = delta_j alpha_j/16,
    rho_j = lambda_j/4^j,              delta_(j-1) = delta_j/32,
    sigma = min_(1<=j<=d) rho_j.

At level j the remaining rows R satisfy dim I_j(R)>=delta_j n^j.
Their exact membership is that of T together with rank flags from
earlier levels. Empty R contributes zero. Change of affine coordinates
preserves the filtration by degree in both directions.

**Few columns involving F.** Project the coefficient vectors of I_j(R)
onto monomials touching F. If the image dimension is less than
delta_j n^j/2, there are at least delta_j n^j/2 independent equations
in w alone. Then at most

    2^(n - delta_j n/(4 j 2^j))

different w occur. To see this, take graded lex leading monomials
after echelon reduction. Eventually >=delta_j n^j/4 have degree j.
Greedily extract >=delta_j n/(4j) pairwise disjoint supports: one
selection kills at most j n^(j-1) choices. Every superset of such
a support is a leading monomial of a vanishing equation, by multiplying
by the extra variables. Lower terms either lose degree on square
reduction or stay lower in the order. The rank of all evaluations on
the projected rows is the number of distinct w, since point indicators
are available. Hence this number is at most the number of subsets
avoiding all the selected supports, giving the bound by
(1-2^(-j))^a <= 2^(-a/2^j) for a disjoint supports. Print the parity
directly by XOR of equality tests for its true w, calculated from R.
This branch terminates.

**Many columns involving F.** Choose independent coefficient columns
touching F, designate one free variable per column in its monomial,
and take the t=floor(alpha_j n) most frequently designated variables
as V. Write z=(w,F minus V). At least

    (t/l) delta_j n^j/2 >= alpha_j delta_j n^j/12

independent columns touch V. Impose on the equation space that all
terms involving at least two V bits have zero coefficient. This costs
at most t^2 (4n)^(j-2) dimensions for j>=2 (zero for j=1), by
marking two of the variables. Thus in a basis of the resulting space

    A(z) V + c(z) = 0,

the row tuples of coefficient polynomials of A span dimension at
least lambda_j n^j. Indeed imposing the restrictions reduces the
image dimension on the selected columns by at most their cost, and
all surviving V columns now belong to A. Its entries have degree
<=j-1. This is a dimension of polynomial tuples, not a pointwise
matrix rank claim.

On the part with rank A(z)>=p=ceil(rho_j n), take the first p
independent rows and pivot columns by prefix ranks. For each of the
2^(l-p) settings of F outside V and the nonpivot bits in V (in
coordinate order), the p pivot bits are affine completions at that
z. Use zero defaults on inactive branches. Gate by the rank test,
exact membership in R and both names. Each record of this part
occurs once: its z fixes the pivots, and it satisfies the selected
equations. No claim that these equations alone define R is needed.
Take XOR over settings. The index width is fixed independently
of w and of the pivots.

**Rank drop on the rest.** Let R' be the rows in R with rank A(z)<p.
Let S be the number of monomials of degree <=j-1 in z, and h the
rank of their evaluation on R'. Take h rows realizing that rank.
Evaluation of t-tuples at these rows has kernel dimension t(S-h).
At each chosen row the coefficient tuples evaluate into a space
of dimension <rho_j n. Consequently

    lambda_j n^j <= t(S-h) + h rho_j n,
    S-h >= (delta_j/32) n^(j-1),

using S<=(4n)^(j-1) and t<=alpha_j n. These missing dimensions are equations
in z alone on R', hence also in all ambient variables. This proves
the invariant one degree lower. Append the low-rank flag to the
membership test and continue on R' only, using the original free
coordinates again. At j=1 a nonempty R' cannot have a nonzero
constant vanishing on it. For j=2 the exceptions already lie in
an affine flat of codimension Omega(n). The alternatives are
disjoint and their results are added, not recursively multiplied.

## 3. Price, wiring and scope

The matrices at every level have polynomial dimensions for fixed d.
The bounded fan-in rank and pivot circuits of [Q2](../local-graphs.md)
Section 2 have polylog(n) depth: weight both rows and columns in the
minor expansion, use the unique minimum bases at full rank, and use
the balanced division-free characteristic polynomial recurrence.
Prefix counts also place the hardwired free bits in complement order.
Thus each bit of a listed point costs 2^o(n) as a whole-product
program. Substitution in the membership program costs this factor,
not the size of the list a second time. Rank flags and names cost
2^o(n) more per point. By [row-route](row-route.md) Section 5 XOR
is linear price. Including all d levels, the per-name price is at
most

    2^(n+e+b+1-sigma n+sigma n/4+o(n)) + 2^(n-2 sigma n+o(n)).

Use the ordinary X,full,Y path, with the full cube here in place
of an independent D basis. The address and tag draws in each space
separate every pair before sampling. The variance and collision
argument of Q44 Section 4 with J=0 gives independent addresses on
the incident cubes even if true rows have extra affine equations.
The X,Y switches themselves have no excess or membership test.
All parities are exact, so the two-reserve routing and single sparse
correction of Q44 Section 5 apply unchanged. Even adding 8200b
again to the per-name exponents leaves the first cost below
2^((1-sigma/2)n) eventually. The correction costs poly(n) N 2^(-b/2).
Search, scans, verification and printing are bounded poly(N,s)
since D<=3n and d is fixed. Use Q44's deterministic tie choices,
finite convention, padding and verified fallback (correctness and
length only off class).

**Application.** For Q44 Section 7 take any number of segments with
boundary wires in span(1,x,y), allowing floor(q n)-2 extra dimensions
separately per segment. Include the affine hull equations in the full
cube. Interval-by-interval elimination gives the required graph test.
Under (1) no end portions or selector conditions are needed, even
at k=n. More generally one can put public intermediate checkpoint
columns into the lift and apply the same elimination there if they
are pinned to actual execution (or check the exact zero set directly).
Neither repeated use nor the number of checks enters the length.
Thus the gain can apply to long computations: it uses the dimension
of relations on the table, not the number of operations in a word.

## 4. Sharper quadratic constants and a boundary check

For d=2 one can take **sigma=delta^2/32** throughout Section 1.
Then l<=1.01n and D+1<=2.01n eventually. In the many-column branch
take t=floor(delta n/2). The selected independent columns number
at least .24 delta^2 n^2 eventually, and the loss is at most
binom(t,2)<=.125 delta^2 n^2. Thus lambda_2=delta^2/9 works.
With p=ceil(sigma n), the low-rank alternative has

    S-h >= (1/9 - 2.01/32) delta^2 n^2/t >= delta n/12.

These are independent affine restrictions. If at least half the
dimension is in w alone, the lookup on this part costs at most
poly(n) 2^(n-delta n/24). Otherwise eliminate at least delta n/24
free coordinates linearly before the exact test. The first
few-column branch at j=2 also saves at least delta n/24: at least
.4 delta n^2 leading pairs remain after ignoring lower degrees, so
at least .2 delta n disjoint pairs can be selected. All three
savings exceed sigma n. In the per-name price replace the second
exponent by n-sigma n+o(n); the same final price follows.

For an explicit k=n case satisfying (1), first use on three bits
the permutation interchanging each of

    (000,001), (010,110), (101,111),

fixing the last two points. No nonempty XOR of its three displacement
bits is affine: one or three pairs give weight 2 or 6; two pairs
give weight 4 but the XOR of their four locations is nonzero.
On the remaining even number m=n-3 of bits u, output u or C u
according to the first original bit s, with C block diagonal on
pairs, (a,b) -> (b,a+b). Both C and C+I are invertible. This is
positive NCT: condition a linear synthesis of C on s, then exchange
the three pairs by mixed-control flips. The tail displacement
v=s(C+I)u adds m independent directions modulo inputs and the
three-bit outputs, by varying u first at s=0 and then at s=1.
The equations v_i ((C+I)u)_j + v_j ((C+I)u)_i=0 for i<j are
independent quadrics by invertibility, and the forward graph is
quadratic (a balanced three-bit function has no cubic term).

Conversely take independent copies of just that three-bit permutation
on n/3 blocks. It still has k=n and a quadratic graph. There are now
only O(n) independent vanishing quadrics: in each block the six
coordinates and 1 are independent functions; products from distinct
blocks are independent modulo within-block functions by extending
these seven functions to a basis and taking tensor products. In fact
for each fixed d only O_d(n^(d-1)) degree <=d monomials either have
degree <d or repeat a block, while the other degree-d columns are
independent. This example is easy by other methods; it separates the
hypotheses, not the underlying compilation problems.

**Unresolved.** Exact definition by quadrics alone does not supply
the dimension estimate in the proof. With only linearly many
independent columns the loss from forbidding pairs in V can already
exceed the entire estimate. No universal savings for such graphs,
or general source of cheap membership for arbitrary endpoints, is
proved here.
