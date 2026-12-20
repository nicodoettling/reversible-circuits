# Q26 Section 5: count audit and two outer-space extensions

20 December 2026. **Keep, restricted. Author check.** I find no
blocking error in [Q26](../two-charts.md) Section 5. Use [December
B](../plan.md), N=2^n, a fixed polynomial source bound, rightmost
acts first, positive NOT/CNOT/two-control Toffoli with the stated
wire conventions. The only synthesis input used here is Q26
Section 4, also [rooted.md](rooted.md) Section 6. The comparison
is on complete words, not uniformity in a fiber. No additional
premise. Neither a witness word nor its split is used on the
table-selection branch.

## 1. Count and distinct controls

Fix rational 0<lambda'<lambda<1, k=floor(lambda n), m=n-k.
Use chronological order for all splits. With weights 0,1,2
the maximal prefix and then maximal remaining suffix of capacity
m each have weight at least m-1 **if a middle remains**: each
rejected next gate would overflow and weighs at most two. This
also covers a zero-weight run next to the boundary, which the
maximal part must swallow. Hence the remaining weight at total
<=3m-2 is <=m, giving at most floor(m/2) middle Toffolis. For
empty middle no lower bound on either removed part is needed.
The rounding loss two is real for this three-bin argument: at
odd m, 3 floor(m/2)+1 gates of weight two total 3m-1 but do
not fit. This is not a claim about their synthesis.

For either outside segment read from its exterior end, a unit
translation on a never-controlled wire commutes with every gate,
including any number of writes to that very wire. Reversing
the last segment is legitimate because every letter is an
involution. Thus it suffices to have <=m **distinct** control
wires in each outside segment, independently, and only the
middle Toffoli count above. With free wire permutations count
distinct *tracked* indices: move the unit labels with those
permutations, deleting each live label the first time its
current wire is a control. The undeleted labels propagate
exactly as predicted. Counting fixed physical controls without
tracking would not justify the permutation variant.

Middle differences follow the linear parts of all affine gates
when the two predicted control differences at every Toffoli
are zero. The <=m scalar constraints leave dimension >=k.
In the first middle chart the two chosen families of colors
commute with this free action of 2^k translations, so the rooted
count is <=N/2^k. Enumerating all pairs of k-subsets costs at
most N^2 trials. Section 4 then gives poly(n) N/2^k letters,
including alignment and repair. The linear exponent gap absorbs
the polynomial and six spare positions at length
2^floor((1-lambda')n). The stated 1.425 n-O(1) example follows
by taking lambda=1/20, lambda'=1/25; the non-NOT count follows
from weight <=twice that count and lambda<2 delta/3.

## 2. A bounded-rank exception to the control count

For an outside segment F in exterior-to-middle order form in
the **proof only** the matrix D of the two predicted linear
control rows at each Toffoli, on the original exterior bits.
Ignore Toffolis and NOTs in updating the predicted linear
part, but apply the CNOTs and wire permutations. Every vector
in ker D goes through F as a translation by the induction
above. The same definition on the middle permits the more
general bound rank D_middle<=m.

**Sufficient condition.** Fix an integer r>=0 independent of n.
On each exterior separately suppose there are k+r positions
I on which the corresponding column submatrix D[:,I] has
rank <=r. Positions may be in any basis from a public
poly(N)-size list, including Section 3 below. The algorithm
accepts any set I with
|I|-rank D[:,I]>=k and rank D[:,I]<=r. For k+r<=n these
formulations are equivalent: trim a larger set or pad a smaller
one, since each added column raises rank by at most one.

For each candidate basis enumerate all I and all r by |I|
binary matrices M. For each kernel of dimension >=k retain
the first k independent vectors by fixed elimination, embedded
on I in that basis. At most N^(r+1) trials per basis suffice.
The restriction's row basis padded by zeros occurs in the
list, so one candidate lies in ker D. Test the actual rooted
count for all pairs, not the unknown matrix condition.

One simple bound for r=0 is obtained by scanning backwards
from the middle end of F with an initially empty marked set.
Add both controls of each Toffoli. At a CNOT add its source
**only if its target is marked**. Transport the set backwards
through wire permutations. The resulting set contains the
column support of D by substitution of linear forms. Thus
<=m final marks suffice. This ignores arbitrary CNOTs outside
the dependencies of the predicted controls, including CNOTs
on many different wires. The rank version additionally allows
cancellations and dense shared dependencies.

For example in a bank I of k+1 wires, accumulate their parity
by CNOTs into one bank wire. Allow the subsequent Toffoli
controls to use that wire but no other bank wire, and any
wires outside I. One may use arbitrary affine processing on
the parity wire and the outside wires, and arbitrary Toffoli
targets. The restricted predicted rows all lie in the span
of the one parity, despite every bank wire having been a
control and potentially every exterior position being marked.
The r=1 rule applies. A bounded number of such independent
parities works as well. This is a sufficient family, not a
uniform discount for every CNOT.

## 3. Bases from the endpoint table itself

There is a different way of allowing unrestricted exterior
affine changes under a measurable concentration condition.
For each orientation Q=P or P^(-1), and each binary output
mask l, compute the linear space

    V_l(Q) = {a : l(Q(x+a)+Q(x)) is constant over x}.

Closure follows by telescoping the two differences; zero
belongs. All spaces are obtained by scans of the known table.
Fix constants j,r. Enumerate intersections V of at most j
such spaces, including the empty intersection. For each V
enumerate all subspaces of codimension <=r in V by listing
r linear forms in a fixed basis. If dimension >=k take a
canonical k-subspace, or complete a basis to use in Section 2.
This costs N^O(1+j+r) per side. As always verify by T on the
whole graph. Neither the masks nor the bases are supplied.

**Guarantee.** Suppose A is a g-dimensional space of directions
passing through F1 as translations, g>=k. Let W be the span
of target directions of the Toffolis of F3 F2 propagated by
the subsequent affine linear parts. Then

    dim W <= t2+t3,       A <= V_l(P) for all l annihilating W.

Indeed F3 F2(z) is its affine part plus a sum of the propagated
directions times the actual gate predicates. Subtract at
z=F1(x) and F1(x+a); the affine difference is constant for
a in A and the remaining difference lies in W. Thus if some
at most j of these masks give an intersection of dimension
<=g+r, the list contains a k-space inside A. The same argument
on the inverse orientation uses the first two pieces in
reverse and t1+t2 in place of t2+t3. The two sides can use
different sufficient conditions. In particular with one
mask and r=0 the full space of its constant-difference
directions suffices whenever it has dimension g. This rule
does not require a fixed outer coordinate system, and it is
unaffected by arbitrary invertible affine changes at either
exterior end: masks and direction spaces transform bijectively.
The candidate ultimately accepted need not equal any witness
space. No claim is made that the intersection dimension
condition follows just from the number of available masks.

**Scope.** These additions preserve the deterministic zero-gap
conclusion and public length on their respective classes by
the same table test and synthesis as Section 1. Use Q26's
verification, fallback and finite conventions, including the
n=1 parity exception. Constant or affine mask functions give
the whole direction space and do not by themselves imply a
passing graph. The count with unrestricted CNOTs and no
additional structure remains unresolved.
