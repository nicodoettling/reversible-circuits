# Q212 coupled blocks: main proof check

21 December 2026 on 146675c with direct drafts.
[Q212](../coupled-blocks.md), [Q211 review](q211-audit.md),
[contract](../plan.md). **Keep at stated scope.** Proof and
source read, not a rerun or independent implementation.
No blocking error found. In particular neither lossless
restriction nor stabilization implies a bound on search nodes.

## 1. The cut and the lifted path

* With s=max(2,ceil(n/4)) and n>=4 we have s<=n-2, so every
  toggle has a spare. Allocate all addresses of a controlled
  vector first; then toggle the triangular part in reverse
  order so the lower coordinates really are original bits.
  The representation as an additive kernel followed by a
  triangular map is closed under products and inverses:
  reindexing an arbitrary table by an invertible map of S
  just gives another such table. The order and generator
  counts in Section 1 follow. The cost uses truth tables
  read from elements, not the length of a generator word.
* P_i,S_i are commuting normal subgroups of L. The two
  sides of any viable cut state admit **all** cross-splices
  within that state. Conversely even one legal cross-splice
  gives equality modulo P_i S_i, by comparing its left and
  right differences with the originals. Distinct states
  therefore have disjoint continuation sets.
* For old representative c and new d, if the current
  element is c p, p in P_(i-1), then the required update
  on the right is in S_(i-1). It commutes with p, so
  c p h in d P_i iff h in c^(-1) d P_i. This proves
  (212.4) without commuting c through h. The **direction
  subgroup**, not necessarily the coset representative,
  is supported at block i. In particular h may change
  future coordinates; the block read here is c_i h_i.
  Splicing a fixed l to the successive cut representatives
  yields such increments and realizes l from identity.
* After lifting, the two supports share the tag kernel.
  Trivial intersection is no longer true, nor needed.
  Both are full preimages and still commute; index and
  allowable-edge projections are unchanged. Any desired
  lift of a final product is obtained by adjusting the
  last increment by a kernel element (m>=1). Tags of cut
  representatives must not be accumulated again. This
  accounts for redundant generators and coincident lifts.

## 2. Module, precision and order

For q=2^e, D=q/2, the update on (s,M,z') is linear:
replace M by M(h_i) M and z' by z'+s D tag(h).
This composes correctly even for s not a unit. The edge
closure is by the direction generators first, then the
coset representative, then the fixed r_i c_i action with
no tag. Splicing allows the same maps on every entering
column. Induction therefore gives the exact module, not
just an upper estimate. Each strict addition at least
doubles its size. The ring pivot rule, including the
annihilator row for a nonunit, suffices; no field division
by an even pivot is implicit.

At scalar one and prescribed matrix the tag fiber is an
affine binary set. Subtracting two lifts of even a single
path supplies the full difference kernel. Thus a surviving
element keeps every tag, and a proper tag restriction
reduces the projected group. In fact every binary tag is
attainable before filtering, by multiplying the named
generator lifts for its nonzero positions. This also
justifies comparing the dimension with the generating
list length before the next pass. Projection of the
intersection gives a coset and the fixed r goes on its
left. Recomputing a generating list is legitimate.

For Section 5, a nonzero (r+1)-minor necessarily uses v;
subtracting B x in that column changes no determinant at
rank r, and gives divisibility by 2^e. The indicated e
dominates log2(p!) strictly. At rational rank r, on an
invertible r-minor with determinant 2^a u the correction
to the coefficients has 2-adic valuation at least e-a>=1.
It preserves their parity and solves every row because
restriction to those r rows is injective on the column
space. Clearing odd denominators modulo any 2-power
proves stabilization. This argument is specific to the
fixed d and coset; there is no nonnegative lifting step.

In the reordered pass, inserting the singleton and then
contracting adjacent factors is linear **on the tensor**,
also if the insertion joins two intervals. The scalar and
tag copies are not multiplied together. There are at most
b+1 factors at the temporary cut. Reachability of subsets
with the two caps is independent of the order used to
reach them; one predecessor suffices. The tied monomial
example first imposes all pair equations because individual
weight-two inputs isolate a monomial. The whole allowed
coset then solves the target, so the subsequent width
example is about representation, not a necessary traversal.

## 3. Extraction

An index-two split has two children and log group order
drops by one along either, not on the entire unexpanded
tree. The stated node cap is essential. The direct bound
for m blocks covers at most n 2^s singleton toggles per
block including the triangular part, and the padding
and fallback leave every tape exact. Independent retries
of a table-only trial of success >=N^(-C) give failure
at most exp(-N) at the stated repetition count. The
deterministic successful result or this conditional
amplification gives the desired whole-output comparison
with the finite conventions of the contract. No such
general success estimate is established in Q212.
