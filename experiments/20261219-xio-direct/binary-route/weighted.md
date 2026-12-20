# Q36-Q37 audit and directed patch lengths

20 December 2026. **Keep, partial.** Proof review and unconditional
reductions for [December B](../plan.md), N=2^n, any fixed polynomial
source bound, positive same-wire NCT, rightmost acts first. The
object here is [Q35](../local-matrix.md)'s entire scalar program
on h bits, n/4<=h<=n-3, not uniformity on a fiber. The [array](array.md)
and outer handoffs have separate dependencies. No external premise,
numerical feasibility result, or kernel construction is asserted here.

## 1. Audit

**No blocking gap found in [Q36](../reblocking.md).**

* In Section 1 take u_j=C^j u_0 as a bound at round j, using a
  common integer C large enough for padding and all conversions.
  Interpret the lower bound on u_0 as (log2(n+2))^6. Then
  r=floor(log_C(n/u_0)/2) tends to infinity even when n/u_0 grows
  very slowly. The coupling uses a bound for **every** pair in
  the current bit fiber of the scheduled size. Its marginals are
  the actual successive transforms with fresh coins. Neither a
  common coupling of the entire fiber nor a way to compute a
  maximal coupling is needed. A computational bound in place of
  the statistical one would not justify this coupling argument;
  [Q38](../rescale.md) takes a separate route.
* The Q35 marker uses log layout length O(u_j+log^4(h+2)), and
  its transport overhead leaves a uniform 2^(h+o(n)) path bound
  because u_j<=sqrt(n u_0). Thus N^2 is safe throughout. The final
  matrix tree uses the same fixed-size multipliers and designated
  bit as Q35; the rebuild output is again a whole-product program,
  not just an acceptance predicate. The eventual padding fits
  since h>=n/4. Use the fixed finite full-table conventions of SC.
* The glued coupling, lazy switch and stopped quadratic potential
  are valid, including unbounded overshoot. For p>=N^(-a) the
  active bound is <=8 N^6/(p T)<=8 N^(-4); the upper exit has
  probability <=N^(-2). On upper exit continue both marginal
  chains to the public time T, charging that whole event as a
  failure; do **not** make the actual algorithm stop there.
  Uniform negligible TV error per step adds at most twice T
  times that error for two runs. Self-loop mass in (36.1) is
  unnecessary given the extra laziness.
* The pair support lower bounds, patch normalization and disjoint
  couplings in Section 3 work. For a closed-neighborhood proposal
  the edge lower bound need not equal that of the clique kernel;
  positivity inverse polynomial in N suffices. Section 4's prefix
  refresh is correct at the restricted scope. The offset survival
  calculation concerns a surviving *boundary*, not an equality
  for the TV distance.

**No blocking gap found in [Q37](../patch-certificate.md).** The
two-slot star description follows from involutivity and the actual
support convention; a right letter not allowing contraction cannot
be a leaf. The flows have total mass |J| rather than one. They may
split atoms with the same resulting layout but different update
indices. The 24+8 names bound suffices: for distance <=2 a single
intermediate is enough, and otherwise the return through X,Y costs
at most three. The second, explicitly labeled prescription for
(37.1) is the safe one: count all extensions on exactly u fresh
ordered names, then multiply by binom(H-r,u). Using the falling
factorial on already sorted supports without this convention could
double count. Averaging is legal because **costs are fixed** while
averaging (jointly averaging a length and its flow is not valid).
Strict p0>0 is handled correctly by the elimination and midpoint
rule; eventual extraction gives a common polynomial exponent.
The finite test is for this local design, not all possible global
couplings. The next sections enlarge the design without assuming
that the original test succeeds.

## 2. A real, directed version of Q36

**Proved.** Replace unit distance by shortest directed path length
in the component, assigning possibly different real costs in the
two orientations. Use both arcs of every original edge. Normalize
all costs into [1,N^b] for a fixed nonnegative integer b. Assume
updates preserve components and the product on every tape. Write
K for a macro-step, not including a final half-hold. For every arc
x -> z of cost w assume

    K(x,z)>=p>=N^(-a),    E dist(X',Z') <= (1+rho) w              (W1)

for some coupling of its two rows, fixed integer a>0. The expected
cost need not be bounded by dist(x,z) on a redundant expensive arc.
Set

    A=N^(4+b),    T=N^(a+10+2b),    0<=rho<=p/(2 A^2).

Then Q36 Section 1 follows with the same uniformity requirements on
samplability and sizes. In particular **unit-spaced distances are
not needed**, and a small positive excess is allowed.

**Proof.** Glue along a shortest directed path, giving expectation
at most (1+rho)d where d=dist(x,y). For d>0 let z be the next vertex,
so dist(x,z)=w and dist(z,y)=d-w. Mix half the glued transport with
half the common hold at (x,y). Swap mass p/2 from pairs (z,v)
against p/2 of the hold, replacing them by (z,y),(x,v). There is
enough of both, and for **any v**

    dist(z,y)+dist(x,v) <= d-w+w+dist(z,v).

Thus the new coupling has expectation <=(1+rho)d and a designated
mass p/2 at distance d-w<=d-1. It is not necessary to check whether
the old coupling already moved the distance. Use common updates
after coalescence.

Stop the analysis at zero or >=A. For V(d)=A^2-(max(A-d,0))^2
the tangent at any active d is an upper bound everywhere. On the
designated downward mass its loss is w^2>=1. Therefore

    E Delta V <= 2(A-d) rho d - p/2 <= -p/4.

This works even if d is arbitrarily close to A. Starting at
d0<=N^(2+b), the upper exit probability by T is now bounded by
V(d0)/A^2<=2 N^(-2) using the stopped **V**, not the distance.
The active probability is <=4 V(d0)/(p T)<=8 N^(-4). This gives
the required N^(-1) whole-root bound with ample rounding slack.
The weighted path need not be computed by the sampler.

**A further relaxation.** For rho=0 one may first prove the
nonexpansion part for a kernel L with zero transition probabilities.
If each oriented edge can be followed by <=s successive L steps,
each with probability >=r0, then K=((I+L)/2)^s has the required
edge mass >=(r0/2)^s and is nonexpanding. This follows by padding
with holds and reusing glued couplings. It suffices that s is
polynomial in N and s log2(2/r0)=O(n). For instance clique edges
can be metric edges even when updates only move between center and
leaf in either direction. A fixed number of steps with lower bound
M^(-O(1)) also works since log M=o(n).

## 3. A finite joint design with varying lengths

Here is one **proved reduction**. It allows context, directional
asymmetry, a geometric bias along the list, and slow polynomial
profiles. Feasibility is unresolved. The parameters below are fixed
integers independent of n: radius R>=0, period l>=1, polynomial
degree D>=0, access length s>=1, and slope bound c>=0. One can
take R=D=c=0, l=s=1 to try just type-dependent arc lengths.

Use the Q37 paired cliques. Take public M a multiple of l with
log2 M=Theta(u_j) at each rebuild, large enough for Q35. Thus
M dominates every fixed power of h and log M=o(n), uniformly.
A context at position i comprises slots i-R through i+1+R with
end markers for missing slots, and i modulo l. Require:

1. A conditional stochastic row on the legal pair replacements,
   depending on this context. Each probability is a polynomial
   of degree <=D in v=i/M, with coefficients to be chosen. Select
   position i with probability proportional to mu^i.
2. A positive directed cost for each nontrivial legal replacement
   of the form lambda^i W(v), with a separate polynomial W of
   degree <=D for each context and ordered replacement. Both
   mu,lambda lie in [1-c h/M,1+c h/M], eventually positive.
   The cost labels are invariant under renaming address indices;
   the order of the two vertices need not be exchangeable.
3. There is a common number 0<theta<=1. At all tested sites
   theta<=W(v)<=1. At fixed surrounding context every directed
   clique edge has a path of <=s replacements **at that position**
   each having conditional probability >=theta. Require stochastic
   rows and access for all contexts, including truncated ones.

Specifying these conditions and the transport below on continuous
interior position intervals is intentional. More precisely, for a
marked i with 2R+2<=i<=M-2R-2, test every residue and every real
v in [(2R+2)/M,1-(2R+2)/M]. Use (v+k/M) for offset k and the
corresponding residue. For the other i in 1,...,M-1 use their
exact end offsets and contexts. Require the site conditions at all
sites used by such tests. With D=0 there is no continuous-profile
strengthening. The constants at the two ends are public because
M mod l is fixed. These interval tests cover every actual site.

**Local test.** At an oriented discrepancy at i use
J={j:1<=j<M, |j-i|<=R+1}. Outside J the row contexts agree, and
an identical update leaves **the assigned cost** of the edge
unchanged. Inside J include all slots from i-2R-1 to i+2R+2,
clipped to the list. Use paths changing pairs at J only, keeping
the other context slots fixed. Compute costs with lambda^(j-i)
instead of lambda^j. Use Q37's two marginals with each term at j
multiplied by mu^(j-i). Require

    sum flow * directed patch distance
         <= W_input(v) sum_(j in J) mu^(j-i).                     (W2)

The three-step route back through the inputs still exists, but
may no longer be cheapest. Each patch route is a valid route in
the full graph with the omitted common factor lambda^i. Multiplying
back by this factor and the position normalization, and adjoining
the common updates, proves the nonexpansion part of (W1) for one
step. This also explains why weights with context require enlarging
J: updates disjoint from the two changed slots can change a cost.

**Finite distance computation.** Fix the address names used in the
two patch outputs, and, for convenience, the input patch pair and
the two proposed replacements. Quotient the patch state graph by
permutations fixing these names pointwise. Each edge of the quotient
records a realizable transition and its type, with parallel edges
allowed. Every quotient route lifts starting at the first output:
move the representative edge's tail to the current labeled vertex by
a permutation fixing the named indices, and use its head as the next
vertex. The target orbit is a singleton. Conversely any route projects
with its costs preserved. The quotient distance is therefore exact.
Positive costs allow a simple shortest path **in this quotient**.
Its order is bounded independently of h for fixed R: to enumerate
vertices and arcs only the fixed names and two more patch states'
worth of names are needed. All these finite orbit lists stabilize
once h exceeds that name count. This avoids any assumption that
weighted geodesics use only three updates. The procedure works for
arbitrarily large cost ratios.

**Finite equations.** With invariant lengths fixed, one may impose
address-renaming symmetry on probabilities and flows. If using the
path support condition, averaging preserves a previously positive
path with a possibly smaller common threshold (at worst divide by
h!); there is no preset lower bound on theta. One can instead just
seek invariant designs. We do not average unknown lengths together
with their flows. Use the labeled coefficients of Q37 for all sums.
For each fixed patch there are finitely many quotient path types:
express its distance as the minimum of their costs, using branches
or auxiliary variables. Divide out the common geometric factors as
in (W2). Only bounded powers, possibly negative, of mu and lambda
remain. All tests are now finite Boolean combinations of polynomial
signs over the reals in H=h and t=1/M, with a fixed number of real
quantifiers. Denominators of known sign may be cleared. The common
design parameters are existential, before the universal interior
v and the separate existential flows. This is **not** claimed
linear when lengths and probabilities are both free.

## 4. Why joint design remains effective

**Claim.** For the fixed template of Section 3, feasibility even on
an unbounded sequence of the scheduled (h,M) gives a uniform bounded
poly(N) construction for every sufficiently large scheduled (h,M),
with length ratios and reciprocal transition bounds polynomial in
N. This is a finite decision test, not advice about a sequence of
real solutions.

**Eliminating a real quantifier.** Here are details to avoid an
assumption about the complexity or the arithmetic of real witnesses.
It suffices to eliminate one existential variable X in a Boolean
combination of signs of finitely many polynomials f_i, treating
the other variables as parameters. Use complementation for universal
quantifiers. Branch on vanishing leading coefficients, keeping zero
and constant polynomials separately. With no nonconstant polynomials
there is nothing to test. Otherwise let P be the product of the
nonconstant ones. All attained sign patterns occur at the two
tails or at real roots of Q=P P': a bounded interval between
successive distinct roots of P contains a zero of P' and signs are
constant in its interior. Tail signs are given by leading terms.

For each product g of the f_i with exponents 0,1,2 we can compute
the sum of sign g over **distinct** real roots of Q by finitely
many sign branches. Form the symmetric bilinear matrix

    (u,v) -> trace of multiplication by g u v on R[X]/(Q)

in the power basis, using ordinary polynomial division. Its signature
(positive minus negative squares) is the stated sum. Indeed the
coprime real primary factors give a direct sum by polynomial Bezout
identities. At a real root of multiplicity m the multiplication
trace is m times evaluation, by the basis of powers of X-root.
The form contributes sign g at the root. At a conjugate nonreal
pair of multiplicity m, complexifying gives the two corresponding
triangular multiplication blocks; their trace on real elements is
2m times the real part of evaluation at one root. The resulting
form factors through the complex evaluation plane. It is zero if
g vanishes there; otherwise the real two-by-two form Re(g u v)
has determinant -|g|^2 and contributes zero signature. Higher
nilpotent directions in both cases are null. Compute signature
by congruence elimination: choose a nonzero diagonal pivot, or
if all diagonals vanish use a sum of two basis vectors with
nonzero cross term. Stop at a zero matrix. This uses only rational
operations and sign tests on each branch.

For a sign s in {-1,0,1} the indicators for 0,+1,-1 are 1-s^2,
(s^2+s)/2,(s^2-s)/2. Multiply the desired indicators and expand;
the preceding sums give the number of roots with each sign
pattern. This decides the existential condition. Clearing branch
denominators with their signs tracked yields a finite Boolean
combination of polynomial signs in the remaining parameters.
Iteration proves the needed elimination. For fixed template the
expression tree can be enormous, but is fixed. With rational inputs
of B bits each branch test costs poly(B) bit operations.

**Eventual signs.** For a nonzero polynomial in H,t use its
lowest nonvanishing power of t, then the leading H-coefficient
there. The other powers cannot change the eventual sign since
1/t=M dominates every fixed power of H. Thus after eliminating all
quantifiers every test stabilizes uniformly over the schedules.
This proves the subsequence assertion for feasibility.

For the quantitative bound, append theta>=e and absolute values
of all global design parameters <=1/e, with e>0. Keep e free
while eliminating the remaining variables. For each feasible
(H,t) the augmented system holds for all sufficiently small e.
In the finitely many resulting sign tests one may substitute e=t^B
for one fixed sufficiently large integer B: take B larger than
all t-degrees after denominators have been cleared. The lowest
e-power with a nonzero coefficient then dominates, with ties
decided by the t,H order just proved. Hence the augmented design
exists with theta>=M^(-B) and parameter magnitudes <=M^B.
No bound on the magnitude of the proof-only flow witnesses is
needed. These arguments use actual real solutions at each size,
not an assumption they are rational functions.

**Effective sampling.** Bisect the bounded box of global parameters,
keeping a closed half still satisfying the quantified test, until
all widths are <=2^(-n^2). The number of parameters is fixed and
there are O(n^2+log M) bits of precision. The preceding elimination
works also with rational box endpoints as extra parameters, so
these nonemptiness tests are uniform and bounded. There is a
*single* exact feasible design in the resulting box in the sense
that one can fix one witness for all comparisons, not that it is
unique. Use deterministic tie choices. Evaluate the polynomial
probabilities at the midpoint. On the actual sites v in [0,1]
the error per labeled entry is <=(D+1)2^(-n^2). Clip negatives to
zero and normalize on allowed choices only; the denominator is
eventually >=1/2 since there are poly(h) choices. This loses
O(poly(h) 2^(-n^2)) in TV. The ratio between the midpoint and the
exact mu is 1+O(2^(-n^2)), so the position weights and their
normalization add O(M 2^(-n^2)) in TV. Sampling the resulting
rational rows by cumulative rounding on the n^2-bit grid costs
at most another (M+poly(h)) 2^(-n^2). Rational powers through M
have poly(N) bit complexity. Arbitrary rounding tapes still give
legal product-preserving updates. The flows, lengths, and actual
couplings are never used by the sampler.

Finally the ratio of largest to smallest geometric factors is at
most exp(4 c h) eventually for either base, by |log(1+x)|<=2|x|
at |x|<=1/2. Thus costs can be rescaled to [1,N^b] for a fixed b,
and each access step has global mass at least

    M^(-B) exp(-4 c h) / (M-1).

With s fixed Section 2 applies with some fixed a. Its polynomial
number of calls times the sampling error remains negligible in N.
Only the exact design needs to satisfy (W2). If the design or a
rounding check fails for finitely many sizes, use the common finite
SC convention; the eventual sign bounds are effective from the
finite tests. This completes the reduction.

## 5. Growing context without symmetry

The small positive tolerance from Section 2 gives a stronger
size-by-size result. Now allow

    R = O(n/log(n+2))

and separate **labeled** rules and costs for each actual position
and each context there, without orbit symmetry, period or profiles.
Use uniform pair positions, the same J and patch as in Section 3,
and direct conditional mass >=p0=N^(-a0) on every legal choice
for some fixed integer a0>0. Use no geometric factors. Fix b as
in Section 2. Costs need only lie in [1,N^b]. Require the exact
local inequalities (W2) with the actual directed costs, i.e.
total cost <=|J| times the input arc cost.

**Proved.** For all scheduled sizes suppose these inequalities
are feasible in either of the following settings:

1. The costs are given rationals and the common conditional
   stochastic rows are unknown.
2. The stochastic rows are given rationals meeting the direct
   support bound, and **all** the contextual directed costs can
   be unknown reals.

In either case there is a uniform bounded poly(N) construction.
Here given means computable from the public parameters in this
time, including bit lengths. One can try a deterministic menu
of poly(N) given arrays, needing feasibility for just one.
The algorithm can also accept approximate certificates; it is
not a decision procedure for exact feasibility. No assertion
about an unbounded subsequence is made at growing R.

**Size.** Since |A_h|=O((h+1)^2) with an absolute constant, even
the number of fully labeled patches, including positions, is
M (h+1)^O(R+1)=poly(N). One can include all proposed outputs
and enumerate the actual patch graphs. Shortest path costs are
computed by relaxing edges through paths of at most the graph
order; on pairs of interest they are <=3 N^b via the two inputs.
No graph on *full* layouts is enumerated. The cost label of an
edge e consists of position, context and replacement; the same
label can occur in many larger patches.

**Tolerance.** Put a=a0+2, A=N^(4+b), p=N^(-a), and
tau=p/(4 A^2). Eventual M<=N and conditional mass >=p0/2
suffice for (W1). It is enough to get total patch cost

    <= |J| w_e + tau                                               (W3)

for every marked edge, because averaging in the other positions
introduces excess <=tau/(M-1) and w_e>=1. All tolerances used
below are inverse polynomial in N.

**Elementary linear oracle.** For the given-cost case use the
variables of Q37 for every labeled row and every flow (flow
marginals are unnormalized by |J|). With rows also given, one
can just use the flow variables for one patch. Variables belong
to [0,1] since each flow entry is bounded by one marginal.
Write inequalities a_j x<=b_j, splitting equalities. With d
variables, take an integer L>=1 bounding all Euclidean row norms,
e.g. (4 N^b+2)(d+1). For requested additive accuracy delta>0,
start at zero. If any inequality is violated by more than delta,
subtract delta a_j^T/L^2 and clip coordinates to [0,1]. For any
exact feasible point each step decreases squared distance to it
by at least delta^2/L^2, by expansion and coordinate clipping.
After more than d L^2/delta^2 such steps exact feasibility is
impossible. Thus either return a point within delta in every
constraint or certify exact infeasibility. Fix all ties. Rational
bit lengths stay polynomial: each step adds fixed rational
increments with polynomial bit lengths and clips, over polynomially
many steps. This oracle needs no real optimization assumption.

**Repair.** Take delta to be the minimum of p0/4, 1/4 and the
positive upper bound given by

    delta (1+9 N^b(d+M)) <= tau.

Normalize each approximate rule row to sum one. It changes by
at most delta in l1 and retains mass >=p0/2 on every legal
choice. For already given rows no normalization is needed. The
nonnegative flow has each of its two marginals within
E=(d+M)delta in l1 of the desired labeled marginal, counting rows
with multiplicity over J. Trim surplus rows then surplus columns;
at most 2E is removed since the first trimming cannot increase
any column. Fill remaining deficits by coupling them arbitrarily:
the two target totals are |J| and the mass to add is <=3E.
Each new entry costs <=3 N^b. Together with the original budget
violation <=delta this proves (W3). Thus case 1 produces actual
rows meeting the sufficient bound. Round sampling only at the
end as in Q37.

**Finding the lengths in case 2.** Run the same oracle on just
one patch at a time with the given rows and current costs. Use
tau/2 instead of tau for the repair tolerance. Start **every**
label cost at one. With current shortest distances, test exact
budget |J| w_e + tau/2 for the marked label e. An approximate
success after repair gives (W3). On certified infeasibility raise
just w_e by tau/(2M) and restart the scan of patches. Abort that
menu entry if a cost exceeds N^b.

To see why this works let w* be **any** exact feasible assignment.
Inductively w<=w* componentwise. Increasing costs can only increase
the cost of every route and hence every shortest distance. If
the current test fails, even the feasible flow at w* must cost
more than |J| w_e + tau/2 at the current costs, so

    |J| w*_e > |J| w_e + tau/2.

The increment preserves the induction. There are polynomially
many labels and at most 1+2 M N^b/tau increments per label even
on a failed trial. A completed scan at unchanged costs proves
(W3) simultaneously. No metric witness has to be supplied or
computed exactly. This argument uses **fixed kernel marginals**
throughout; it does not permit optimizing a different kernel for
each marked edge. Neither case gives unrestricted simultaneous
choice of the two arrays at growing radius.

## 6. Smaller contexts and short jointly searched lengths

For a joint search over short invariant arrays take l=s=1, c=D=0,
and

    R=R(h)=o(log(h+2)/log log(h+4)).

Use the full contextual rule and J of Section 3, but prescribe
positive invariant directed costs, scaled into [1,N^b], of
poly(N) rational bit complexity and computable in bounded poly(N)
total time. This replaces the normalization W<=1 there. Use no
position dependence except end markers. First require a
given inverse power N^(-a0) as a lower
bound on each conditional legal probability, for fixed a0. The
test is now for **each** size, without a subsequence inference.

**Proved.** If the tests are feasible for all sufficiently large
sizes, this also suffices. The common rule and the transport flows
are found in poly(N) time even by elementary enumeration. To see
this let k=R+1. Orbit counts for O(k) slots, with O(k) distinguished
indices, are at most

    exp(O(k log(k+1))) = h^o(1).

Indeed choose each support from O(k) names, recording one of a
fixed finite number of tables, and record the marked positions.
The same estimate holds in the distance quotient with O(k) fixed
names. Compute weighted distances there by relaxing one edge at a
time through paths of at most the quotient vertex count, not by
listing all paths. Extension counts in Q37 can be formed by the
same labeled enumeration; all costs and counts have poly(N) bit
length. Thus both the number of variables and the number of rows
of the **linear** feasibility test are h^o(1). With stochastic
rows and the two marginal constraints the feasible set is bounded
and closed. If nonempty it has a point with a full-rank set of
active rows: otherwise move along a null direction of the active
rows up to a new tight constraint and repeat. Hence enumeration
of subsets of rows and rational elimination costs
2^(h^o(1)) poly(N)=poly(N). Fix one solution by public tie rules
and round only its sampling as in Q37. Since M=2^o(n), the edge
mass and length conditions in Section 2 follow. One can even
try a deterministic menu of poly(N) such metrics.

**Joint search corollary.** For this smaller radius it suffices
that a feasible invariant pair of arrays exists with strictly
positive costs and strictly positive probabilities on legal
replacements, where **either** the costs **or** the probabilities
are rationals of <=sqrt(h) bits per orbit label. The other array
may be real and no quantitative lower bound need be supplied.
Neither array is given to the algorithm.

Here are the precision details. For short rational costs, patch
distances use sums along simple quotient paths, of length h^o(1).
The orbit extension multiplicities have O(k log h) bits. Maximize
the minimum transition probability in the bounded linear test,
including it as a new variable in [0,1]. It is positive at some
vertex if feasible with strict positivity. Indeed at a maximizer
every two-sided feasible null direction of the active rows is
also objective-neutral; use the same move to a new tight constraint
as above. After row denominator clearing and determinant expansion,
vertex bit lengths are h^(1/2+o(1)): there are h^o(1) variables
and coefficients per row, and coefficient bit lengths are at most
h^(1/2+o(1)). Rescale the short costs to minimum one.

Conversely fix short rational probabilities and any real feasible
invariant lengths. For each marked patch choose a minimizing
vertex of the orbit flow polytope with these fixed marginals
**without** its cost inequality. Such flows are rational with
the same h^(1/2+o(1)) bit bound because the possibly real
objective does not enter the active rows. For each output pair
type fix one shortest quotient route at those lengths. Keeping
these flows and routes now makes every cost inequality linear in
the length labels. The resulting coefficients still have at most
h^(1/2+o(1)) bits by the same counts. Normalize the sum of length
labels to one and maximize the minimum label. This bounded linear
system has a positive optimum, with a vertex satisfying the
same bit bound. New shortest routes can only help relative to
the selected routes. Rescale to minimum one. This argument uses
the selected flows and paths for existence only.

Thus try all invariant rational lengths of <=h^(3/4) bits per
label, normalized to minimum one, and use the exact linear test
with conditional lower bound 1/N. The number of trials is at
most 2^(h^(3/4+o(1))), the weight ratio is eventually <=N, and
the preceding bounds guarantee success on the stated class.
This does not cover simultaneous unrestricted real precision at
growing radius.

## 7. Dummy bits and no rate for length growth

**Q36 Section 5, added during review.** This also checks out. Use
a fixed positive integer D>4/c. The root marker is the single
constant block, so its H-bit version admits the h-bit path, padded
on the right. One must assume the local compiler works on those
layouts at the scheduled log lengths, not merely on the original
SC depth class at a larger parameter. Taking H=Dn makes the
variation <=N^(2-cD) before common specialization, which preserves
correctness and cannot increase TV. The time exponent may depend
on D. No whole-fiber computational amplification by coupling is
being used.

**A weaker length condition suffices.** In Q36 Sections 1 and 5
one need not have an explicit linear recurrence for the logarithmic
length, or even a known rate of convergence to zero after division
by n. Suppose instead that every sequence of public input lengths
with log length o(n) leads to common output log length o(n), with
the stated correctness, variation and common polynomial time bound
on these sequences. For Section 5 impose this closure at v=o(H)
on the required padded layouts. As before all bounds must apply
uniformly over the input pairs at each such size. Use this same
map repeatedly, or require these properties for each fixed stage
of a uniformly computable schedule with a common time exponent.

Run n stages. At each stage cap work and coins at a fixed polynomial
above the common bound, and program length at 2^floor(h/2).
Verify syntax and the whole-product table against the preceding
program at every real address, after any common specialization.
If the call is out of range, times out, is too long or fails
verification, retain the previous program. This is a common
stochastic map of the previous program and public data alone.
Keep actual internal lengths and do the final public padding only
once. Use the usual finite convention if the initial length already
exceeds the cap. No intermediate program, lengths or fallback
indicators are published.

For **any fixed k**, all first k stages have common subexponential
lengths by ordinary finite induction. Eventually no guard fires in
them, since h>=n/4 and the bounds hold on every tape. The Q36
coupling gives TV <=N^(-k) after them (or adjust k for a different
fixed power). All later stages, even if they do not have a useful
comparison bound, cannot increase TV: keep common inputs together.
They cannot spoil correctness either. Since k is arbitrary this
is negligible in N. The algorithm need not identify the useful
prefix. This covers nonlinear growth such as v -> ceil(sqrt(H v))
for v>=1. A fixed positive fraction of H is not such closure.

**Padding the drift allowance.** Apply the same dummy-bit idea to
(W1) for a macro-step on H-bit layouts, with costs normalized to
[1,L], p^(-1),L<=2^O(H). It suffices that, for some fixed c>0,

    rho L^2 / p <= 2^(-c H).

Indeed take D>10/c, H=Dn, A=N^4 L and T>=N^10 L^2/p. Then
rho<=p/(2 A^2) eventually; d0<=N^2 L by the **short real-bit
path**, and the two stopped bounds of Section 2 are unchanged.
Use public upper bounds on L and p^(-1) for the time, the actual
constants in the analysis. The work is still poly(N) for a
2^O(H)-time kernel. Here the kernel must preserve the product on
**all H-bit addresses**, and meet the local transport conditions
on all edges needed by the glued couplings, not just the real-bit
root path. The output reader specializes extra bits as in Q36.

**Boundaries and remaining task.** The switch in Section 2 works
also when z=y and at d arbitrarily close to A; at d=0 use the
common update instead. With R=0, unit weights, mu=lambda=1 and
direct access the local inequalities specialize to Q37 on the
scheduled large lists (one may include the finite two-slot test
as well). A clipped patch is never required to update an absent
pair. The first open step remains a feasible local rule or a
different nonexpanding update. In particular neither free directed
lengths nor the small allowable positive excess in (W1) proves
feasibility. No conclusion is drawn from any fixed finite example.
