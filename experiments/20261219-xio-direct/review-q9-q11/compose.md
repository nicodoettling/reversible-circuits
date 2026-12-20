# Composition: audit and a rank budget for local multipliers

2026-12-20. **Keep, partial.** I find no blocking error in
[compose](../binary-route/compose.md), SHA-256
`e5ee9805f0a491ccea50c38e871e81da6923dcb1abcc4f58a156329c476043b6`.
I do **not** close its unrestricted fixed-D question. Sections 2-5
give an unconditional fixed-saving extension. It allows unrelated
local circuits on many sets that need not be found, and upper
layers of unbounded gates with arbitrary intervening XOR under a
condition on how their activation patterns are distinguished.
The costs concern the actual deterministic [December B](../plan.md)
compiler on known tables. No new premise or experiment is used.

## 1. Critical check

* **Lines 70-129.** In the greedy column order, multiplying a skipped
  term by a disjoint monomial preserves the leading comparison:
  overlaps lower degree, and among the remaining terms the same
  zero positions are changed to ones. The downward-closed fraction
  argument gives the rank inequality in the right direction. The
  last ceil(1/(6 eta)) binomial ratios give the claimed geometric
  sum: (1-exp(-1))/6>1/10. The window fits also when eta shrinks,
  since all the widths in this check are polylogarithmic for fixed
  D. In (3) the kernel is of restriction to S_0, not to S_1.
  A fixed independent row set restricted to its surviving *rows*
  stays independent; no independence of hit events was needed.
* **Lines 131-173.** For the final level,
  20 eta r^(D-1)=20 L/1024 < (ln 2)L/16. The enlarged number
  of tests compensates for this cost in (4). Conditioning on prior
  polynomials leaves the new tests fresh. Current-operand local
  errors suffice since at the first incorrect gate its operands
  are still correct. Shared XORs introduce no fresh error. The
  number of AND/OR gates, not the number of paths, gives the union
  charge. The final T times floor(h^(3/4)) is h^(13/16+o(1)),
  below d*-d eventually, even for the shrinking eta.
* **Lines 175-257.** Separation is inside the current R and a
  single Z stays fixed during one block. The quantifiers work:
  different points may use different U, because the actual solve
  removes the union of all their possible supports. A later
  witness layer is used only after its earlier covered points
  outside Z have been removed. On actual stalling one may keep
  R unchanged hypothetically. Ordered selection costs at most
  cubic in the number of retained pairs above the feature cost.
  At x=eta/2 the entropy deficit is at least eta^2/(2 ln 2),
  so (6) has slack. At the Q21 interface use the public layout
  check of [balanced](../binary-route/balanced.md): it is the
  separate restrictions (C1), not the large pooled truth table,
  that inherit the original circuit bound.
* **Lines 259-371.** I checked the dependencies against P7,
  publisher/charts-v1.md Sections 3-7 in the uncommitted
  campaign/xio-pairing-free-20261219 at base 1172f72 pinned
  at compose:261-266; see also [my P7 check](parallel.md).
  Full slot strings still use positions outside the common
  address. The coarse key is independent of the bucket for a
  fixed record before chart selection. Distinct triples have
  two independent differences on each side. The normalized
  objective gives both upper bounds with factor two, not zero
  overflow. At capacity two the XOR of two distinct x labels
  identifies their differing positions; use the first in the
  actual sorting order. Endpoint sorting still compares original
  labels including retention, not just the retained sublist.
  Compare the complete block action with the ideal sweep using
  **true** offsets. The 2M bound is per affected block, regardless
  of the number of tags therein. Bi-invariance of disagreement
  count gives 2M Z3<=256mN/M. The parity-corrected residual is even
  for n>=4. All polynomial exponents in this variant can be held
  fixed; b/2=chi n/96-O(1) absorbs their logarithms.

One precision point on the proposed shortcut: a polynomial correct
on a subset of large H_d-rank alone is not enough. Removing that
subset can leave H_d unchanged. The following proof counts a
subspace of the **kernel** on survivors instead.

## 2. A fixed-saving multiplier criterion

Work on each affine h-bit restriction F independently, over F2.
Write V_j(S) for restrictions of degree <=j polynomials to S;
H_j(S)=dim V_j(S). Fix A>=2, B=32(A+2) and **constant**

    eta=1/(1024 B),   chi=eta^2/4,   d=floor((1/2-eta)h),
    d*=floor((1/2-eta/2)h),    s=floor(eta h/1024),    a=d-s.

**Sufficient criterion, proved below.** At the start of each block
on a nonempty residual R, allow a family of binary polynomial
filters W_i of degree <=s. Let S_i={x in R: W_i(x)=1}. No point
of R belongs to more than mu<=2^(eta^2 h/1024) of these sets.
For each i have a subspace U_i of V_a(S_i), with

    sum_i dim U_i >= 2^(-eta^2 h/128) H_a(R).                      (7)

For each u in U_i, on its support in S_i require an ordered label
rule of at most J layers, J=2^o(h) with a fixed public upper
bound. In each layer use polynomial pairs P,Q of degree <=d*-d.
On support points not covered earlier each pair satisfies P F=Q;
cover when P=1, with eventual full coverage there. Different u
may use different rules. There is no bound on the number of pairs
per layer. The filters, spaces and rules are for existence only.
Their choice may change with R.

Even the following weaker degree convention works: instead of
bounding the degrees of P,Q, require that both **products**
uP,uQ have degree <=d*-s on S_i, including the zero values off
the support of u. In particular for one layer it suffices to
have u F in V_(d*-s)(S_i), using P=1,Q=F. This does not require
a small-degree approximation to any gate, or even to F itself.

**Proof.** Run J rounds of the actual public solve (5) on the
successive residuals. For each fixed i,u multiply its rule pairs
by W_i u. Take polynomial representatives of the two products
on S_i before multiplying by W_i in the weaker convention. Both
degrees are <=d*. They vanish off the required support in R.
By induction, after j rounds all points of that support covered
in its first j layers have gone: the next multiplied pairs are
valid on the entire current residual. All these inductions run
in parallel because every round removes all hittable points.
Nothing about the individual rules is printed.

Let R' be the survivors. The spaces L_i of zero extensions of
U_i to R are in V_d(R) by multiplication by W_i, and vanish on
R'. For L=sum_i L_i choose dim L evaluation points giving an
injective evaluation map on L. Each L_i evaluates injectively
there too, hence its dimension is at most the number of chosen
points in S_i. Summing charges each chosen point at most mu
times. Consequently

    H_d(R)-H_d(R') >= dim L >= (sum_i dim U_i)/mu.                  (8)

This is the advantage of localized multipliers. There is **no**
factor equal to the number of filters. In particular an exponential
partition can use an independent argument on each part.

The proof of compose (2) gives H_a(R)>=exp(-20 eta s) H_d(R)
also here: the smallest index in its ratio window is still
>=h/2-1.25 eta h. Thus (8) removes at least fraction

    exp(-20 eta s) 2^(-eta^2 h(1/128+1/1024))
        >= 2^(-eta^2 h/24),

since 20/(1024 ln 2)+1/128+1/1024<1/24. Use
ceil(2^(eta^2 h/16)) blocks, more than sufficient to reduce
the initial rank <=2^h below one. This includes stalling by the
same hypothetical-continuation argument as compose.

Each round keeps <=h+1 pairs by the deterministic conditional
expectation in compose Section 4. With C the total number kept,
the whole five-state length is at most

    poly(h) M_(d*) C^3
      <= 2^((1-eta^2/2+3 eta^2/16+o(1))h) <= 2^((1-chi)h).

Indeed the first accepting pair rule is an XOR of disjoint clauses,
each using a balanced AND of depth log2 C+O(1) above whole products.
The parity conversion is linear, with identity or the prescribed
5-cycle on all states, rightmost acting first. All solves, choices
and checks are bounded poly(2^h); no search for a witness cover.
With the condition for both endpoint orientations, compose Section 5
gives public length 2^floor((1-chi/200)n) on the original wires,
the same finite conventions and exact fallback, and identical words
for equivalent qualifying inputs. A known polynomial bound can
replace a 2^o(h) round bound; alternatively absorb any fixed
subexponential J by a slightly larger common round cap, e.g.
2^ceil(eta^2 h/14) total rounds: 1/2-3/14>1/4 still gives
the final bound. All asymptotic witness budgets here are uniform
over the restrictions at a given size.

The same calculation permits a **fractional** cover: assign weights
lambda_i>=0 in the existence argument, use the weighted sum in
(7), and bound the sum of weights through any point by mu.
The evaluation-point proof of (8) then charges lambda_i for
each incidence. These weights are never needed by the algorithm.

## 3. Concrete local application

Suppose the full h-bit domain is covered by filters as above.
On each set permit a **different** base circuit of AND/OR depth
two and <=h^A AND/OR gates, with arbitrary XOR as in compose,
plus the upper processing of Section 4
below. Formally these are circuits in the h address variables; they
need compute F only on the indicated set. No enumeration of pieces,
their coefficients, their labels, or their gates is supplied.

On S_i apply compose Section 3 only to the base two layers at rank
degree a. Its estimates hold unchanged: s+r+ceil(1/(6 eta))+2
is eventually <eta h/4, with r=B ceil(log2(4h+4)). Obtain simultaneous
base approximations of degree T=h^(1/16+o(1)), with bad set E_i
of H_a-rank <=H_a(S_i)/4. Take

    U_i={u in V_a(S_i): u vanishes on E_i}.

Its dimension is >=3 H_a(S_i)/4. Subadditivity on the cover gives
(7), independently of the distribution of errors between cells.
On every support the base wires are now exact, even if the
approximations on overlapping cells disagree elsewhere.

For example any partition by paths of unknown polynomial tests
whose **sum of degrees along a path** is <=s gives overlap one:
take the product of the selected tests or their complements.
This includes adaptive affine questions of linear depth and
exponentially many unrelated leaves. No multiplication of
approximants for incompatible paths is needed. A variant allows
only partial covers on a residual: it suffices that the sum of
the local ranks be >=(4/3) 2^(-eta^2 h/128) H_a(R) every time.

## 4. Upper layers by positive certificates, not approximations

Here is a sufficient condition for arbitrary further **fixed**
AND/OR depth with unrestricted XOR. Write AND as the complement
of an OR of complements. Group gates into levels in topological
order. In each level call the OR bits, before any output
complements, its activation pattern. Fix a cell and any preceding
sequence of upper activation patterns. At the next level consider
the possible patterns on just these points. Require:

* Assign the patterns to ordered batches, at most 2^o(h) of them.
  For each pattern v choose <=floor(h^(7/8)) of its one positions
  so that **no different pattern in the same or a later batch**
  is one at all those positions.

Choices and batching can depend on the earlier patterns. No charge
per pattern. A final ordered output as in compose lines 55-65 is
allowed. For a fixed number of levels the product of the batch
counts and the number of final output layers is still 2^o(h).

**Proof.** Order the joint batches lexicographically by successive
level indices, padding the ranges, then by the final output layer.
For a proposed transcript, once earlier upper bits are fixed each
OR operand is affine in the base wires and address bits: all
intervening XORs and complements compose affinely. For each selected
one position choose one operand and multiply these choices over
the transcript. Use all such choices as separate certificates.
After replacing base wires by their approximations this product
has degree <=T times the total number of selected positions.
Multiply it into both members of the final rule pair with all
upper bits fixed as proposed. With D fixed the resulting degree
is at most

    T (D floor(h^(7/8)) + floor(h^(3/4))) = o(h) <= d*-d.

On the support of a local multiplier, a remaining point with an
earlier true batch sequence is already covered. If its patterns
first disagree with the proposal at a level whose actual batch
is the same or later, all previous substitutions were correct.
At least one selected position there is actually zero, so every
product for this proposal vanishes. At the first disagreement an
earlier actual batch instead would give an earlier true sequence.
Thus any nonzero certificate on a remaining point has the correct
pattern throughout. Conversely for the actual transcript one can
choose a true operand at each selected position, and use the
covering final rule pair. This proves ordered validity and coverage
by induction. Empty selected sets use product one. The degree
charges **add** across upper levels; no gate polynomial is plugged
into the next level's approximation.

## 5. Examples and gap

* If each realized pattern has <=h^(7/8) ones, take all of them,
  batches ordered by decreasing weight. There may be h^A gates
  with distinct operands, completely arbitrary fan-in and arbitrary
  sharing. For example many disjoint selector classes can each
  activate a different family of ORs.
* More generally, if some set of pivot positions determines the
  pattern and **only the projection** has weight <=h^(7/8), use
  the same proof on the projection. This includes affine dimension
  <=h^(7/8) of the set of possible patterns by choosing independent
  coordinate columns modulo constants. All nonpivot outputs may
  be dense and used by later gates. These conditions are local to
  the earlier transcript, not global conditions on the wires.
* A useful separate allowance for negative certificates: if a
  level has <=2^p possible patterns and each OR has operand span
  of dimension <=q (q>=1) in the affine functions of the base wires
  after fixing the earlier transcript, one can spend pq factors
  instead of the positive budget, for pq<=h^(7/8), p=o(h).
  Among remaining patterns isolate one by at most p bit queries:
  split on a differing bit and keep the smaller nonempty side
  until singleton. Peel it and repeat (<=2^p batches). A zero
  answer is certified by the product of complements of a basis
  of its operands, and a one by any true operand. Constant gates
  use the empty or zero certificate as appropriate. For a final
  singleton no query is needed.

**Adjustable power.** For any fixed rational 0<epsilon<=1/8
replace 7/8 by 1-epsilon throughout the upper budgets. Set
eta=epsilon/(128 B), retain chi=eta^2/4, and in the base approximation
use r 2^ceil(epsilon L/2) tests at its second level instead of
r 2^ceil(L/16). Indeed 20 eta r=20 epsilon L/128
< (ln 2) epsilon L/2, so the conditional contraction estimates
still hold. The degree T is h^(epsilon/2+o(1)), and the product
budget is now h^(1-epsilon/2+o(1))=o(h). Thus the saving stays
fixed for every such epsilon. In particular at fixed degree of
the size polynomial, the number of patterns separable by this
many positive positions in one batch is at most
sum_{i<=h^(1-epsilon)} binom(h^A,i)=2^o(h); the theorem does
not silently cover an arbitrary exponential pattern range.

The unresolved step is (7) for **unrestricted** upper activation
patterns or another equally cheap cover. Counting patterns alone
does not justify the positive version: on the m co-singletons,
to single out even the first pattern by positive positions requires
all m-1 of its ones. Nor does a pointwise small-error polynomial
guarantee rank-small exceptions. The extension avoids simultaneous
low-degree approximation of the upper wires and can tolerate
exponentially small rank progress, but I have not proved that every
fixed-depth AND/OR/XOR circuit permits this progress.
