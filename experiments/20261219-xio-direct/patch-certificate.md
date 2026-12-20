# Q37. One finite update-design problem for all address lengths

20 December 2026. **Author reduction; this finite instance is
refuted.** See the [four-slot witness](review-q9-q11/patch.md).
The reduction is retained to specify exactly what is ruled out.
Use [Q35](local-matrix.md) and [Q36](reblocking.md) for the scalar
comparison in [December B](plan.md). This removes the quantifier over
large address lengths from **one sufficient construction test**.
It does not assume any new security property. It is not a practical
claim about the size of the test.

## 1. The design problem

Use the Q35 slot alphabet A_h: GL(50,2) tables on at most two of
the h address variables, with redundant indices removed. For a pair
of slots take its two-slot component under (35.1) alone. For this
note make each such component a clique. For example, the nontrivial
components consist of a center (P,I) and the leaves (P g,g) for
nonidentity allowed g with |supp(P) union supp(g)|<=2. Indeed the
right slot of a leaf is an involution; its product identifies its
unique center. Conversely the support condition is equivalent in
the two descriptions because P=(P g)g. Other pairs are isolated.
Clique edges are allowed in Q36.

Seek a common local rule K(a,c) for pairs a,c in A_h^2. The same
rule is used at every chosen position. Require stochastic rows,
zero outside the component, and K(a,c)>=p0>0 throughout it,
including self. On a length M list, choose an index uniformly
among the M-1 pair positions and use this rule. This gives
p>=p0/(M-1) in Q36. In particular we need not impose uniform
stationarity, column sums, reversibility, or fixed relative
weights of the moves.

For each neighboring X,Y, only updates touching the edge need
to be examined. Take a patch of length l=2,3,4 consisting of
its changed pair and whichever one slot on either side is
present. Mark the changed position i; for l=4 this is 2 in
one-based indexing. For l=3 allow both 1 and 2. Let J denote
the pair positions on the patch, all touching that discrepancy.
The local requirement is a coupling of **the two mixtures**
over J with total expected cost <=1. Cost is distance in the
patch clique-edge graph. The original two layouts differ by
one such edge. Each possible output of X is at most one edge
from X, and similarly for Y. Therefore all costs are integers
0,1,2,3. There is no assumption concerning patches joined
through changes outside their boundaries.

For each such ordered patch pair use nonnegative flows

    f_(X,Y,i)(j,c; k,e),   j,k in J,

where c is a proposed new pair at j of X and e at k of Y.
Only allowed outputs are listed. For fixed j,c the sum over
k,e must equal K(X[j:j+1],c), with inclusive indexing here.
Require the analogous marginal for k,e. Require the total
flow times cost, summed over all entries, to be <=|J|. This
normalization avoids division. Different patches have separate
flows but the same K. Holding the outside positions common, and
using identical position and new pair for disjoint updates,
now gives exactly (36.1). Extra positions outside the patch
can only reduce the full graph distance.

## 2. No growing family of feasibility tests is required

**Proposition.** There is an effectively specified finite system
of linear inequalities with coefficients in Q(H), ordered by
eventual sign as H tends to positive infinity. Its size does
not depend on h, n, the source polynomial, or M. Feasibility
is equivalent to existence of the Section 1 designs for
arbitrarily large h, allowing arbitrary positive p0 for each
such h. A positive answer gives explicit rules for **every**
sufficiently large h with p0>=h^(-C) for some fixed C. This
would prove the scalar conclusion of Q36, with its separate
dependencies for the final sampler.

**Symmetry.** Permute the names of the h input positions everywhere
simultaneously. The gate rule, locality restrictions and all costs
are unchanged. Averaging a solution, including all flows, over
these permutations leaves a solution with the same p0. Thus one
variable for each orbit of a K entry and each orbit of a flow
entry suffices. We average probabilities, not independently
relabel slots of an actual layout. The argument is for the local
certificate only and does not impose a symmetry hypothesis on
the target functions.

**Orbit list.** A slot has a support of size at most two and a
finite table on ordered positions. Rename the union of supports
in an ordered tuple to the first r positive integers and take the
least resulting tuple over all bijections of its r names, permuting
the table arguments with the names. This is a complete orbit
label: any bijection on those names extends to a permutation of
the alphabet of positions. Keep the marked pair and update indices
in the label. An entry K(a,c) uses at most eight names. A flow
entry uses X,Y,c,e, at most 24 names. For costs, zero and one are
literal equality and adjacency. Test distance at most two by
enumerating one intermediate patch adjacent or equal to both
outputs. It uses at most eight more names, thus 32 names suffice
for this test. If none exists the distance is three. Consequently
all orbit lists, equality tests and *integer costs* stabilize for
h>=32. Enumeration on 32 names is a finite specification, not
an inference about larger cases from a sample.

**Coefficients.** Keep probabilities and flows per *labeled*
entry, not total orbit mass. For a row or inequality with some
fields fixed, name the r already used positions in a fixed order.
List all extensions required by its sums, treating each fresh
name in order of first appearance as a formal new symbol. For
each pattern using u new names multiply by

    (H-r)(H-r-1) ... (H-r-u+1).                                    (37.1)

One must handle the symmetry of the two arguments of a slot
correctly. A precise implementation is to enumerate all labeled
extensions using the original r names and exactly the additional
names r+1,...,r+u, **all u of them used**, with canonical ordered
supports. Give each such extension coefficient (37.1)/u!.
Indeed every u-subset of the unused h-r names is in increasing
bijection with these u extra names. Its list of extensions gives
exactly the same coefficients after orbit identification, with
table argument permutations as above. This counts even repeated
or symmetric tables correctly. Use u=0 with coefficient one.
Apply this prescription to the stochastic rows, both flow marginals
and the cost constraints; for the latter multiply once more by the
fixed cost of the extension. Inequalities and equalities with no
summation just use one orbit representative. Use p0 as one extra
unknown with the strict inequality p0>0. This specifies the system.

**Eventual feasibility and extraction.** For completeness, a
nonzero rational function has constant strict sign after all its
finitely many roots and poles, determined by leading coefficients.
Eliminate one unknown at a time: separate lower bounds, upper
bounds and remaining conditions by these signs; compare every
lower to every upper, strictly if either bound is strict. An
equality can be two non-strict inequalities. With only one side
present no comparison with the other is needed. This is exact
over the reals for every sufficiently large integer H: all sign
decisions in the finite elimination are then the same, including
identically zero coefficients. It follows that even feasibility
on an unbounded subsequence implies eventual feasibility. For a
positive instance, back-substitute the midpoint of the greatest
lower and least upper (the equal case is necessarily allowed),
or move one unit beyond a finite one-sided bound, or choose zero
when free. Maxima and minima again have eventual rational-function
choices. This proves the equivalence and constructs the rules.
In particular p0 is an eventually positive rational function and
has an inverse-polynomial lower bound by leading terms.

**Cost.** The finite enumeration, arithmetic and elimination are
constant in n, although the constants for 50 by 50 matrices make
literal enumeration unrealistic. Once extracted, the rational
functions at h have O(log(h+2)) bit lengths with fixed constants.
There are poly(h) candidate pairs per position. Approximate
sampling from the resulting rational distribution by rounding
cumulative probabilities on an n^2-bit grid (ordered only over
legal choices) adds negligible TV error and never changes the
product. Since M=2^o(n), p0/(M-1) exceeds N^(-a) for a fixed a
eventually. Thus the same positive certificate would apply at
all rebuild rounds without any uniformity assumption on an
infinite sequence of numerical solutions.

## 3. What is still needed

The [four-slot witness](review-q9-q11/patch.md) now refutes
the system in Section 1. Its Lipschitz bound works for every
coupling of the two position mixtures. The inequalities for the
two ordered choices of elementary additions force each of the
two exit rates to be strictly smaller than the other. This rejects
this patch criterion, alphabet and update family. It does not refute Q36 or rule out
the general comparison. The same method applies at other **fixed**
patch sizes if the allowed update relation has a bounded-name
description and the distance tests have a priori constant-length
paths. Growing patch sizes require separate accounting.
