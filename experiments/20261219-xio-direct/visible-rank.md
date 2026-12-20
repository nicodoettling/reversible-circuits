# Q44. No upper bound on the visible rank: an omitted dimension of n/256

20 December 2026. **Restricted result, internally reviewed.**
[Section 6](#6-reviewed-extension-n50) improves the allowance to
**floor(n/50)**. Section 7 allows a separate allowance per interval
at specified boundaries, with additional end conditions at high rank.
[December B](plan.md), unconditional. Combines the independent
[row routing construction](binary-route/row-route.md), especially
Sections 3-7, with the simultaneous affine restriction argument
P8 of the prior freeze. This proof uses neither the excluded
publication step nor any cryptographic premise.

## 1. Claim

Fix any polynomial s, n wires, N=2^n, positive NOT, CNOT and two-control
Toffoli words (distinct wires inside a gate, unordered controls,
rightmost acts first). For P the permutation, write x for the vector
of inputs and y=P(x). Work with binary functions on the N records.
Set

    X = span(1,x),   Y = span(1,y),   D = X+Y,
    k = dim D - n - 1,           0 <= k <= n.

In a witnessing execution let A contain 1 and be the span of **all**
wire functions, including both ends. Write h=dim A - dim D. Assume

    h <= floor(n/256).                                             (44.1)

This is an existence condition on the endpoint. The actual input
spellings may be quite different, of unequal lengths and not
witnesses. There is **no** upper bound on k except k<=n. The
number of times old directions are reused in the witness is
unrestricted. In particular T Toffolis with T-k<=floor(n/256)
suffice, regardless of affine interleaving, since each Toffoli
increases the cumulative dimension by at most one. A word with
T just above n need not satisfy this rank condition.

**Conclusion.** Deterministic bounded poly(N,s) compilation gives a
positive word on the same wires with the exact permutation and
eventual public length

    2^floor((1-2^(-28)) n).

On every endpoint satisfying (44.1) the **whole** word is identical
on both inputs. Thus zero gap with the two inputs known to any
nonuniform poly(N) test and any poly(N) fresh calls. On other
endpoints, correctness and length only. No promise of uniform
sampling in a fiber. This is an asymptotic result; the search
exponent and thresholds are large.

## 2. Why a middle table alone is too expensive

Use the coordinates of a space W containing 1 to mean a fixed basis
modulo constants with chosen representatives evaluated on each
record. Each space below contains at least one of X,Y. Its coordinate
rows are distinct. With d=dim W-1 its row set lives in d bits but
has only N members. The row construction uses an affine address of
m=n-b bits and an ordering tag on each bucket, b=floor(2^(-25)n).
For a change of one address bit, fix the m-1 unchanged bits, denoted
by w. Direct enumeration inside W has 2^(d-m+1) assignments left.
At W=D this is 2^(k+b+1), already too much if k=n.

We will enforce extra affine equations **on slices**, so the average
number of assignments per slice is much smaller. Addresses near
the two ends must also be chosen with enough freedom. To arrange
this, interpose spaces slightly larger than each end. Work with

    a=floor(0.216 n),    u=floor(0.039 n),   r=floor(n/256).

Use the simple sequence X,D,Y if k<=a. Otherwise use

    X,    D_L,    D,    D_R,    Y                                 (44.2)

with X subset D_L subset D and Y subset D_R subset D. Both added
spaces have dimension n+1+a. All choices will be deterministic on
the endpoint. Constants written as terminating decimals are exact.

## 3. Obtaining the row equations and extra signals

First, in either direction there is an XOR/AND circuit with at most
k+h ANDs. Traverse the witness in that direction, retaining the
initial frame and adding an AND only when the product of the
two current controls is outside the cumulative span. Otherwise
replace it by an affine expression in the available signals. Every
control product is the difference of two wire values. The final
span is exactly A and its dimension grew by k+h. This argument
does not require us to obtain either circuit.

**Middle row test.** D has a row set cut out exactly by equations
of degree <=h+2. Use the elimination argument in the
[row note, Section 7](binary-route/row-route.md). For explicitness,
start from D instead of X and traverse the witness. Adjoin a variable
for each independent control product, now numbering only h. Each
defining equation is a product of two affine expressions in the
row and earlier variables. Check each dependent product against its
chosen affine expression, and check the final wire values against
y. On any proposed row, the definitions determine the h variables.
Passing all checks forces execution on the proposed x to give
the proposed y. These determine the row uniquely: the affine
maps in both directions between D coordinates and (x,y) compose
to the identity on the entire D cube, since they do on the true
rows and these affinely span the cube. Conversely every true row
passes. Eliminate the new variables in reverse order, reducing
squares at each substitution. Each increases degree by at most
one, starting at two. Consequently the common zero set of *all*
degree <=r+2 equations vanishing on the actual rows is exactly
the row set. Compute this space of equations by elimination and
check its zero set on all ambient points.

**End extensions.** When k>a, in the forward AND circuit, use
just the first a+r products (or all if fewer). Modulo X, at least
a independent directions of D already occur in their span: at
most k-a products remain. Every such direction has degree <=a+r+1
in x by the same reverse substitution bound. Thus intersecting D
with the space of evaluations of polynomials in x of this degree
gives X plus at least a independent directions. Take any a by
fixed elimination for D_L. Its row set is described by equations
of degree <=a+r+1: in a basis extending X the extra coordinates
are the corresponding polynomials, and a change of basis is affine.
Use the reverse direction for D_R. No low-degree bound is required
on an arbitrary element of D. All three equation searches are
polynomial in N by direct evaluation and elimination on at most
2n variables. For each row test use at most d+1 equations ANDed
together, selecting combinations from the vanishing space by
halving the remaining false points, as in the row note Section 2.

**A second, smaller set of signals.** When k>a, we can also find
u independent output combinations G y **modulo X** and t independent
linear forms S x such that for each fixed z=S x we have

    G y = c_z + L_z x,            t <= 0.174 n                    (44.3)

on true rows. Here and below assertions with decimal bounds are for
all sufficiently large n. No rank condition on L_z. These particular
signals need not be among the chosen a above. This uses P8,
publisher/support-v1.md, Sections 1-3 of the uncommitted campaign
at 1172f72 in the [plan](plan.md), SHA-256 rechecked
931c57993c9a04c97c696d2a0d1ff8fc324fc2e5d84653680e9aef4e2e5cca99.

Here are the argument and parameters. Take the first u+r products
instead of a+r. Their direct input parts use <=2(u+r) linear forms
in x. All combinations of those products are unchanged by shifts
in their common kernel K. At least u independent directions of
D/X thus have constant first differences along K. Enumerate every
1000-tuple of input shifts. In a fixed linear complement of X in
D consisting of y masks, take the subspace having constant first
differences on the tuple. Some tuple gives dimension >=u, with
every surviving element having a full constant-difference space
of codimension <=m0=2(u+r)+ceil(n/1000). Indeed a uniform tuple
in K retains all the good combinations, and each form violating
this bound survives with probability strictly below 2^(-n).
There are at most 2^n forms. Test directly.

For completeness, on any current space V of shifts let K_f be
the directions in V where the difference of f is constant on
each V-coset, and d_f its codimension in V. Choose f maximizing
d_f=m' over the surviving **linear space** of functions. Restrict
to V'=K_f. For any g let j be the codimension of K_g intersect
V' in V'. The space of a in V where the difference of g is
constant on each V'-coset contains K_g and K_(f+g), by symmetry
of second differences. Their intersection is K_g intersect V'.
By the dimension formula their sum has codimension at most m'-j
in V. Thus the new codimension for g is <=min(j,m'-j)<=m'/2.
Starting from the full input space, continue to zero; total
codimension is at most 2m0. At zero each function is affine on
each coset by the vanishing of all second differences there.
Take the resulting selector S, any u independent survivors and
affine extensions on its slices. The bound is

    t <= 4(u+r)+2ceil(n/1000) <= 0.173625 n+2 <= 0.174 n.

The searches have fixed exponents, no hidden choice of basis or
asymptotic advice. For each z the constraints S x=z and (44.3)
have combined linear rank t+u on the D cube because G y is
independent modulo X.

## 4. Simultaneous address choice and the average list bound

Use the row note Sections 3-4 with m=n-b and M=2^b. All adjacent
spaces here are nested. At each interface choose m independent
uniform draws of affine bits from the smaller space and 4b such
draws for a tag. Use the actual addresses and low b bits at the
outside ends, padding the tags by leading zeros. Within each
space W interpolate the two incident addresses via a fresh
address of m independent uniform draws from W, changing one bit
at a time. At each internal position use an independent tag of
4b draws from W. A shared interface has exactly the same bits
on both sides. Linear independence of addresses will follow
from the chosen bounds; it is not assumed in the draws.

Let Wvar be the sum over positions and buckets of squared
deviations of bucket sizes from M, and Z the total number of
ordered distinct pairs sharing both address and tag at a position.
As each space used to draw an address bit separates all records,
the expectation of Wvar per position is <=N. For any distinct
pair the collision probability is 2^(-m) where all m bits are
drawn. In a mix with fixed endpoint bits the fixed part cuts
the table into equal classes, giving the same upper bound on
the total after summation. The independent tag contributes
2^(-4b) for distinct pairs, so E Z per position <=N/M^3,
including the exact ends.

There is one additional constraint, only for k>a and only
for switches **inside D**. For a switch let U be its m-1
unchanged linear parts on the ambient D cube (take rows as a
list, not a basis). For a slice z let B_z be the row span of
the t+u linear parts in (44.3) and S x. Define

    L(U,z) = #{I subset [m-1]: sum_(i in I) U_i belongs to B_z}.

Each nonempty sum is uniform on a subspace of dimension >=n+a:
it contains at least one independent uniform row drawn modulo
constants from D_L, D or D_R. This is precisely where both
larger end spaces matter. Consequently

    E L(U,z) <= 1+2^(m-1+t+u-n-a) <= 2,

since t+u<=0.213 n<a eventually. This is pointwise in z,
not a claim that no intersection ever occurs. Set J to the
sum of 2^(-t) L(U,z) over these switches and all slices.
Set J=0 if k<=a.

Choose all draws deterministically by conditional expectation
for Wvar/N + M^3 Z/N + J. Its expectation is O(n).
The collision terms are probabilities of systems of linear
equations in the unfixed random coefficient bits, using the
same variables for repeated occurrences. Membership of a sum
in B_z is also a system of linear equations. Enumerating all
subsets and selectors costs poly(N), as do Gaussian elimination
and the arithmetic with exact dyadic probabilities. Hence

    Wvar <= O(n) N,   Z <= O(n) N/M^3,   J <= O(n).               (44.4)

Every address is independent modulo constants in its ambient
space: a dependence would leave half the buckets empty, costing
at least N M/2. In particular every U has rank m-1.

Fix any switch inside D. Conditional on the common address w,
the unknown ambient position satisfies m-1 affine constraints.
Add S x=z and (44.3). The joint linear rank is exactly

    m-1 + t+u - log2 L(U,z)

by the dimension formula. A consistent system has precisely

    2^(k+b+1-t-u) L(U,z)

solutions. Even when consistency depends on w, the cost is
bounded this way: test the compatibility equations on w, and
list that many affine functions of w by picking free bits and
solving for pivot bits. For inconsistent w gate their contributions
off by the common test; no variable-length circuit is used.
There is at least one free assignment in the formal listing even
if the compatibility test is identically false. By (44.4), across
all slices the list length at **each** switch is

    <= O(n) 2^(k+b+1-u).                                           (44.5)

Every true record has a unique slice and a unique representation
among these solutions. This saves u bits in the exponent even
though the selector t may be much bigger than u. Charging the
worst rank defect simultaneously for all slices would not give
this estimate.

## 5. Printing and correctness

At every switch, for fixed old and new names (one changing bit
and their respective tags), compute the parity in (R5) of the row
note over the listed affine candidates satisfying both names and
the **exact** row test, and, where needed, the compatibility test.
In D with k>a use (44.5); in all other cases use the usual free
list of length <=2^(a+b+1). The tags here are affine on the
ambient space, including at the interfaces. No nonlinear
intermediate label is assumed available on an output wire.

Substitute the affine candidates **before** expanding the row
test. Each equation of degree q on the ambient bits now has
degree <=q on at most n address bits, using binary square
reduction. Its coefficients can be calculated from its table.
As in Section 6 of the row note the number of monomials is
<=2^(n H_2(q/n)) at q/n<=1/2, by the binomial theorem.
Use the linear-price parity operation on whole-product
five-state programs, balanced conjunctions for monomials and
for the O(n) equations, and polynomial price for the remaining
affine checks. All programs of this paragraph are temporary
descriptions expanded as in the row note, not additional wires.

For clarity, the resulting maximal per-name predicate length,
up to poly(n), is bounded as follows:

* In D with k>a the exponent is
  k+b+1-u+n H_2(0.004) since r+2<=0.004 n eventually.
* In D_L,D_R it is a+b+1+n H_2(0.221) since
  a+r+1<=0.221 n eventually.
* For k<=a the second bound suffices also in D. The outside
  frames have no excess or membership test.

Here H_2(0.004)<0.038 and H_2(0.221)<0.77 (see exact integer
checks below). Thus even with the 8200 b total allowance for
enumeration and routing overhead in (R8), replacing its k+b
by the corresponding expression here, the larger exponent is
at most

    max(1-0.039+0.038, 0.216+0.77)n + 8200 b + O(1)
      <= 0.99925 n + O(1).

The replacement keeps all costs of repeated predicates. In
particular, the 2^t compatibility tests are not free: each
listed term includes its test, so their count is covered by
(44.5). The term for a failed slice has the same wiring cost as
for a successful one.

The remaining steps are exactly Sections 3-5 of the row note:
sort the records within each address by tag with a fixed tie
rule and send overflow to empty slots in fixed order. Consecutive
positions use the same common address w of m-1 bits in a pile
of 2M slots. When there are no repeated names the matrix of
parities is a partial matching. Rank the names on each side and
carry every matched pair below the rank cutoff M on its side,
except reserved slots. Two reserves per pile permit paired swaps;
the construction orders the matched and unmatched slots by
predicates of w alone, including tie choices on bad piles.
Its whole-product programs realize legal even permutations on
the original wires. There is no assumption of empty or initialized
storage. There are no false membership points. By (44.4), bad
piles cost O(M Z), overflow costs poly(n) N/sqrt(M) by
Cauchy-Schwarz, and reserves cost O(n N/M) in discrepancies.
Interface orders agree on the entire record table, so ideal
maps telescope to P. Pay once for the resulting sparse even
correction by [Q24 Section 1](orbit-copies.md) when n>=4.

The prepadding count is therefore
poly(n)(2^(0.99925 n) + N 2^(-b/2)), below the claimed length
with room to spare. All table, search, enumeration, program and
verification steps take bounded poly(N,s) time and space. Every
choice for a qualifying P is a function only of its table. Test
all stated search requirements and the whole final permutation;
fallback to the supplied word on failure. Use deterministic
padding and the finite convention in [Q41](shortening.md),
including maximum with s+6 at n>=2, canonical enumeration
through s in the fixed small prefix, empty at n=0 and the
shortest spelling with its parity exception at n=1. This proves
Section 1 subject to the cited internal routing and correction
lemmas.

**Where the restriction enters.** It is the number of additional
independent signal directions, not a count of the printed gates,
that buys both the low-degree row equations and the shared affine
restrictions in Section 3. No argument bounds this number by
n/256 for every permutation with a polynomial-size description.

## 6. Reviewed extension: n/50

**Stronger result.** Replace (44.1) by h<=floor(n/50) with the
same conclusion. This is the preferred version. Both workers
checked the argument and proposed the improvement, with slightly
different numerical slack. Use the constants of
[the first review](review-q9-q11/visible.md) throughout here.
[The second review](binary-route/visible.md) supplies a separate
account of the central rank, cost and endpoint steps, using
a slightly smaller u and a different normalized potential.
These are internal reviews, not external certification.

Set r=floor(.020 n), a=floor(.475 n), u=floor(.144 n). Keep
b,m,M of Section 2. Two changes suffice:

1. For p=a,u take a tuple of 10000 shifts in the selector
   argument. The same union bound ensures there exists a tuple
   from K retaining the p masks such that for every survivor f
   its globally constant-difference space C_f has codimension
   **inside K** at most ceil(n/10000), meaning the codimension
   of K intersect C_f in K. During the first 12 halving steps,
   each restriction V -> K_f(V) contains V intersect C_f, so
   costs at most ceil(n/10000) inside V intersect K. The remaining
   loss is at most 2n/4096. Thus a selector of length
   t_p<=2(p+r)+.002 n is found eventually by checking the final
   observable lengths, without knowing K. The center now satisfies
   t_u+u<=.474 n<a. Use the a masks from the forward and reverse
   applications to define D_L and D_R, with t_a<=.992 n.
2. In D_L with coordinates (x,G_a y), for each setting of the t_a
   selectors the equations (44.3) at scale a are the **entire**
   row test. Indeed every x on that slice occurs once. The common
   bits at any switch inside D_L are independent uniform draws
   from X or D_L before fixing the random choices. Restricted to
   the n-t_a free variables of that affine slice, each nonempty
   subset sum has uniform linear part. The expected number of
   zero sums, counting empty, is
   1+(2^(m-1)-1)2^(-(n-t_a)). Multiply this count by
   2^(b+1-t_a) to get the formal candidate list size for that
   slice, by rank-nullity on the free variables. It is an integer
   also when the exponent is negative. Summed over slices the
   expectation is <=2^(b+1)+2^t_a. Add each switch's formal total
   divided by this bound to the Section 4 potential on both
   extensions, using the corresponding selector length in each.
   The same linear tests implement conditional expectations;
   the total stays O(n). Inconsistent assignments are disabled
   by the compatibility circuit. No other check is needed at
   those extensions.

For k<=a take X,D,Y as before, and use the exact middle row
equations of Section 3 in both regimes. Now r+2<=.0201 n
eventually, and H_2(.0201)<.143. The three leading exponents
as fractions of n before the 8200 b allowance are at most
.475+.143, .992 and 1-.144+.143. The last is .999. This fits
the same bounds in Section 5 with no change to the final price,
verification, finite exceptions or comparison.

The end-slice saving should not simply be counted a second time
in the middle. If t_u+u>a, the direct Section 4 expectation on
the formal list has an extra term bounded by 2^(k+t_u-a),
in addition to 2^(k+b+1-u). In contrast to the two extensions,
these entries still pay for the degree test. For k=n and that
estimate the exponent t_u-a must therefore leave room for the
entropy of the test as well as the routing overhead.

## 7. A local version of the signal condition

**Additional author corollary.** Let a witness be split into any
number of consecutive intervals. At each boundary let all n
current wire functions belong to D=X+Y. For each interval, the
span of D with the wire functions occurring inside **that interval**
may have up to floor(n/50) extra dimensions, discarded before the
next interval. This local condition alone suffices when
k<=floor(.85 n). For larger k also require, for p=a in both
directions and p=u in the forward direction, an initial portion
in the respective direction with these two properties:

* the cumulative span to that point has dimension <=n+1+p+r;
* its intersection with D contains >=p independent directions
  modulo the starting frame.

The portions may be chosen separately. No bound on the number of
intervals enters the cost. The compiler does not need these cuts.

**Proof.** Compute the ambient D row test by taking all degree
<=r+2 vanishing equations exactly as in Section 3. To see it
suffices, apply the defining-variable proof independently within
each interval, starting and ending at the prescribed affine
expressions of the boundary wires in D. Include both the
dependent-product checks and the end-wire equalities for that
interval. Eliminate its <=r formal variables before passing to
the next interval. Every resulting equation belongs to the space
computed on true rows. Conversely, satisfying them all forces
successive evaluation across the common boundary values, hence
y=P(x) and a true D row. There is no degree sum across intervals.

For k<=floor(.85 n), take X,D,Y directly; .85+.143=.993 leaves
the required slack without selectors. For larger k, an initial
portion in the statement has a circuit with <=p+r ANDs for its
cumulative span, by retaining only independent products from the
starting frame. The direct input parts use <=2(p+r) bits and
the intersection hypothesis leaves p masks as required in the
selector proof. Apply Section 6 unchanged. All compiler choices
are functions of the table, so this is not a prescription to
release or use private intermediate wires. It does not show
that a general short word has the required visible boundaries.

## 8. Finite checks

[Script](check_visible_rank.py) and [raw counts](visible-rank-results.json).
Check the three entropy inequalities with integer powers: for
H_2(i/d)<a/c compare d^(dc) to 2^(da) (i^i (d-i)^(d-i))^c,
dividing exponents by a common divisor first. All selector slack
and price comparisons use exact rationals. For a four-bit
Toffoli table with one extra row coordinate, check all 1,024
two-bit linear addresses on the five ambient bits. Of the 930
independent lists, 300 lose different ranks on the two slices.
The formal counts and compatibility checks match all 3,720
buckets. For the end calculation mix a row from X with a row
from D_L, checking all 512 choices with one and with three
selector bits. The mean formal list sizes are 11/2 and 10
respectively, including the negative-exponent case. These check
linear identities and prices, not an asymptotic existence claim.
