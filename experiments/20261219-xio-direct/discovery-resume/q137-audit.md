# Q137 single-reader audit and output-sensitive discovery

2026-12-21, role 1, checkout 146675c with the shared draft.
[rectangle-union.md](../rectangle-union.md) SHA-256
a04b61d72eec34135b66e87b857c4759a86d26bea64fb6669162bd786ace809d.
**Keep. No blocking error found.** This is an independent proof
read at the stated scope, not external certification. I take
[Q24](../orbit-copies.md) Section 2 including its D2/D2.1
assembly as an input; I checked that interface rather than
re-auditing those prior-tree notes.

## Frozen claim

Lines 9-54: for the [December contract](../plan.md), N=2^n,
positive distinct-wire NOT/CNOT/Toffoli, rightmost acts first,
every fixed polynomial source bound, accept a deterministic
poly(N) endpoint-only finder of a cover of the endpoint graph
by nonempty *complete* rectangles, paying the sum W of the
two list lengths on each. With W<=poly(n) N 2^(-lambda n),
fixed rational 0<lambda<=1/8, obtain identical verified words
of eventual length 2^floor((1-lambda/1000)n) on passing tables.
The finder in the draft attains 2(1+ln N) times optimum under
its fixed-generator bound. This is not a proof of coverage or
general cover discovery from shortness.

## Checks

* **Lines 14-23, 56-110.** Fixing either endpoint of a nonempty
  rectangle shows that the opposite list is the graph of a
  partial injection by single-valuedness and injectivity of P.
  Minimum-degree deletion uses the *uncovered graph* on the
  current vertex set, not deletion in the complete candidate.
  Before first touching an optimal subgraph all its vertices
  have current degree at least the optimal density; the selected
  vertex has the minimum current degree. This gives the factor
  two. A step removing j edges at remaining count m costs at
  most 2 W* j/m <= 2 W* sum_(v=m-j+1)^m 1/v. Charging the full
  maximal extension instead would not be justified. The name
  set-pairs argument uses minimal generators only. If a witness
  right vertex is isolated, the list can only be a singleton;
  for longer lists the two cross witnesses are different names
  by disjointness on the diagonal. The empty intersection is
  necessary for the full right shore.
* **Lines 112-155.** Summing the area bounds gives the required
  common prefix on both sides, also for unequal bank sizes.
  Each power-of-two piece on one half of g is aligned by a
  permutation of that half's non-guard wires, retaining the two
  index orders. It suffices to send the ordered free positions
  on one half to those on the other; all fixed positions are
  zero after numbering. The half charts are disjoint even though
  their wire splits differ. Undoing them restores everything
  outside the intended matching. Each partial numbering extends
  on at most twice its list size. Fully controlled flips can
  be omitted only in the approximate implementation, at two
  points each; temporary actions do not have to be even. Charge
  all physical uses and inverses. The bound is additive by
  two-sided invariance of permutation disagreement.
* **Lines 157-220.** At a fixed output prefix i, the true source
  for a suffix, when present, is unique and outside the copy
  region. Different suffixes use disjoint stars. Restricting
  the left list by prefix and first disagreement partitions
  eligible occurrences even after translating the output prefix
  to a copy label. Repeated occurrences yield the *same*
  oriented cycle to a power. The source cannot be assumed
  available for an absent suffix. In that case the two conjugated
  helpers stay on disjoint lists and the commutator is identity.
  Otherwise t_(p-t) goes to s exactly at residue t, and the
  common-point commutator gives (s,a,d) with the stated order.
  Composite p is allowed: the valuation of the central binomial
  is a sum of zeroes and ones over powers of each prime, at
  most the exponent in the lcm. Its lower bound exceeds N.
  At p=2n+2 the helper count 2(p-1)+4=4n+6 fits. The OR
  exponent x+y-xy is used only after converting the product
  test to the same triple. Relabeling fixes s by operating on
  copy labels only. O(log n) levels at constant duplication
  give a polynomial multiplier. Discarding redundant rectangles
  can be done by retaining each only when it adds an edge, so
  c<=N, even for an originally longer list.
* **Lines 222-268.** A suffix pair touching an omitted label
  can affect at most the two ideal and two actual endpoints.
  Sum the absolute error budgets before composing across
  prefixes; reused copies need not be globally disjoint.
  With m=floor(lambda n/3), D=2^m, DW<=poly(n) N/D and
  BN/D fits the same budget. Eventually D is divisible by B.
  Exact correction is on an even residual since all printed
  gates and the intended translations are even for n>=4.
  One common reordering per external end suffices. Q24 Section 2
  needs d=floor(m/100) independent translations at price
  poly(n) N/D and subset products at the same rate. There are
  n-m such directions. The second exponent saves at least
  floor(m/2)-28d >= d for large m. The first saves
  lambda n/300-O(1), strictly more than lambda n/1000.
  Public padding and the finite exceptions are consistent.
  No approximate intermediate permutation is passed to the
  exact assembly. Endpoint-only choices give equality for all
  spellings, including unequal lengths and repeated calls.
* **Lines 270-317.** The unused shared positions suffice also
  when some operands already lie in A. Fixing (i,c,e) makes
  every cross pair in the displayed product valid; conversely
  each execution fixes exactly one such transcript. Counting
  (z,c) and (i,r,e) bounds the two charges. At fixed z,u its
  possible triples are bounded by the first multiplicity;
  at fixed r,w by the second, since V2 is invertible. Empty
  rectangles can be discarded. Unique incidence on one side
  gives equal or disjoint neighborhoods on that side. Neither
  general coverage nor cheapness at long lengths follows.

## Extension: only the count of maximal rectangles is needed

In the frozen version the explicit hypothesis is *bounded generator
size*, stronger than just polynomial count in the user's summary.
The latter is enough. Begin with the full right set. For each
new right set Y, intersect with every left neighborhood and
enqueue each nonempty new set once. Every nonempty intersection
is reached, by following its generators; an empty intermediate
cannot lead to a nonempty intersection. Other than the initial
set with possibly empty opposite shore, each Y obtained has
nonempty left common neighborhood X. The original generators
lie in X, so the common neighborhood of X is exactly Y. Thus
each is already the right shore of a maximal rectangle and
every maximal rectangle is found. Fixed polynomial overhead
per distinct right set suffices. Cap the queue size at 1+N^C
for any fixed C to obtain a bounded algorithm on all inputs;
skip overflowing cuts. Q137's density and harmonic proofs are
unchanged. This does not handle arbitrary exponential lists.

## Verification

Python 3.14.4, no randomness or installs:

    python3 -B experiments/20261219-xio-direct/check_rectangle_union.py

The author run reproduced [the record](../rectangle-union-results.json):
512 graphs, 18 overlapping greedy outputs, largest ratio 7/6,
39,321 residue tests and 331,776 four-factor spellings yielding
1,344 permutations. These are small checks, not a proof of the
asymptotic contract. The [separate extension](weighted-support.md)
addresses discovery with a product budget, without bounding the
number of maximal rectangles.
