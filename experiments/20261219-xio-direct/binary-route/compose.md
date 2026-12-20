# Composed tables by rank contraction on every residual

20 December 2026. **Keep, partial. Author proof.** This extends
[the label certificates](balanced.md), Sections 3-4. The compiler
only uses known endpoint tables. The circuits below are witnesses
in a proof, not data sought, supplied, or printed by the compiler.
There is no security premise. Use [December B](../plan.md), not
uniformity of words in a fiber.

## 1. Results

Let N=2^n and h=floor(n/3). Fix integers A,D>=2. For each coordinate
in **each** of the two orientations of the permutation, allow a
binary circuit on the n actual input bits with the following shape:

* At most h^A unbounded AND/OR gates, with at most D on any path.
  Constants, complements, and arbitrary XORs are free, including
  before, between and after all these gates. Gates may be shared.
* Optionally use the ordered output rule below on any of these
  wires, including the inputs. No intermediate wire has to be in
  the span of the input and final output bits.

This includes every fixed-depth polynomial-size AND/OR/XOR
circuit for suitable fixed A,D, with independent witnesses for
the different coordinates. The two results have different prices.

1. **D=2, fixed saving.** The full December B conclusion on this
   class, deterministically with gap zero. For instance, all five
   layers of

       XOR / AND-or-OR / XOR / AND-or-OR / XOR

   can have unrestricted fan-in and polynomial size. A further
   single unbounded AND or OR on any of these outputs also fits.
2. **Arbitrary fixed D, shrinking saving.** Still gap zero,
   exact, bounded polynomial time in N and the public source bound,
   on the same wires. The public length for large n is

       2^floor((1-chi/200)n),
       chi = eta^2/4,      eta = 1/(1024 B r^(D-2)),
       B = 32(A+2),        r = B L,     L = ceil(log2(4h+4)).      (1)

   This saves Omega(n / log^(2D-4) n) in the exponent. For D>2
   this is **not** a fixed positive fraction. Section 5 avoids a
   growing-tuple running-time issue in using such a saving.

The source is any positive NOT, CNOT and two-control Toffoli word
of length <=s(n), a fixed polynomial, with distinct wires and
unordered controls. Count literal gates, rightmost acts first.
All equivalent spellings of a qualifying endpoint give the identical
word; arbitrary joint tests with both descriptions and any number
of calls have gap zero. Length and exactness, but not the comparison
claim, extend to other endpoints by verification and fallback.

**Optional ordered output rule.** Allow <=h^A layers of pairs of
binary polynomials (P,Q) of degree <=floor(h^(3/4)) in the circuit
wires. In a layer every pair satisfies P F=Q on points not covered
in earlier layers, where F is the desired bit. Cover a point when
any P is one. Require complete coverage. There is no charge per
witness pair. Plain output uses (1,F) for a wire F. An OR of
arbitrarily many wires uses (w,w) for each wire w, then (1,0);
an AND uses (1+w,0), then (1,1). This also allows arbitrary
Boolean processing on <=floor(h^(3/4)) parities of intermediate
wires, or a polynomial-length list of such local tests and outputs
when each product of test and output meets the degree bound.
In particular the fixed-saving result permits a polynomial number
of further composition gates of arbitrary depth if their net output
has such a rule, without locating those gates in the table.

## 2. Rank instead of the number of exceptions

Work on an arbitrary affine h-bit restriction, over F2. For a set
R of addresses let H_j(R) be the rank of the rows v_j(x) of all
squarefree monomials of degree <=j at x in R, and put
M_j=sum_{i<=j} binom(h,i). Equivalently H_j is the dimension of
the degree-j-or-less functions restricted to R. It is monotone in
the set, subadditive on unions and zero exactly on the empty set
for j>=0. Set

    d=floor((1/2-eta)h),     d*=floor((1/2-eta/2)h).

**Rank ratio.** For every nonempty R and 0<=t<=r^(D-1), eventually

    H_(d-t)(R) / H_d(R) >= M_(d-t) / M_d >= exp(-20 eta t).        (2)

For the first inequality, retain independent monomial columns
greedily in increasing degree then lexicographic order on incidence
vectors. The retained sets are downward closed. In fact if a
monomial on I is a combination of earlier ones on R, multiply
by any monomial on J disjoint from I. Each term after square
reduction has smaller degree than |I|+|J| or, at equal degree,
is still lexicographically earlier: in the latter case the old
term was disjoint from J too. Thus I union J is skipped. In a
downward closed family the retained fraction in a layer of the
cube is nonincreasing with the layer index, by taking a uniform
set and dropping a uniformly random element. The weighted average
of these fractions through d-t is at least that through d.

For the second inequality let d-t<k<=d. Each of the last
ceil(1/(6 eta)) successive downward binomial ratios j/(h-j+1)
starting at k is >=1-6 eta. Indeed j>=h/2-1.25 eta h eventually,
since r^(D-1)+ceil(1/(6 eta))+2=o(eta h). Thus

    M_k / binom(h,k) >= (1-exp(-1))/(6 eta) > 1/(10 eta).

It follows that M_(k-1)/M_k >=1-10 eta >=exp(-20 eta).
Multiply the t ratios. This proof includes t=0 by empty product.

**One test.** On any S let g_1,...,g_m be polynomials of degree
<=t with at least one nonzero at every point of S. Take G to be
a uniform binary linear combination, and S_i the points of S
where G=i. For every choice,

    H_d(S_0) + H_(d-t)(S_1) <= H_d(S).                            (3)

Indeed restriction of degree <=d functions on S to S_0 has
kernel containing the products G p for p of degree <=d-t, with
image dimension H_(d-t)(S_1) under this multiplication on S.
Each member of a fixed row basis of v_(d-t) on S enters S_1
with probability 1/2. Those that enter remain independent.
Consequently

    E H_d(S_0) <= (1 - exp(-20 eta t)/2) H_d(S).                  (4)

No joint independence of the addresses is used. Importantly the
estimate holds on **every** subset of the original active set,
including the survivors of any previous tests. Merely bounding
the fraction of addresses missed by an approximant would not give
this conclusion.

## 3. Simultaneous gate approximation on any prescribed R

**Lemma.** For every R there exist polynomials for all the wires,
of degree at most

    T = r^D 2^ceil(L/16) = h^(1/16+o(1)),

agreeing with their true values simultaneously off a set E in R
with H_d(E)<=H_d(R)/4. No witness circuit or approximant is
used by the actual algorithm.

Order gates by the maximum number of AND/OR gates on a path up
to and including that gate. Input restrictions are affine. XOR
and complement are performed exactly on the approximating
polynomials, not on independent fresh copies of each operand.
At an OR take its current input polynomials g_i; at an AND
take their complements and complement the result. For the OR
use the polynomial

    1 + product_j (1+G_j),

where each G_j is an independent uniform linear combination of
all the g_i. Use r tests through level D-1, and
r 2^ceil(L/16) at level D. Hence through level i<D degree is
<=r^i, and the final bound is T.

Condition on all earlier choices. The new local error is relative
to the OR of the **current polynomials**. It is precisely the
subset of their active set inside R surviving all tests with
value zero. For levels i<D use t<=r^(D-2) in (4), so that
exp(-20 eta t)>=1/2. For level D use t<=r^(D-1), so that
exp(-20 eta t)>=exp(-20 L/1024)>=2^(-L/16). Thus the conditional
expected rank of each local error set is <=exp(-r/4) H_d(R)
by iterating (4), also for empty active set. This includes
constant and repeated operands. The actual error set of **any**
wire is contained in the union of the local errors, by induction
in gate order. The expected rank of the union is at most

    h^A exp(-r/4) H_d(R) <= H_d(R)/4.

Fix a realization attaining the bound. There is no union charge
over paths through the circuit. The affine substitution can mix
every original input into every slice variable.

## 4. Exact semantic reader

On the known h-bit table F start with R the entire cube. Run
the binary procedure of [balanced.md](balanced.md), Section 3,
with **all** degree <=d* monomials in the h variables. In one
round solve on R for the space of pairs

    P F = Q,      deg P, deg Q <= d*.                             (5)

Remove every point at which some solution has P=1. Retain at
most h+1 pairs covering them, fixed in public order: a uniform
combination of a solution basis hits half the still hittable
points in expectation; fixing coefficients by conditional
expectation covers at least half. After h+1 choices none remain.
Use fixed ties and ordinary binary elimination. The final answer
uses the first pair with P=1, returning Q. Allocate (h+1) h^A
rounds, stopping early at empty R or no progress. On the class
all addresses are removed, as follows.

Group h^A rounds into a block. At its start apply Section 3
on the **current R**. Fix its simultaneous approximations and
exception set E for this block in the proof. Put

    Z = {x in R : v_d(x) lies in the span of the v_d(y), y in E}.

In particular H_d(Z)=H_d(E). For each x outside Z a polynomial
U of degree <=d vanishes on all of Z and equals one at x, by
linear separation. Substitute the approximations in the ordered
output rule, and multiply both polynomials of any pair by U.
Their degrees fit (5), since

    d + floor(h^(3/4)) T <= d*

eventually. In round one these products are valid everywhere on
R: they vanish on Z and use the exact wires elsewhere. In round
i every still present point outside Z covered in an earlier
witness layer has already been removed, by induction. Hence the
products of layer i are again valid on the remaining set, and
cover all its layer-i points outside Z. If a witness layer adds
no point, (5) still considers the pairs for any later layer
already valid there. Equivalently, on hypothetical stalling
continue with unchanged R for the rest of the block.

Thus the new rank at degree d is <=H_d(R)/4. Redo the existence
argument on that new set, **without** carrying any approximants
forward. Initial rank is <=2^h and nonempty sets have rank at
least one, so h+1 blocks suffice. This is why a constant rank
error, not an exponentially small point error, suffices here.

The reader is a word of five-state choices with entire product
identity on zero and the prescribed 5-cycle on one. The list
has polynomially many pairs. Use the XOR of disjoint clauses
"all earlier P zero and this P,Q one." A balanced AND costs
four copies per depth by the commutator rule; monomials and
the ordered tests thus have polynomial overhead. XOR costs a
constant times the sum of lengths by converting each true cycle
to the same double swap, concatenating, and converting back
([PS](../review-q9-q11/pooled-slices.md), Section 3). The
printed cost is

    poly(h) M_(d*) <= poly(h) 2^((1-eta^2/2)h)
                   <= 2^((1-chi)h).                              (6)

Indeed the binomial sum through ph for p<=1/2 is at most
2^(h H_2(p)) by weighting the terms with Bernoulli parameter p,
and 1-H_2(1/2-x)>=2x^2/ln(2) by the second derivative. Here
eta^2 h dominates log h. Solving (5), selecting the pairs and
checking the full products all take bounded poly(2^h) work.
No random choices in Section 3 are made by this procedure.

**Q21 interface for D=2.** One can also use this in the one-J
task on the required toggles, not just for routing directly.
Apply the argument with a instead of h on each of (C1) of
[balanced.md](balanced.md), using the same fixed A and D=2;
the original gate and layer budgets still fit. Take xi=chi/2.
On the lifting event of [Q21](../balanced-pool.md), Section 2,
XOR the 2^u readers. Since u<=5 xi h/256 and a>=h, the resulting
length <=poly(a) 2^((1-chi)a+u) fits 2^((1-xi)a) eventually.
The whole answer is exact. Use the public layout verification
and fixed enumeration of Section 3 of balanced.md; include
failure in the output. The lifting probability is at least
1-2^(-u)-2^(a+u-n)>1/100 with u>=10. These claims are for
the specified qualifying toggles, not arbitrary 6a-bit inputs.

## 5. Deterministic routing even for a shrinking chi

The only external-to-fork input here is the elementary in-place
routing of P7, publisher/charts-v1.md, Sections 3-7, uncommitted
campaign/xio-pairing-free-20261219 at base
1172f728be6dc00b0588a6f7540a22a2a9962d60, source directory in
[the plan](../plan.md), SHA-256
cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77.
See [my earlier check](pooling.md), Section 1, and
[PS](../review-q9-q11/pooled-slices.md), Section 5. Use neither
P7's chart condition nor any of the conditional issuers.

For (1) a tuple size proportional to 1/chi in deterministic
chart selection would not give the stated polynomial time. Here
is a modification using **only triples**, valid also for any
0<chi<=1/4 with chi h/log n tending to infinity and computable
parameters. Take

    b=floor(chi h/16),    M=2^b,    m=n-b,    tag width=2b.

Use the two complete b-bit slot strings in order as the tag;
the first string is the coarse key. At each transition the
common address has m-1 bits, and together with the tag specifies
m-1+2b=n+b-1 positions, independent within each side. The
bucket and dyadic variance calculation of P7 Section 4 is
unchanged: a boundary fixes m non-slot positions, and refining
by the coarse key fixes additional distinct slot positions.
Write V for the sum of squared deviations over buckets and
dyadic intervals, V0=5(m+1)(b+1)N, so E V<=V0.

Count in Z3 the ordered triples of distinct records in the
same transition block **and** tag, summed over all transitions.
Any three distinct binary points are affinely independent, on
both sides since this is a permutation. Under independent
uniform affine bijections the bound of P7 for two differences
gives

    E Z3 <= Z0 = 16 m N^3 2^(-2(n+b-1)) = 64 m N / M^2.

In detail each constrained row of initially independent uniform
matrices kills both differences with probability 1/4. Conditioning
both matrices on invertibility costs <=16 in total. Minimize
the conditional expectation of V/V0+Z3/Z0 row by row to achieve
V<=2 V0 and Z3<=2 Z0. This uses exactly the P7 Section 4
completion counts with two differences, scanning at most m N^3
tuples per row candidate, with rational arithmetic of polynomial
bit length. The objective need not be below one.

Use the PS Section 5 label enumeration at both ends and all
transitions: at least h coordinates on one side are specified,
so keep h as variables and enumerate all other positions on
that side. Insert (6) on each affine restriction to compute
the opposite bits. Check all remaining specified bits and the
tag, producing every fitting record once. The total price per
bank is

    B_lab <= poly(n) 2^(n-h) 2^((1-chi)h).

Use ordinary P7 retained-record tests with capacity **two**
per block and tag. On this capacity the two ranks can even
be obtained directly: odd count gives the sole record by bit
parities. For even count a nonzero vector of input parities
gives two records; the first differing coordinate separates
them in order, and the two restricted parity lists give their
pile bits. Otherwise the count is zero. All choices of the
coordinate can be run in parallel. Above capacity these same
Boolean formulas still define instructions, each event acting
as an even permutation within its block. No correctness of
the formulas above capacity is needed.

For the proof only compare to an **ideal sweep** doing the
ordinary P7 events in true order even when a tag overflows,
including all retained records. Keep the two reserved positions,
global deletions, endpoint sorts and address-specific offsets
computed on the true table identical in both sweeps. P7's
Section 5 motion proof depends on the event order and prefix
discrepancies, not on how many events a single tag has. Thus
the ideal sweep differs from the intended endpoint on at most
poly(n) N/sqrt(M) points by its dyadic discrepancy bound. A
transition block with any overflow contributes at least one
to Z3. At this transition the actual permutation differs from
the ideal on at most 2M states per such block and nowhere else.
The controlled implementations restore temporary wires, so
this statement concerns the complete block action. Hamming
distance on permutations is invariant under left and right
composition by permutations. Telescoping costs at most

    2M Z3 <= 256 m N/M

additional wrong points. In particular no inconsistent local
deletions or rank changes between consecutive stages are used.

Evaluate the actual residual on all N points. At n>=4 it is
even; repair it by P7 Section 3 on the original wires. The
resulting literal count, including endpoint sorts, every
repeated label control, and repair, is at most

    poly(n) (N/sqrt(M) + M^5 B_lab + M 2^(2b) B_lab).

The exponent savings before polynomial factors are b/2,
chi h-5b and chi h-3b. Each exceeds chi n/200 by Omega(chi n)
for large n. This proves (1), with six spare letters eventually.
All chart decisions, checks, and expansions use only poly(N,s)
time. Fix every tie, and pad deterministically with the
five-letter identity and NOT pairs. At n>=2 choose public
length max(2^floor((1-chi/200)n),s(n)+6) with the public
size conventions of P7 Section 7; on a fixed finite prefix
one may enumerate the first spelling through s(n) with this
table. If a reader fails, verification fails or the ordinary
large branch overflows, pad the supplied word instead. No
qualifying endpoint needs this last fallback eventually.
At n=0 emit nothing. At n=1 use the shortest equivalent spelling;
the two parities cannot share one length.

## 6. Scope and first open step

The rank argument includes empty R, constant outputs and empty
AND/OR conventions. On a singleton active set (3) simply
allocates its one rank to the side chosen by G. On the full
cube the first ratio in (2) is equality; the stronger conclusion
for residuals does not assume they are uniform slices. In
routing, even two records of one tag are processed in the true
order. A triple is the first size charged to block repair.

**Proved at author scope:** (2)-(6), the restricted fixed-saving
result, and the weaker length (1) for unrestricted fixed depth.
**Unresolved:** a fixed positive saving for arbitrary D. In
this proof the issue is the degree entering a new unbounded
layer: at fixed eta, (4) pays exp(O(eta t)) trials for
constant contraction. The first level has logarithmic output
degree, which is affordable once more; a further unrestricted
level is not covered at that price. A sufficient next lemma
is the following purely semantic statement. For every fixed
A,D choose constant eta>0 and d=floor((1/2-eta)h). For every
R and each such restricted output bit find **in existence**
a polynomial of degree <=eta h/3 agreeing with it on R
outside a set of degree-d rank <=H_d(R)/2. No simultaneous
gate approximation is needed for this version. Section 4 with
one output pair then suffices. This lemma is not assumed. No
conclusion for general polynomial-length reversible words is
drawn from circuit depth alone without the stated bounds in
both orientations.
