# Reusable arithmetic masks for an addressed family

20 December 2026. **Keep, proved at restricted author scope.**
[Checkpoint](issue-checkpoint.md), [December B](../plan.md), scalar
conventions of [the array note](array.md) Section 1. This is an actual
issuer with perfect simulation on its class. No unimplemented publisher
or security assumption is an input. I do **not** obtain unrestricted
SC or a publisher for the full [Q48](../xor-translation.md) or
[Q53](../triple-translation.md) generator.

The reusable tape consists of linear coefficient masks. An arithmetic
record gives two functions P,Q with Q=P T on the current addresses,
where T is the requested bit. The same coefficient samples are used
over *all* addresses and can even be common across rounds and rows.
The new point beyond [the earlier pair construction](balanced.md)
Section 3 is why a short coefficient space suffices: for a bank of
intermediate signals, one can often charge about **half the log of
the number of different joint values**, instead of one factor per
signal. The final processing of the signals need not be low degree.
Different values can even select different further computations on
the live address. Neither values nor intermediate labels are needed
to issue or simulate.

## 1. A direct SC consequence

Let N=2^n, n/4<=h<=n-3 and x run over all h-bit addresses. Fix a
positive integer k and rational 0<alpha<1/k. Suppose there is *some*
tuple Y(x) of Boolean signals of binary degree <=k taking at most
2^(alpha h) distinct joint values. The tuple may have arbitrarily
many repeated or shared subcomputations. Allow the following bit:

1. Perform arbitrary Boolean processing of Y, with arbitrary sharing,
   depth and output degree. This includes any T(x)=f(Y(x)).
2. More generally, for each value y, on the addresses with Y=y
   use its own polynomial-length decision list of tests and answers
   of binary degree o(h), with a default of the same kind. The bounds
   on length and degree are uniform. The choice of list and *all*
   its coefficients can depend arbitrarily on y. The tests and answers
   can use the entire raw address again.

For example k=2, alpha=.48 allows a bank of quadratic signals, possibly
many more than .48h, and unrestricted logic on the bank selecting
different dense affine tests on the original bits. Even for .48h
signals, direct degree counting on a product of all signals only gives
.96h. The proof below uses a feature cutoff strictly below h/2. This
is a sufficient bound, not a separation from other synthesis rules.

Take rational lambda>0 with k(alpha/2+lambda)<1/2 and choose

    k(alpha/2+lambda) < c < 1/2.

There is a bounded poly(N) issuer from the known table producing an
exact whole-product bit program of length poly(n) 2^(H2(c)h),
H2 the binary entropy. Thus any fixed xi<1-H2(c) is available in
SC, with the usual public padding. The product is identity or the
prescribed 5-cycle on all five states; letters are constant or
chosen by one address bit, rightmost acts first. The **entire**
issued program including random masks has the same law for every
equal-function pair, even with both sources, any public tapes and
any number of fresh calls. A qualifying endpoint needs just one
witness, not a witness in each spelling. For shallow scalar sources
use exhaustive verification and their usual bounded direct fallback
outside the class, where no comparison is claimed. Finite small
dimensions can use full tables. This is about the inner scalar
problem, not an unconditional resolution of the outer compiler.

## 2. Issuing the records from one tape

Here and below arithmetic is over F2. Use a public list of D features
on the address domain of size M, each with a whole-product reader of
length <=B. Write V for their span, allowing dependence. Given T,
start with all addresses R. On a round solve for the full coefficient
space of

    P,Q in V,       P(x) T(x) = Q(x) for all x in R.               (I1)

Use the 2D coefficient variables, fixed feature order and canonical
binary elimination. Remove **all** points x where at least one
solution has P(x)=1. This is determined before drawing any tape:
test the basis. Budget S rounds, padding after completion and
totalizing to a fixed failure value if a residual remains.

Take w=ceil(log2 M)+2 and one w by 2D table of fair bits, shared
across the entire issue. Use the prefix of each tape row as the
coefficients of a combination of the ordered solution basis at each
round. At a removable point in its removal round, evaluation of P
is a nonzero linear functional. Thus the w masks miss it with
probability 2^(-w). A union bound over the M points suffices even
with the **same** tape in every round. For correctness on *every*
tape, if a round misses any of its designated points, replace that
round deterministically: fix one combination bit by bit maximizing
the conditional expected number of hits on still uncovered designated
points. Each point has expectation 1/2 if a remaining bit affects it,
otherwise the expectation is its current bit. Each combination
therefore hits at least half the remainder; w combinations suffice.
One can always use this deterministic version instead.

Print only these pairs in round order and read Q at the first P=1.
All earlier pairs having P=0 at that input and this pair having
P=Q=1 is a disjoint first-hit test for a one. Before its removal
round no solution hits that input. Within that round (I1) holds on
the entire residual, proving exactness. Unused records are zero.
This is a linear mask encoding followed by a first-hit decoder, not
an assumption that a coefficient tape determines independent coins
at different addresses.

**Price and simulation.** With L=S w pairs the printed length is

    O((L+1)^3 (D+1)(B+1)).                                       (I2)

Use linear-cost XOR by converting true cycles to a common double
transposition, concatenating and converting back; use balanced
AND via 5-cycle commutators with at most four copies per level and
complements, as in [Q45](../row-transfer.md) Section 4 and
[PS](../review-q9-q11/pooled-slices.md) Section 3. There are L
disjoint clauses each with at most L+1 operands, so (I2) counts
literal copies, not just distinct tables. Cap and pad by the public
bounds. Everything through checking and repair uses poly(M,D,B,S)
resources, apart from producing T. All coefficients, tests, repairs
and tie choices are a deterministic function of T, the public data
and the tape. This is a joint simulator from T alone, even for
correlated tapes across rows. No private values besides the actual
answers are ever needed. In particular there is no step replacing an
expanded random tape while retaining a program that needs its seed.

## 3. Pattern rank without counting all wires

For a finite set A of distinct binary patterns of any common length,
put l=|A|>=1. Let H_r(A) be the dimension of the restrictions to A
of squarefree polynomials of degree <=r. For every real z>1,

    1 - H_r(A)/l <= l^(log2(1+z)-1) z^(-r).                       (I3)

To prove this greedily retain independent monomial columns by
increasing degree then lexicographic incidence order. The retained
family D0 is downward closed. Indeed if a column is dependent, then
after multiplication by a monomial on disjoint variables every
earlier term still comes earlier after square reduction: it has
smaller degree, or it was disjoint too and the same lex order
remains. Thus every superset is skipped. All point indicators are
polynomials, so |D0|=l.

For p=log2(1+z), induction on the number of variables gives

    sum_(S in D0) z^|S| <= l^p.

The two slices at the last variable have sizes a>=b by downward
closure. The inductive bound is a^p+z b^p <= (a+b)^p, since
(u+1)^p-u^p is increasing for u>=1 and equals z at u=1. Use u=a/b
when b>0; empty slices are immediate. Weighting the omitted tail by
z^r proves (I3).

For l<=2^(alpha h) and r=ceil((alpha/2+lambda)h), a fixed z>1
sufficiently close to 1 gives

    H_r(A) >= (1-2^(-kappa h)) l,                                (I4)

for a fixed kappa>0. Indeed alpha log((1+z)/2) -
(alpha/2+lambda) log z vanishes at 1 with derivative -lambda.
The same estimate holds on **every subset**, independent of how
the current residual was chosen. The number of wires is absent.

## 4. Joining different arithmetic readers on different fibers

Here is the more general issuance theorem used in Section 1.
Let U be spanned by m feature functions, not necessarily public.
Only V must have a public list. Suppose on each fiber
Y=y, (I1) with U in place of V clears the fiber in <=s rounds
when applied to its own restricted target. Neither the partitions
nor their readers are supplied. Require V to contain

    U times each product of <=r distinct signals of Y,              (I5)

including the empty product. It suffices that on every nonempty
set A of realized patterns

    l-H_r(A) <= l/(4m),     l=|A|,     m>=1.                      (I6)

Then (I1) on the *whole address family* clears it in
S=4s(ceil(log2 M)+1) rounds.

**Proof.** On any residual, let A be its remaining patterns. At
each y let L_y be the local solution space in 2m coefficients
on the remaining part of that fiber. Form the direct sum of L_y
over A, then impose that each of the 2m coefficient columns, as a
function of y, lies in the degree-r restriction space on A. The
codimension lost in the direct sum is <=2m(l-H_r(A))<=l/2.
Every surviving tuple gives an actual global solution by (I5):
evaluate its polynomial coefficient functions at Y(x), multiply by
the corresponding U features and add. This only proves existence;
the issuer solves (I1) without constructing these tuples.

Projection of the surviving space onto L_y is **onto** at all but
at most l/2 patterns. Otherwise the sum of the projection dimension
deficiencies would exceed the lost codimension, since the space
embeds in the product of its projections. At each onto pattern all
local-removable points are therefore globally removable, however
many addresses realize the same pattern. This is not a rank bound
in which large fibers have been counted just once and then used as
a fraction-of-addresses estimate.

Local residuals only shrink, so a deletion by a global solution
cannot invalidate any earlier local solution on the remaining
points. After s onto rounds for a pattern, even nonconsecutive,
its fiber has disappeared by induction against its own local
process. In a block starting with l patterns, while more than l/2
remain each round charges more than l/4 onto visits against
<=s l available visits. Thus 4s rounds suffice to halve the
population. There are at most M initial patterns, proving the bound.

**Variant for arbitrary final processing alone.** With U the
constants one can use any downward closed family of products in (I5)
having fraction >=1/2+theta of all subsets of the tuple, theta>0.
Its restricted rank on A is >=(1/2+theta)l: take independent rows
on the full pattern cube of size the dimension, and translate by a
uniform binary offset. Translation preserves the space in both
directions by downward closure. The expected number landing in A
gives the bound. Here each L_y is a one-dimensional line spanned
by (1,T(y)). Thus the lost codimension is <=(1-2 theta)l, so at
least 2 theta l patterns disappear per round. Use
ceil((ln M+1)/(2 theta)) rounds. In particular with t formal
signals all products of <=ceil(t/2) suffice at polynomial overhead
for t polynomial: by symmetry this includes at least half the
subsets plus half a central binomial layer of fraction >=1/(t+1).
In contrast (I3) can use far fewer factors for a small joint range.

## 5. Parameters and further compositions

For Section 1 take M=2^h and V all degree <=floor(c h) binary
polynomials on the address. It has a public monomial list of
size D<=2^(H2(c)h) by the binomial bound, with polynomial-length
whole-product tests. For an upper bound d0=o(h) on the degrees
of individual tests and answers take U all degree <=2d0
polynomials, so m=2^o(h). A decision-list entry with test p
and answer q contributes P=p,Q=pq on the as-yet uncovered
points. The default has test one. Each local round removes at
least the next entry's hits, so s is at most the list length
including the default. For processing of Y alone take U to be
the constants and s=1. In either case (I4) implies (I6), and
2d0+k r <=floor(c h) eventually, giving (I5). Now (I2) proves
the claimed price.

Two useful widenings, charging actual coefficients in V only:

* One can have m=2^o(h) **common** polynomials of degree up to
  beta h, beta+k(alpha/2+lambda)<c. They can come from the
  source. For each y choose any linear combination of them as
  the answer, independently per y. Use their actual span as U;
  no need to specify a basis in the release. All their products
  with the chosen Y monomials fit V. This is different from
  charging the entire dictionary of degree-beta h coefficients
  against the dimension deficiency in (I6).
* **Adaptive banks.** On each fiber allow a new tuple Y_y of
  signals of fixed degree k' with <=2^(alpha' h) patterns on
  that fiber and arbitrary Boolean processing of that new tuple.
  The tuple itself may depend on the whole earlier value y.
  Choose 0<c'<1/2 so that H2(c')<kappa and
  c'+k(alpha/2+lambda)<c, where kappa is from (I4). This
  allows a fixed positive c'. Choose alpha'>0 and lambda'>0
  with k'(alpha'/2+lambda')<c'. Applying the one-bank proof on
  each fiber with degree cutoff floor(c' h) gives s=O(h) local
  rounds: that proof works on any subset of the address cube.
  Use the entire degree-floor(c' h) space as U for the first
  bank. Its dimension <=2^(H2(c')h) fits (I6) eventually, and
  the displayed additive budget gives (I5). Thus S=O(h^2)
  works without pooling the ranges of all the second banks or
  paying once per branch. Any fixed number of further banks
  is possible by the same inequalities with smaller positive
  constants. A single truth table and a single final V are used
  in the actual algorithm.

The stated constants are public bounds, not derived from a
particular spelling. One can try several public lists and use
the first successful one in a fixed order, with common padding.
The proof never requires constructing the intermediate pattern
sets, counting them from an unprovided representation, or imposing
independence on the subcomputations.

## 6. Interface, checks and verdict

For an addressed program with public controls as in Q48/Q53, the
same algorithm can be run on the known requested table T computed
from the supplied key and mode. On any pair with the same T and
public inputs, even the *failure* law is identical if a fixed
padded dummy is used on failure. On a class satisfying (I5)-(I6)
the readings are exact provided the feature list and price (I2)
fit the prescribed budget. For a common polynomial number of
bits per address of public controls and a fixed layout, [Q45
Section 4](../row-transfer.md) charges only the sum of row and
column sizes times a polynomial per packed position. The direct
SC application has no extra address controls at all.

For empty residuals no masks are needed. A singleton pattern set
has rank one already on constants. Repeated patterns of extremely
unequal multiplicity are covered by the projection argument, not a
heuristic uniform-address calculation. The half-rank cutoff alone
would be incorrect: on the two one-bit patterns, constants have
rank exactly half, and for T(y)=y no constant solution of (I1)
has nonzero P. For identical tables the same coefficient tape gives
identical ordered pairs through deterministic repair as well. If a
public tape must be chosen before any private values, sample it
first; the matrix multiplying it on each round is defined from T
alone. No PRG replacement is required in this construction.

**First open step.** For general SC no proof supplies a subtable
feature space meeting these coverage bounds for every shallow
source. In particular the entire address itself as the first bank
has k=1, alpha=1 and gives no strict saving in Section 1. Nor have
I established the necessary utility for unrestricted Q48 or Q53.
The actual issuance theorem is restricted and unconditional; no
other security claim or assessment, and no finite experiments.
