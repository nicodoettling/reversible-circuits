# Difference-only dictionaries, partial coefficients and utility

21 December 2026 on 146675c with the experiment delta.
[Tag notation and proof](scalar-free-tags.md). **Positive
answer for the translation, including an unconditional
partial-fit rule. Utility is not automatic.** This note
concerns the proposed prime-field leaf, not the subsequent
feature change or a new premise. No tests.

## 1. Which coefficients can be dropped?

Use the M by r table A=H B=Y+E in Real. In the matched
simulation A'=H B'=A-S e_t^tr. Both sides know Y, and
know their own A or A'. Let X be common and suppose only
S in im X. Fix the correction space V=im X applied
independently to each of r columns.

* With **no correction at all** the literal read tables
  under (S2) are A and A'. The programmed translation
  of V there (the random mask, not the space here)
  changes C by S v^tr unless the R translation is also
  made. That translation in turn requires the Q change.
  Majority correctness of both final bits is not an
  identity of the issued fields. This observation is
  about the positive coupling, not a general necessity
  claim for arbitrary other proofs.
* One can omit **all individual exact error columns**.
  The affine set of attainable tables is exactly common:

      A + V^r = A' + V^r.                                      (D1)

  Reduce A modulo X by eliminating at fixed pivot
  addresses, and do the same independently on A'. This
  gives equal bases of the same affine problem, including
  the right sides. Select any common T in (D1), using
  only that normal form, X,H,Y, other common data and
  common randomness. Then solve X Q=T-A or X Q'=T-A'
  with a fixed linear section. This gives precisely
  (S1). Equivalently, publishing T via the deterministic
  section in the tag note removes the DDH step entirely.
  None of these procedures needs either side to know
  the other's private fit.
* With X=H the set in (D1) is just (im H)^r, independent
  of B. Even B'_t=0 works for the equality of sets.
  What survives of the short private computation is a
  **witness** that the set contains an approximation
  with the promised error counts. It is not a procedure
  for producing a common good representative.

Here is the exact affine partial-coefficient variant.
Take any common list of linear requirements on T,
possibly using Y. Impose them on A+X Q and sample Q
uniformly from the solution space when nonempty. Use
the analogous system in Sim. Translation by delta e_t^tr
with X delta=S bijects the solution spaces. These are
ordinary linear solves and the nonemptiness decision
is common. The same proof works with arbitrary further
common constraints on T **if** sampling the resulting
distribution with the required weights is implemented.
It does not justify uniform sampling from unknown
nearest solutions. For a linear partial specification
the value at a cell is either fixed or uniform in the
whole prime field, according as its functional vanishes
on the homogeneous solution space or not. Both alternatives
follow by translation on that space. Thus utility from
fixed cells needs its own bound. A rule requiring T to
agree with A on a particular set of addresses is common
only when the constraint is unchanged, for example when
S is zero there. This is different from requiring T to
agree with the common Y.

## 2. A fully explicit projection and majority rule

One common rule uses any projection J onto V. Take

    T=A+J(Y-A)=Y+(I-J)E.                                      (D2)

Since J S=S this is unchanged under erasure. For X=H
it is simply J Y. One choice of J uses a basis of k0
columns of X and k0 independent pivot rows, interpolating
from the values at these rows. This works also at rank
zero and without a square or injective X.

For address m let L_m be the support of row m of I-J.
At output i the cell is correct if E_i vanishes on L_m.
For instance suppose that conditional on common fixed
inputs (not on the realized errors), across independent
banks, for every m,i the probability of a hit on L_m
is at most 1/2-gamma, gamma>0. If L_m is fixed independently
of errors, a sufficient bound is |L_m| times the maximum
single-address probability. If J depends on the same
noisy bank, use the actual joint hit probability, not
that independent bound. Use an odd number L of independent
banks, and read a bit at each by a fixed rule agreeing
on exact 0,1. The probability of any wrong majority is
at most

    r M exp(-2 gamma^2 L).

Indeed for each cell the exponential moment of the
number of hits is at most that of L independent
Bernoulli(1/2-gamma) trials. Optimizing the exponential
Markov bound at L/2 gives (1-4 gamma^2)^(L/2).
Union over cells; there is no independence assumption
over addresses. Check the actual result against Y and
use a bounded exact Real fallback on failure. Charge
its probability separately. If using the DDH version,
use a decision based only on the common intended T's,
not the coupling variables. Majority circuits, all
copies and the extra columns still have to be charged.

Another sufficient condition that needs no independence
is that every column of I-J has <=w nonzero entries.
Then <=w times the original number of erroneous cells
need correction. A direct scan of a padded list of
exceptional addresses with the prescribed Y bits suffices;
the set and all corrections are common. The number of
addresses is also at most w times the original number
of bad addresses (any row bad). Generic elimination
does not imply small w.

Boundary for the unqualified majority argument: take
H the all-one column and Y=1, with a perfect private
coefficient. With no constraints a uniform representative
of im H gives a uniform field element at every address,
whether the correct constant was 0 or 1. Repeating
independently supplies no utility guarantee for both
constants. The pivot rule in this example is exact.
This only checks algebraic utility. It says nothing
about a premise.

## 3. Learning a sparse residual without prescribed locations

There is a stronger constructive option than choosing
fixed pivots. It applies to arbitrary large prime fields
and to dictionaries that need not contain **any** of
the individual E_i. Suppose each address row of X is
the difference of two unit vectors, allowing a fixed
nonzero row multiplier, a zero row, or omission of one
common ground column. A public change of basis or
replacement by any matrix with this same image is fine.
For example take addresses to be edges of two public
overlapping partitions, with one difference of class
weights at each edge. The aggregate S may be a difference
of two potentials while each of the individual errors
has arbitrary nonzero cycle sums.

**Claim.** Write a for the number of addresses with at
least one error in Real. Let n0 be the number of
incident vertices, including ground. There is a common
deterministic poly(M,r,k,log p) algorithm returning T
in (D1) with at most

    6 (1+ln(max(1,n0))) a

bad addresses. More precisely replace a by the optimum
over (D1). No count on the Sim errors is needed. This
also covers a compact H containing the aggregate but
not itself an incidence matrix, whenever the difference
is in such a smaller X. A direct repair list suffices
if the displayed bound is within the price. Original
arbitrary H still needs the separate dictionary test.

**Proof.** Use the common reduced representative A0
of (D1). Seek X Q=Y-A0 except on few rows. Normalize
each nonzero multiplier. This is a graph of oriented
equations

    q_z-q_v=f_e,           q_v in F_p^r.

Translate each component to set the ground to zero.
Zero rows give constant costs, handled separately.
Parallel edges are retained. The Real table witnesses
cost <=a. The algorithm below extends the binary
[two-view repair](orbit-repair.md) to vector labels,
without constructing p^r sheets.

An inconsistent cycle has nonzero signed label sum.
With positive integer edge weights find a shortest
inconsistent cycle by the following polynomial procedure.
Try every vertex as root and take a shortest-path tree
in its component with common ties. Assign root potential
zero and propagate the labels on the tree. Each violated
edge and its tree path give an inconsistent cycle. To
see completeness, root on a shortest inconsistent cycle.
At least one edge e of that cycle is violated. The two
root distances are no larger than the lengths of the
two pieces left on the cycle after excluding e, from
the root to its two ends. Their sum plus the weight of
e is therefore at most the cycle length. Removing the
common tree prefix only shortens the walk. No search
over field values is involved. If no such cycle exists,
propagation fits exactly.

Otherwise use m for the number of edges and c>=1 for
the optimum. Start at unit weights. Repeat for
8m ceil(log2(2m)) rounds: compute shortest inconsistent
length lambda, record the ratio sum w/lambda and double
the weights of that cycle. Some recorded ratio is
<=2c: if all were larger, the total after R rounds
would be <=m exp(R/(2c)), whereas some edge of an
optimal violation set doubles at least R/c times,
since that set meets every inconsistent cycle. These
bounds contradict ln(2)-1/2>1/8 and c<=m. Retain the
best weights divided by their lambda. Every inconsistent
closed walk now has length >=1, and total length is
<=2c. All weights have polynomial bit length.

Choose a radius uniformly in (0,1/3) and order base
vertices uniformly. Each vertex uses the first center
in its ball and the potential given by the fixed
shortest path from that center. For an edge of length
delta<1/3, a common center ensures consistency: the
two paths and the edge form a closed walk of length
<1. Sort centers by the minimum of the two endpoint
distances. The i-th can separate the endpoints only
in a radius interval of length <=delta, and only if
first among at least i qualifying centers in the union.
Thus expected cost per edge is <=3 delta sum_(i<=n0)
1/i, also true trivially for longer edges. Summing
proves the bound. Derandomize exactly as in orbit
repair Section 3: try the intervals between distances,
then minimize conditional expected violations one
center at a time. For an unresolved edge only the
first remaining center in the union and possibly the
first in the other ball matter. Both are uniform in
their respective sets given earlier choices. The two
resulting path sums determine the violation. All ties
use common data. Subtract the ground potential if
needed. Constant zero-row losses respect the same
bound. This proves the claim.

For example, on a directed triangle take two error
columns (1,0,0)^tr and (0,-1,0)^tr. Neither is a
potential difference; their sum is. The rule only
requires the latter. This can be embedded in disjoint
triangles with zeros elsewhere, and is not a claim
that the intended leaf has this form.

## 4. Partial fits can use a common erasure flag

There is a way to use very incomplete systems. Suppose
each bank yields a matched T as above. At issuance set
one flag per address and bank for **all r entries**
of T on that address being exactly Y. This test uses
the field values before group encoding. It is the same
for both coupled issuers and needs no omitted coins.
Keep only the first successful flag at each address.
If there is none, set all flags to zero and restore the
address. The selected exponents can be read by multiplying
the selected group elements (identity for a disabled
term); one flag per address suffices per bank. This
does not allow choosing a separate arbitrary bank for
each output at the same price.

For affine partial specifications an alternative sufficient
flag uses just forced correct entries: all r functionals
must vanish on the homogeneous direction space and their
values must match Y. For instance, constrain common
addresses Z to their Y values. With a solvable system,
row m is forced when X_m belongs to the span of the
rows X_Z, by duality. Its actual forced value is tested
against Y. If the private A happens to be correct on
Z and m, the common system is solvable and such a forced
entry must be correct. This argument requires **no**
simulator knowledge of which anchors were clean.

If at fixed common inputs each m is successful in
independent banks with probabilities >=theta, at L
banks the expected number of repairs is <=M exp(-L theta).
Thus excess over a cap R>0 costs at most M exp(-L theta)/R,
or use the union bound M exp(-L theta) for any miss.
The same bounds hold with a conditional success floor
after each history. Even a small theta can suffice, but
the L issued copies and the M L flags are real costs.
For affine fits, randomly guessing field values on
unforced cells is not counted as coverage here.

For the graph rule no coverage estimate is needed if
the sparse repair budget is available. To illustrate
the exponent, use the scales r=2^(2v), error rate
<=D 2^(-4v) per cell and M=poly(N), v linear in n,
as **numerical hypotheses only**, without importing
any assertion about constructing a prime-field bank.
Then E a<=D M 2^(-2v). With R=ceil(M 2^(-v)) the
probability of exceeding R is O(n D 2^(-v)) by the
graph guarantee and Markov. This is small for a
constant-scale leaf target, not negligible in N.
For a fixed address-layout scan, R padded repairs
cost R equality tests up to polynomial factors with
slot-dependent output bits, and O(R(r+log M)) bits of
storage. The graph, feature and coefficient reads are
separate. In particular k=Theta(M) with r arbitrary
coefficients per vertex has not bought a size saving.

## 5. Gap for the intended application

The explicit tag comparison is sufficient for matching
fields after a common approximation has been selected.
The stronger deterministic version needs no group
assumption at that stage. For X=H in general I have
no bound on the propagation of (D2), nor a general
nearby-coset selector at the sparse address price.
For smaller X the outstanding step is to supply a
common cheap dictionary containing S, with one of
these utility properties. Neither sparsity of S alone
nor the existence of a short private coefficient puts
the true representative into the common tie rule.
All conclusions concern the matched instance before
the stipulated separate feature change. No full B
claim or change to the original exclusions.
