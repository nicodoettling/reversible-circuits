# Balanced pool: independent check and two constructive cases

2026-12-20. **Keep, conditional for general December B.** I find no
blocking error in [Q21](../balanced-pool.md), SHA-256
`41c606d53dbf28a42a3312f9079e1d54e13352eecbff224e4853750aec9c6bdf`.
I checked the internal argument using [PS](pooled-slices.md) and
[pooling](../binary-route/pooling.md) Section 3. The unrestricted
issuer is still open. Sections 3 and 4 below prove restricted results
without any comparison premise. Binary sums mean XOR. The target is
equal-endpoint comparison B of the [plan](../plan.md), not a uniform
word law; NCT and five-state products act rightmost first.

## 1. One challenge really suffices

**Proved implication, conditional only on the stated issuer task.**
At Q21:103-136, before conditioning, write d=d0+D_z z+D_w w.
The first condition is full row rank of D_w alone. Its failure
probability is at most (2^(a-u)-1)2^(-a). Given d, the affine map
(z,l) -> (z,w0(z)+K l) is injective. The restriction of x to that
flat is uniform affine, since each component has exactly 2^(a-u)
extensions. Thus the second failure probability is at most
(2^(a+u)-1)2^(-n). Any linear kernel vector of J lies in the
direction space of this flat and then is zero by x. Consequently
E implies injectivity, and conditioning the original map on being
injective only raises Pr(E). The same event need not hold for all
u at once. The loss from 1/100 still leaves >1/128. In (21.4)
the affine last input vanishes on summing all w, not just those
with d=1. This uses a>=2.

For sampling J given S,D, the ordered l-images must be a uniform
basis of D. The z-images must extend them by a uniform quotient
basis **with independent uniform lifts**, and the origin is a
uniform point in S. Then take the selector draw conditioned on
the first rank alone, use the same fixed section/basis rule, set
the resulting x restriction and sample a uniform affine extension.
The unused coordinates and last input are free. The extension
count is constant even for the nonzero offset in d=1. In
particular conditioning on U's flag has not biased the selector.

At Q21:349-400 the unit of replacement is one candidate, including
failure, at a **potential** index, not at a selected node. The
following conventions make the counting argument explicit.

* Fix the orientation, target bit, auxiliary layout and spelling
  for that index before sampling charts. Fix quotient coordinates
  canonically from the flats, independent of answers. Preallocate
  each of the n^2 trials of each round its own descendants. The
  same-direction recursive edge does not extend the flag. Previous
  winners change weights and acceptance only, not the distribution
  or address of a later potential child. At most
  (1+n^2)^10 product_{i<j}(1+8 t_i n^2) level-zero nodes per slice
  are needed before their trials and repetitions. This is
  2^O(log^2 n); even 2^(c a) is polynomial in N. Use an integer
  upper bound on c if necessary.
* For a fixed index the h-flat B is uniform. Given B the distinct
  ancestor directions form a uniform nested flag by equal counts
  of extension choices. Given B,D the extension S is uniform.
  Thus, given J in E, one may choose B/D as a uniform affine
  (h-u)-flat of S/D, take its full preimage in S, then choose the
  shorter flag uniformly inside D. Do not force B to contain the
  origin of U. For the prescribed coordinate flat of the routing
  chart, map a fixed origin there to a uniform point of B, its
  basis to a uniform basis of dir(B), and extend to an ordered
  ambient basis uniformly. Invert if necessary. This fixes the
  *whole shared chart*, including all other slice positions.
* Regenerate all remaining branches from these shared objects,
  without conditioning on any tests. Use the same J for all
  candidate repetitions at its trial and independent issuer coins
  for the other repetitions. New level-zero trials draw new S,J.
  Recheck every decision, including chart rejection and first
  success. The two original spellings can be fixed advice; other
  issued candidates use their designated hybrid spellings. The
  challenged tape must not enter this simulation beyond its public
  output. In particular do not expose a common random seed for
  several issuer invocations.

For a fixed full-word test with a common dummy on exhaustion, the
test constructed this way, returning zero outside E, has signed
difference Pr(E) times the adjacent hybrid difference. Division
by Pr(E) costs at most two, with no division by the slice success
or selection probability. The reverse flag and chart draws can
be capped using n^2 independent outside-span attempts per vector,
since a proper binary subspace occupies at most half the space.
The polynomial sum of sampling errors is exp(-Omega(n^2)). All
original and simulated tests fit the enlarged nonuniform sizes
since n=Theta(a). Undo the dummy separately on both real endpoints,
not on every mixed hybrid. This gives (21.2) also for fresh words.

## 2. Utility, programs and routing

* **Q21:145-193.** The adjacent averaging calculation in pooling:
  121-152 is valid also when the interpolation weight is negative:
  the coefficient of the preceding positive operator is still
  nonnegative. The centered squared norm is bounded by
  1-2^i/(2^(i+1)-1)<1/2. For fixed D the affine quotient gap
  is a-(h-u), not a-h-u. Given S,D,J the first passing full-table
  answer is independent of the later choice of B/D in the reverse
  experiment. A rule choosing by restricted performance first
  would not justify this step. The three filters leave density
  >=1/512-2/4096>1/1024, each with success >=1/512-1/1024.
* **Q21:195-266.** At a level use worst loss over required dimensions
  plus 2^(24-k_i), not a sum over all possible flags. The cap m is
  integral since 2t<b. The square-root contribution to the mean
  is at most sqrt(e R/m)=2^(-22). Subtracting the bad-certificate
  probability from 2^(-12) suffices even for correlated viability.
  The loss event at a viable node is covered by missing a viable
  certified choice or some viable recursive call failing. Use
  unopened trials given the past. Before half the retirements,
  m(8t+1)+1<V/2 by t>=192; the majority bound includes ties.
  The final parenthesis in line 255 is <2^75 at 192 and grows
  more slowly than 2^(t/2).
* **Q21:268-323.** Repair precedes integration. For l<10, a usable
  parent has usable extension probability >=2^(-21). While the
  required rank has not been reached, subtract at most 2^(-32)
  for dependence. The count of possible increment times contributes
  exp(O(n log n)), absorbed in the tail. Count anchor points in
  the affine quotient using a fixed origin. The address just before
  a step in (21.6) is the complement projection plus earlier basis
  projections, so it is affine even when earlier steps were skipped.
  Use the corresponding coordinate as a control. An anchor is
  necessary, e.g. for constant one. The 2^t parity terms cost
  linear copies by conversion to a common double swap, not the cost
  of an AND tree. Polynomially many majority inputs above these
  products add depth O(log n). Only the selected children are printed.
  At lines 40-41, if normalizing a finite group test, count its
  constant overhead in the cap or allow a constant factor in the
  length recurrence. It is not literally a length-preserving operation.
* **Q21:325-347.** The smaller of the two regularity exponents is
  still >chi h by a linear margin. Markov is applied before chart
  tests; the same prepared bank can serve all tags. With the PS
  slot width b0=floor(chi h/16), the three savings before lower
  orders are b0/2, chi h-5b0, chi h-2b0-ceil(b0/2), all >chi n/200
  eventually. The positive borrowed-bit toggle at lines 90-101
  works on dirty bits, including the 2+1 split for three controls.
  Its workspace is only in the auxiliary spelling. As in PS use
  full verification and padded original fallback; no promise of
  utility is needed in a mixed hybrid.

## 3. Direct solution by directional differences

**Proved, restricted; every injection, zero error and zero gap.**
This test operates on the last-bit table G of the 6a-bit involution
itself. There is no need to identify the selector or an affine
decomposition from the spelling. Fix any constant depth d>=0. Set

    r=floor(5a/3),   t=floor(9a/8),   D_v G(x)=G(x)+G(x+v).

Use the following deterministic recursive test on tables over the
same ambient binary space. Degree means multilinear binary degree.

1. At depth zero form P={v : deg(D_v G)<t}. Pass if codim P<=r.
2. At depth i>0 take the span S of directions v whose D_v G passes
   at depth i-1. Pass if codim S<=r. Keep a basis from the passing
   directions themselves, not arbitrary linear combinations.

These are table tests by enumeration, subset transforms and binary
elimination in 2^O_d(a) time. P is a subspace by
D_(v+w)G=D_v G+(D_w G)(x+v) and translation invariance of the
degree bound. In coordinates adapted to P, every monomial involving
a P coordinate has degree <=t, by differentiating in that coordinate.
Thus G is a degree <=t polynomial plus an arbitrary table of <=r
linear forms.

At a higher level write the input as its projection on a chosen
complement of S plus basis increments. The anchor value on the
complement depends on <=r forms. Each increment is a coordinate
times D_v G at a linear projection of the input, exactly as in
(21.6). Inductively the result at depth d is one polynomial of
degree <=t+d plus poly_d(a) arbitrary tables, each of <=r+d
linear forms. A control adds at most one form, and affine substitution
does not increase polynomial degree. The compiler constructs this
identity in fixed order; only the pooled result is printed.

On substituting J and summing w, the polynomial retains only terms
containing all a w variables, so has degree <=a/8+d on z. Compute
its coefficients by table transforms. Its monomial count is
<=2^((H_2(1/8)+o(1))a), H_2(1/8)<0.55. For any table term
g(Az+Bw+c) of width m<=r+d, the sum is zero if rank B<a
(even multiplicity). Otherwise precompute the parity on each
coset of im B, giving a lookup on <=m-a<=2a/3+d affine bits
of z. This last saving uses the **balanced** pool: the unpooled
table need not fit the candidate length. Balanced literal products,
affine tests, disjoint lookups and linear XOR yield whole five-state
length <=2^((2/3+o(1))a), below the cap even at xi=1/4. Verify
the cap and return failure if the test fails or the cap is exceeded. All
decisions, including failure, use only G,J and public parameters.

**A family passing for every required u.** Suppose a forward or
inverse coordinate F of the original permutation, in some affine
coordinates partitioned into blocks X_i, is

    P0(x) + sum_{i,j} q_ij(X_i) g_ij(L_i X_i),

where deg P0<=floor(a/8), deg q_ij<=d0 for fixed d0, the
g_ij are arbitrary, and each common block map L_i has rank at
most floor(2a/3). The partition, forms and tables need not be
given. For G in (21.3), try depth d0+1. A first difference in
one block removes all other block terms. In that difference
take d0 further directions killing L_i X_i and the selectors.
All such directions together have codimension <=floor(2a/3)+a-u
<=r. The factors depending on the forms and selectors are constant
along these directions; each step differences the polynomial
coefficient. The resulting block part depends only on these forms
and selectors. The P0 part times the selectors has degree <=t
throughout, so the base test passes. This proves success back up
the tree. At the top, single-block directions, unused directions
and the last-bit direction together have codimension at most a-u.
For d0=0 the first block difference already has the required form.
For example a target XORed with a sum of products on separate
blocks of floor(a/2) controls has growing degree and a short NCT
word using a borrowed bit. Affine input and output mixing preserves
the conclusion for this involution and its inverse. The reduction
requires the test for all needed coordinates in both directions.

## 4. A separate direct case allowing arbitrary computation in blocks

**Proved, restricted.** For the explicit layout (21.3), extract F
by setting selectors to one and other spare inputs and target to
zero, and verify (21.3) on the entire table. Search assignments
of n wires to eight nearly equal leaves of a fixed depth-three
binary tree. For every nonroot node require binary matrix rank
<=2^floor(a/10) when F is flattened between its variables and all
other variables. This search uses at most 8^n choices and polynomial
time in N. No spelling is used in the test.

At a split factor the current truth matrix at rank R as a sum of
R products of a left and a right table. Choose each factor from
the appropriate column or row **span** by fixed elimination. At
every descendant the table is a linear combination of restrictions
of the original F to that node, so its split rank is bounded by
the original flattening rank at either child: the columns are
linear combinations of columns of that child's flattening. Thus
the length for F is at most poly(n) 2^(ceil(n/8)+3a/10), using
direct leaf lookups, constant-cost products and linear XOR.
On E use (21.4) with 2^u affine substitutions. Since n<=3a+2
and u<=5 delta h, the exponent is <=(3/8+3/10+5/1024)a+O(log n),
below 3a/4. Fail outside E. This is a deterministic common answer
with utility well above 1/100. If needed, try every public layout
of the form (x,d,b,z*) with consecutive segments in that order
compatible with a and (21.3), keeping the first verified success.

For a concrete sufficient gate condition, across each of the tree
cuts let at most floor(a/10) letters touch both sides. A crossing
controlled flip as a binary transition matrix is I plus the tensor
product of control-one projectors, identity on unused bits and
I+NOT on its target. Hence it is a sum of two cut products; a
local letter is one. Multiplying the transitions and contracting
the output with a coordinate bit gives the required rank bound.
Reversal preserves the cut counts. Arbitrary polynomially many
gates within leaves are allowed; even an equivalent spelling
violating these counts gives the same table and same candidate.

Neither test is shown to cover general short NCT words. No testing
or hypothesis concerning any cryptographic primitive is used.
