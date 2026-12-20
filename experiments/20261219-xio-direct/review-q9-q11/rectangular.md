# Q46: audit, alternating duals and a recursive rectangular palette

20 December 2026. **Keep the conditional reduction. No blocking issue
found.** [Q46](../rectangular-transfer.md) to SC as in
[Q45](../row-transfer.md) and [December B](../plan.md). Rightmost
action first. Sections 2-4 below are additional sufficient reductions:
no link publications are needed, and fixed per-address bit error
strictly below 1/16 suffices, without any accuracy conditioned on the
keys. They do not construct the missing publisher or take its comparison
as a new assumption. No experiments or assessment of premises.

## 1. Audit of Q46 as written

* Sections 1-2: k=2^floor(b/2) is at least N^(1/16)/2 up to
  harmless rounding; the fixed composition and truncation in Q9
  Section 2 suffice uniformly. The public dependency table controls
  are important: the ordinary evaluator can do each seed lookup
  with k poly(n) letters by disjoint address indicators. This is
  not a description comparison. For (46.3) at a=1 the old vector
  is D^(-1)H(t), the new one H(t); at a=0 they are H(s), D H(s).
  Full ranks imply the stated two invertible minor factors, in the
  order Y_R X_S. The rank comparison only tests the ordinary
  matrix at one address, without the replaced seed. Other rows
  need not be independent for the union bound.
* Section 3: a changed X column first preserves both A v and
  1 v by using A g and g respectively on g v. Once all columns
  have changed, C has private slot g throughout. A changed Y row
  has transpose u^T g^(-1)=u^T g and so preserves its two uses
  with g replaced by identity. This uses involutivity, not symmetry
  of g. At each beta step the partner has its ordinary law:
  restoring W after **each vector** is essential. Other incident
  programs may already use either key; both are supplied. The eta
  introduction needs no t and the removal no s; in each case a
  uniform challenge yields a uniform W conditional on the retained
  key by an affine bijection. Regenerate every other row under that
  same W. No hybrid needs verification, a simultaneous two-column
  comparison, or a revealed unused seed in an eta step.
* Section 4: a selected entry uses two independently computed
  adjacent minor selectors, not a chain of successive selections.
  At most w^(2d) choices per boundary, prefix tests, and all
  selected-entry multiplexers have depth O(log n) for fixed d.
  Above them the factors are d by d, giving another O(log(T+1))
  depth. Converting the formula above packed leaves to whole products
  costs poly(n)(T+1)^O(1), including copies. Each leaf costs at most
  poly(n)(I+J) J^(1-gamma), since the choice and branch are a row
  flag and the tested control is a column flag. Thus h-gamma b+o(n)
  is the log length and every fixed xi<gamma/2 works after padding.
  The 2w(2 eta+2w beta) per move and the two endpoint union bounds
  4ITw^2 p + 4IJT r are valid. At T=1 no change or minor is needed.
  Account for the entire package, packing and external test in the
  enlarged comparison sizes; verification and equal-length fallback
  change laws only at the two ordinary endpoints.

## 2. Remove all C publications (proved reduction)

Pad to odd T>=3. Use **one** d by w panel Z_i of column vectors at
each inner boundary; initially take Z_0=Z_T=I_d. Write

    G_i = B_i for odd i,    G_i = B_i^(-T) for even i,
    M_i = Z_(i-1)^T G_i Z_i .

Publish only the individual bits of M_i. The dual operation is on a
constant private slot table, preserves its support, and satisfies
(A g)^(-T)=A^(-T) g^(-T). At a cut i define h_i=g for odd i and
h_i=g^(-T) for even i. The two private changes are exactly

    G_i -> G_i h_i,          h_i^(-T) -> I .

Change a vector v at that cut to h_i v. The right comparison uses
transvection h_i, and the left comparison uses h_i^(-T), hence its
required vector map is again h_i. **The very same programmed W**
works for both. Both transvections are allowed with the same literal.
Now one move costs at most w(2 eta+2w beta).

For exact inputs use Q46's minor map K on the **transpose** of each
even M. Indeed M_i^T=Z_i^T B_i^(-1) Z_(i-1) implies

    Z_(i-1) K(M_i^T) Z_i^T = B_i

by inverting the two selected square factors and the middle factor
in reverse order. Thus M_1 K(M_2^T) M_3 ... K(M_(T-1)^T) M_T gives
the desired ordered product, with unchanged depth analysis. There is
no extra switch for a link; ordinary moves with A=I still occur.

## 3. Fixed per-address error suffices (proved reduction)

Keep the two comparisons, bounded syntax and length. Require only
ordinary independent vectors on both sides, **no constant types**.
For each fixed legal ordinary slot and each j suppose the probability
of a wrong bit is <=p_0 for some fixed p_0<1/16, over vectors,
columns and fresh coins. No simultaneous-in-j or conditional success
is required. Utility is needed only for the actual root slot types
after the even dualization. Keep the comparison for all path types.

One can score a publication by the bit [whole product=Z], where Z
is the designated 5-cycle, even if erroneous products are arbitrary
in A5. This bit has a constant-copy whole-product program: start with
the variable product P. For each q!=Z take a commutator of the current
word with a fixed conjugate of P q^(-1) chosen to keep the value at Z
nonidentity. Such a conjugate exists by simplicity and trivial center
of A5. Earlier zeros persist. Finally a fixed product of conjugates
and inverses of the remaining word sends its nonidentity value to Z,
again by simplicity. Use canonical total syntax throughout.

Choose fixed rational constants

    0 < D < 1/2,       p_0 < p_1 < p_2 < D^2/4 .

Use panels of a sufficiently large **constant** width w. A panel
occurrence has w ordinary independent vectors. At the two outer ends
share the entire sampled panels, including keys, across all I rows,
and make the actual d by w values available as J-entry column tables.
These panels never change. All inner panels share only their public
columns across rows, as before. Different occurrences are independent
unless identified explicitly below.

**Finite relation.** At a fixed row and address set F_0=I and
F_i=F_(i-1)^(-T) G_i. Then F_i=B_1...B_i at odd i and
F_i=(B_1...B_i)^(-T) at even i. For any panel at position i put
U_i=F_i Z_i for the proof only. Each true edge is U_(i-1)^T U_i.
Call a panel balanced if every nonzero linear functional is 1 on
at least D of its columns as a fraction. This property is invariant
under F_i.

The public calculation uses relations on the finite alphabet of
binary d by w matrices. An edge accepts (L,R) if the relative bit
distance from L^T R to its w by w observed bits is <=p_2. Say a
relation across an interval is good if it accepts its true pair and,
for every accepted pair, column disagreement <D/2 on the left implies
column disagreement <D/2 on the right, relative to the true panels.
This second property is a logical implication, not a requirement to
produce the true internal panels.

For balanced panels and <=p_2 edge error the edge relation is good.
Indeed write alpha,beta for the two fractions of changed columns.
Counting changed-left/unchanged-right and unchanged-left/changed-right
cells separately, the two predicted products differ on at least

    alpha(D-beta) + beta(D-alpha) = D alpha + beta(D-2 alpha)

of the cells. This is >=D^2/2 if alpha<D/2 and beta>=D/2, contradicting
the upper bound 2p_2. The true pair passes. Good relations compose by
ordinary Boolean relation multiplication through a common panel.
Entrywise majority of three relations with the same endpoints is
good if any two are good: every forbidden pair is rejected by both.

**Recursive sampling.** For an interval of length 2 or 3 generate a
chain with fresh interior panels and compose its edge relations. For
length t>=4 split into floor(t/2), ceil(t/2). Three times independently
given the endpoints, create a fresh middle panel and recursively build
both halves sharing that panel. Compose each pair and take entrywise
majority of the three results. Only the two interval endpoints are
shared between trials. No base case uses a single edge with two
already fixed panels.

Here is the conditional probability argument. Fix one ordinary root
row and j. A panel is regular if balanced and, for each incident
slot type and direction at that position (at most two), the expected
edge error against a fresh panel is <=p_1 given this panel's data.
This expectation averages w independent [0,1] functions of the
individual vectors, each of mean <=p_0 before fixing them. For
balance, each functional has ordinary mean >=1/2-eta by testing the
single j output, with independent W and mode. Thus by bounded-sum
tails and a union over the constant 2^d-1 functionals and two sides,
a fresh panel fails regularity with probability <=.01 for large n
and sufficiently large constant w.

Given **any fixed regular endpoints** of an interval, the failure
probability of goodness is <=.01. In the base case, for an edge
with one fixed end, average the w independent column (or row) error
fractions on the fresh side; the conditional mean is <=p_1. For a
fresh-fresh edge partition cells into w cyclic matchings; each
matching uses disjoint independent inputs and has mean <=p_0.
Writing a=1/2-eta-D>0, a sufficient base failure bound is

    2(2^d-1) exp(-2 w a^2)
      + 2 exp(-2 w (p_2-p_1)^2) + w exp(-2 w (p_2-p_0)^2).

Increase w once to make this <=.01. No conditioning on regularity
of the fresh base panels is used. At an internal node a trial fails
with probability <=.01+2(.01)=.03 by first exposing its middle
panel, then applying the uniform conditional bounds to both halves
when it is regular. The three trials are independent conditional on
the endpoints, so failure is <=3(.03)^2<.01. This closes induction
uniformly in T. Independence of errors within a row of cells was
never required.

Finally test the root relation at (Z_0, M Z_T) for the constant list
M in GL(d,2). Except with probability <=.03 both endpoints are regular
and the relation good. Exactly M=B_1...B_T then passes: every other
M disagrees on at least D of the last columns by balance. Output the
required scalar entry with fixed default on ambiguity. Repeat with
2n^2+1 independent full packages and majority only on the scalar.
At each fixed address error is exp(-Omega(n^2)); union over IJ and
retain the original exact all-address check and fallback. No selection
by successful verification is part of the comparison.

## 4. Context, price and the scalar switch

Let K be the number of edge occurrences per recursive package;
K<=3*6^ceil(log_2 T). There are at most K+1 panel occurrences
since the graph is connected. All incidence and repetition choices
are fixed before seeing the row, slot or tape. A path move at i
affects all copies of that boundary, but **no two of those copies
are adjacent**. Switch their vectors one at a time as in Section 2,
including every occurrence of each vector on either side before
restoring its W. In particular a highly reused endpoint does not
cost a joint comparison: the other key and both changing keys allow
regenerating all its other uses, including those in other trials.
For a shared outer partner use its supplied key also in all other
rows and in constructing the outer table. The other end of every
challenged edge remains ordinary and independent. There is no
conditioning on regularity in this argument.

For R=2n^2+1 repetitions a sufficient one-output gap bound is

    2^(h+o(n)) R [2 w (K+1) eta + w^2 K beta]
        + 2 I J exp(-Omega(n^2)).

Here beta denotes the local comparison gap, not the column distance
in Section 3. Include O(RIKw^2) publishers and their data, all
column tables, packing and the test in the contextual simulation,
all bounded poly(N). A polynomial number of fresh calls multiplies
the gap and needs room for regenerating the other calls. Only
ordinary endpoint failures enter the second term.

Every finite relation operation has constant fan-in-two Boolean
depth depending on the fixed error slack and d, possibly very large.
The recursion contributes O(log T), final majority O(log n) by
carry-save summation and a final binary comparison. The leaves are
packed bit programs as in Section 1 or ordinary J-entry outer
lookups. The duplicated whole-product length is thus at most

    poly(n) (T+1)^O(1) [(I+J) J^(1-gamma) + J]
      = 2^(h-gamma b+o(n))

for 0<gamma<=1. The proof uses a fixed gap below 1/16, not a
vanishing slack. Small n can use SC's exceptional deterministic
tables. The construction permits arbitrary cross-address correlations;
it does not replace the per-j guarantee by an average over j.

**Optional single-component comparison.** This is an alternative
publisher task, not a consequence of an arbitrary vector publisher.
Use independent scalar generators, seed/mode pairs and W's for all
d components. If h_i=I+c e_ab, change only coordinate a, using

    W_a = H_1(s_a) + H_1(t_a) + c v_b .

Here e_ab is the matrix unit, a!=b, and v_b is the unchanged
component including its ordinary public mask. Flipping the mode
and replacing the seed adds c v_b in either orientation. For the
left use the private transvection h_i^(-T)=I+c e_ba, whose required
vector map is exactly h_i. Give the comparison all unchanged
component data as well as both changing keys and the partner data.
On introduction or restoration W_a is uniform under the uniform
scalar challenge even given v_b and all retained data, because
the offset does not use the dropped seed. All other rows use this
same W_a. For balance test a nonzero functional by replacing just
one component with nonzero coefficient; hence eta can everywhere
denote the scalar generator gap. The pricing and recursive proof
are unchanged. This works even at addresses with c=0, where a key
switch still occurs but the vector does not change.

**Verdict.** Q46 is valid at its stated conditional scope. Alternating
duals remove the link layer; finite relation majorities weaken ordinary
utility and remove constant endpoint comparisons. The first open
step remains a short publisher with the stated generated comparison,
now even for a single switched component and fixed per-address error.
Nothing here establishes that step or the separate downstream inputs
to comparison B.
