# Q93: robust choices and rank after partial differences

20 December 2026. [Checkpoint](affine-residual-checkpoint.md),
[Q93](../affine-residual.md), [December B](../plan.md).
**Keep the restricted reduction.** No blocking issue found. The
three improvements below use only the explicit bit table:

* e exceptional rows cost O(e) extra rank, not O(k e).
* For row-dependent functions missing a constant fraction of
  column directions the rank budget and the size of the function
  tables need not multiply. Even the common basis can be unspecified
  for bounded sums. A more general version only needs rank drops
  after a bounded number of differences.
* With a public linear-size list of directions, exponentially many
  summands per row are possible, together with a further layer of
  Q93 choices inside each block.

These are author proofs of sufficient conditions, not a coverage
theorem for arbitrary polynomial-size descriptions. No primitive,
private description, or hypothesized comparison is used.

## 1. Audit of Q93

**Lines 19-65.** The minimum in (93.1) equals the minimum dimension
of a linear space meeting every coset: take the span in one direction
and representatives in the other. Fix one such W throughout. An
enlargement adds the corresponding representative of W outside U
since a_i is outside U+V_i. This proves the intersection increment,
even if V_i already intersects U or the witness is nonunique.
Selected indices are distinct. Their contribution is at most r
individual offsets plus G(r), and refactoring caps the rank by I,J.
Zero-direction lists, zero residual and repeated predictors work
with the stated pivots. A list of predictors yields all odd-sum
combinations, not all unrestricted combinations. In the submitted
exception argument, e or s added to the witness dimension also
enters G; the rank of the *witness* grows by at most e or s.

**Lines 69-120.** Use a fixed even permutation pair per instruction
and a fixed 5-cycle on true, rightmost acts first. A scan is an
exclusive sum of equality tests, so at most one nonidentity product
survives. Each AND costs a constant number of copies and inverses
by the five-state commutator. For long XOR map the common cycle to
a double swap by fixed products of relabelings and inverses, and
map that swap back to the cycle once after concatenation. Indeed
each nonidentity conjugacy orbit under S5 of either element
generates A5 (or use [array Section 4](../binary-route/array.md)
for the product identities). Relabeling every instruction conjugates
the entire product and preserves evenness. Thus the price is linear
in the sum of input lengths up to poly(h+1) including tests on
the pair. The price reference at Q93:89 is [Q9 Section 6](
../common-affine.md), lines 284-299, **not Section 5**.
Equality on c=O(h) bits, even computed using polynomially many
row scans, costs poly(h+1) I per pattern. More generally keep
polynomial dependence on the actual query length if c is not
O(h). Summing the list sizes suffices. The diagonal example
uses rank subadditivity in the correct direction.

**Lines 122-159.** (93.6) times I+J gives O(2^((1-theta)z))
by rounding. The menu, its prices, indexing and verification must
all be bounded deterministic functions of the endpoint and public
parameters. For z=floor(n/3), eta=theta/4 is in (0,1/8),
z<=(1/2-eta)n and theta z>=eta n eventually. Multiplying by the
n 2^(n-z) requested bits in each direction pays for the constant
programs as well. This is precisely [Q32 (32.1)](../fixed-subcubes.md),
not a per-slice security call. I use Q32 Sections 1-4 with the P7
interface and end-sort qualification checked in [cylinders Section 7](
cylinders.md). No fresh claim about the full array route is needed.

## 2. Additive exceptional-row loss for arbitrary cosets

Suppose some W of dimension <=r meets all but e of the cosets of
Q93. Let G be computed as in Q93 on the full instance. There is
a deterministic polynomial-time choice of residual rank at most

    min(I,J, 2(r+G(r)+e)).                                      (1)

Run Q93 on all remaining rows, starting U at zero each time. Save
this candidate, assigning zero correction on rows discarded in
earlier rounds. Discard **only the enlarging rows** of this round.
Continue until a round has none (allow an empty last round). Choose
the lowest actual rank after refactoring, including the first pass.
There are at most I+1 passes. No parameter r,e or W is needed.

In each round at most r enlargements come from good rows, by the
same intersection argument even with bad enlargements interspersed.
The sets of bad enlargements are disjoint across rounds. For r>0
consider the first T=1+floor(e/r) rounds. If they all occur, one
has <=r bad enlargements. That round costs <=2r+G(2r) on its
remaining rows. Previously discarded rows number <=(T-1)r+e<=2e,
each costing at most one rank. Use G(2r)<=2G(r) by halving an
index set. If the procedure stops earlier, use the last round,
whose remaining rows have zero residual. For r=0, solve a_i in
V_i separately wherever possible and leave the other <=e rows
alone; include this elementary candidate always. This proves (1).
For e=0 the ordinary first pass retains the sharper (93.2).

## 3. A block price independent of the number of row choices

Write b=ceil(h/2), I=2^floor(h/2), J=2^b. All differences and
products of bit functions below are over F2. For 1<=m<=b put
K=2^(b-m), so K divides I. Partition the rows into consecutive
groups of K (fix the high bits). For each group separately select
independent column directions v_1,...,v_m in F2^b. Complete by
fixed elimination to coordinates j=E y+sum_l x_l v_l with y of
b-m bits. Put D_v f(j)=f(j)+f(j+v). For S subset [m] let
D_S be the product of those commuting differences, D_empty=Id.
For each group and S make the K by K table

    M_S(i,y) = (D_S f_i)(E y).

The exact identity is

    f_i(j) = sum_S (product_{l in S} x_l) M_S(i,y),               (2)

since translation by x_l v_l acts as Id+x_l D_v_l. No terms are
truncated. Factor each M_S canonically. Per rank term use a scan
on the K low row addresses and one on the K values of y. Include
the group predicate and monomial, all on the original input bits,
with polynomial overhead for affine substitution. Skip zero
matrices. Section 1 gives whole-program price

    poly(h+1) [1 + K sum_{groups,S} rank M_S].                    (3)

In particular there is no 2^m cost for an inverse per rank term.
All scans, products and inverses are charged. If f is a rank-r
matrix plus a part with D nonzero (i,S) fibers after this transform,
the bracket is at most 1+I 2^m r+K D. Indeed each bad fiber adds
at most one rank inside just its own square. The compiler does not
have to identify any component or any bad fiber.

## 4. Greedy choice with no supplied basis

Here is a general criterion, stated separately per K-row group.
Fix constants d>=1 integral, 0<alpha<=1, and m a multiple of d.
For every subspace H of dimension at most m-d, suppose there is
a distribution on d-tuples V linearly independent modulo H and spaces
W_V of functions on the full J column addresses, dim W_V<=r, such that for
**each** row in this group

    Pr_V[ D_V f_i belongs to W_V ] >= alpha.                     (4)

Here D_V means all d differences. W_V is common to the rows but
may vary with the tuple and H. This is a sufficient combinatorial
property of a finite table, not a computational premise. It is
enough for H reachable in the algorithm. Neither the distribution
nor the spaces are supplied.

**Algorithm.** At stage p=0,d,...,m-d, having chosen p directions,
keep for every S subset [p] the K by J matrix of D_S f on the
**full column domain**. Let A_p be their average rank. Enumerate
all d-tuples independent modulo the current span H, appending one
minimizing A_(p+d), with fixed ties. Only at the end choose E
and restrict columns in (2). The work is polynomial in 2^h at
fixed d: at most J^d choices per step, 2^m matrices per choice.

**Proof.** Fix a current S, and a basis of a rows of its full
matrix. For a tuple V every new subset of directions maps the
row space linearly, so has rank at most a. For the subset using
all d directions let u of these a basis rows satisfy (4)'s event.
Their images are in D_S W_V by commutation, hence the new rank
is at most a-u+r. Under the same witness law for all S the mean
u is >=alpha a by summing indicators. All these assertions hold
at the fixed current stage. Averaging over the 2^d subsets and
then S, the minimizing rule gives

    A_(p+d) <= (1-lambda) A_p + r/2^d,     lambda=alpha/2^d.
    A_m <= K exp(-lambda m/d) + r/alpha.                         (5)

This includes zero ranks; no conditional independence is asserted.
Restricting to E can only lower rank. From (3) the price is

    poly(h+1) [1 + I J (exp(-lambda m/d) + r/(alpha K))].        (6)

The order matters: fixing anchors at intermediate stages could
destroy the period directions, and restarting with smaller row
groups after each split need not preserve the rank estimate.

**Robust form.** At each stage allow even the law of V to depend
on the full prefix, and for each S allow its own space W_(S,V)
of dimension <=r directly for the images D_V D_S f_i. The law
must remain common across S at that stage. Up to e rows per S
may fail the probability bound, with their indices allowed to
depend on S and the prefix but fixed before V. The mean u for
that basis is then >=alpha(a-e), changing the additive term in
(5) from r/alpha to r/alpha+e. In particular e<=2^((1-kappa)b)
is harmless in the exponential application below. This version
can have different residual spaces at every nested choice.

**Concrete application.** Suppose within each group

    f_i = R_i + sum_{a=1}^d g_ia,       rank(R_i)_i <= r.

For each summand position a there is some common basis B_a of
the column space in which each g_ia omits >=delta b directions,
0<delta<=1 fixed. The omitted sets and functions may vary by
row. The bases can differ by group and summand and are not given.
Equivalently each g_ia is invariant under those translations;
no bound on its other dependence is required. With m<=delta b/2,
choose v_a uniformly from B_a outside the span of H and earlier
choices. Conditional on every prefix, at most m-1 basis vectors
are excluded by dimension, leaving >=delta b/2 good out of at
most b. For a fixed row the probability of hitting all d is
>=alpha=(delta/2)^d by successive conditioning. This kills every
summand of that row; take W_V the span of the D_V R_i. This
proves (4). A bounded number of further polynomial factors can
also be allowed: for g_ia times a polynomial of degree t, use
t+1 hits in B_a, since each such difference leaves g_ia invariant
and lowers the polynomial degree. Use d(t+1) in place of d for
fixed t. No independence between different rows is used.

For 0<kappa<1 fixed, take r<=2^((1-kappa)b) and
0<sigma<min(delta/2,kappa/2), m=d floor(sigma b/d).
For large b this is positive and >=sigma b/2. Then (6) is
poly(h+1) 2^((1-theta)h) with, for example,

    theta = min(lambda sigma/(4d), (kappa-sigma)/2).

Use the adjusted d and alpha in the polynomial variant. Thus a
row lookup depending arbitrarily on (1-delta)b column coordinates
can coexist with rank 2^((1-kappa)b), even when their product
greatly exceeds J. The compiler never chooses an affine basis
by searching over all bases.

## 5. Exponentially many summands and nested affine choices

If a public dictionary of <=C b column directions is available
(C>=1 fixed), a different rule permits many more summands.
Include a basis, increasing C by one if necessary before fixing
the parameters, so even empty sums have trials.
Each summand in each row need only have periods of span dimension
>=delta b **among this dictionary**. The coordinate basis is
one example. Let

    m=floor(sigma b),   0<sigma<delta/2,    tau=delta sigma/(16 C).

Allow <=2^(tau b) such summands per row. Try every independent
m-subset of the dictionary in fixed order; at most 2^(C b)
trials. To see the guarantee, in the proof draw m successive
directions uniformly outside the previous span from the dictionary,
and independently include each in S with probability 1/2.
At each prefix, even after imposing earlier misses, at least
delta b-m remaining directions are periods of a fixed summand.
Thus each step kills that summand with conditional probability
at least delta/(4 C). A union bound over the summands gives the
mean fraction of active (row,S) fibers at most

    2^(tau b) exp(-delta m/(4 C)) <= 2^(-tau b)                  (7)

eventually. Sorting the drawn directions only permutes the
coefficients; zero derivatives stay zero under any completion.
Consequently one trial has D<=I 2^m 2^(-tau b). No summands,
omissions, or random tapes enter the table-only minimization.
For r as in Section 4, (3) saves an exponent even with these
many unknown choices when sigma<kappa.

**Another layer.** In addition allow a public base and arbitrary
Q93 row corrections of dimension <=k on top of that decomposition.
Use actual k supplied directions per row, padding with zero.
Subtract the base once. In every M_S apply (1) to the transformed
lists (apply D_S and restrict to E), allowing the compiler to
choose different coefficients per block. The original coefficients
certify feasibility off the active fibers by linearity. On a
block with e_S active rows the output rank is at most
2(r+G(r)+e_S), since linear images cannot increase G. One may
use a common upper bound for these G(r)'s, or local bounds.
Write L0 for the base cost and L for the sum of the k original
direction program lengths on the pair. A conservative total is

    poly(h+1) [1+L0+2^(3m) L
         + I 2^m (k+r+G(r)) + I J 2^(-tau b)].                  (8)

There are (I/K) 2^m <= 2^(2m) blocks. For each transformed
direction use <=2^m evaluations at fixed shifts of E y with
affine substitutions. For each coefficient use a K-entry scan,
then multiply by the block predicate and monomial as in (2).
The selected coefficients need not agree on different blocks:
each block identity is exact before recombination. Formula (1)
is what prevents a k multiplier on the last term. The trial may
be selected on actual total length; the original decomposition
is used only to bound that minimum. For example (8) saves a
fixed exponent for L0+L<=2^(h-kappa b), k+r+G(r)<=2^((1-kappa)b)
and sigma<kappa/6. These are sufficient budgets, not requirements
on a single chosen tuple of private coefficients.

**Range check.** Take h=2b, b divisible by eight. Use a single
coordinate-omitting summand in each row, omitting b/8 among the
first b/2 column bits. Include every such omission set among
the rows. As Q93 spaces take all functions of the retained bits.
Their sum contains every multilinear monomial using at most b/4
of the first half, hence has dimension >=J/2. There are at most
2^(b/2) different spaces. Add a rank 2^(b/2) component whose
rows span the monomials containing *all* first-half variables
times any monomial on the second half (use separate rows).
The coefficients of those monomials cannot be changed by any
of the corrections, so (93.1) is exactly r=2^(b/2). Thus even
G(r)>=J/2. The bound (93.2) alone gives no fixed exponent saving;
(6) does, with delta=1/8 and kappa=1/2. This does not claim
that every run of Q93 is expensive on that example.

## 6. Endpoint consequence and scope

Take h=z=floor(n/3) as in Q93. Apply any of the successful rules
to every coset bit in both directions. For example, split these
live coordinates into a high row address and a b-bit column bank.
After fixing the outside coordinates and the high row-group bits,
each output bit can have a different rank term, different bases
and arbitrary row-dependent omitted coordinates as in Section 4.
Equivalently the conditions can be imposed on a basis of output
masks per coset by the scan in Q32 Section 6. Fixed public menus of
polynomial size in N and coordinate subset search are affordable.
Any uniform fixed positive scalar saving theta<1/2 above gives
eta=theta/4, using smaller rational slack as necessary. By Section
1 the same-wire length is eventually 2^floor((1-eta/64)n) positive
NCT gates, rightmost first. Verification, finite n=0,1 exceptions,
common padding, small-size enumeration and exact fallback are
Q32's. The output on qualifying endpoints is a deterministic
function of the common table, hence has zero comparison gap at
all fresh multiplicities. Total work is bounded poly(N,s) for
the fixed constants. No comparison outside the price guarantee.

**Remaining gap.** Many periods in each row separately need not
give the shared coverage used in (4): e.g. distinct one-dimensional
period spaces with no overlaps can have disjoint nonzero directions.
The proof never transfers marginal period counts to joint coverage
without a common basis, dictionary or a direct (4) argument.
No reason is shown that arbitrary short NCT words admit the rank
drops in (5) or one of the other price tests. The greedy rule can
still run on any such endpoint, with exact cost and action checks.
