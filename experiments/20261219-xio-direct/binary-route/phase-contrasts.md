# Table-dependent predictors by two-sided interval splitting

20 December 2026. [Checkpoint](phase-contrasts-checkpoint.md).
[December B](../plan.md), [Q93](../affine-residual.md),
[Q94](../phase-contrasts.md). **Keep: Section 5 checks, with
a slightly stronger constant; new unconditional exact compiler
on a restricted class.** No cryptographic primitive is needed.
Only Boolean tables, lists of already evaluable bits and ordinary
binary elimination enter the algorithm. In particular it never
needs any private numerical data behind a prediction.

## 1. Independent audit of Q94 Section 5

**No blocking issue.** The proof works with arbitrary correlated
choices of the row spaces before seeing f, not just independent
lists. The following details and improvement may be useful.

* With a=log2 I and t=floor(epsilon a/2), the number of ordered
  independent t-tuples in a t-space is at least 2^(t^2)/4:
  after extracting 1-1/2, the product of the other factors is
  at least 1-sum_{j>=2} 2^(-j)=1/2. For every fixed t-space
  the number of extensions agreeing on it is 2^(a(a-t)) even
  allowing singular maps. The greedy packing therefore has
  size >=2^(t^2)/16. Two survivors agree on a space of dimension
  <t, including the zero row, so on <2^t indices. There is
  no requirement that the entire packing be generated.
* After projecting to the first I columns take the **sum** W
  of the s individual correction spaces. A basis of coordinate
  images modulo W can be chosen once because the images span.
  At row i, all s desired images lie in the same image of V_i,
  even though the choices v in V_i may depend on the table.
  Every distinct selected coordinate at that row contributes
  one dimension. The loss from repetitions is at most the
  number of agreeing pairs, since m-1<=binom(m,2) for m>=1.
  Summing gives the claimed inequality with no independence
  assumptions.
* At s=2k the inequality would imply

      1 <= 4 k R/I + (2k-1) 2^t/I.                               (1)

  Thus any fixed k R <= (1/4-c) I with c>0 suffices for the
  same exclusion, since k 2^t/I<=I^(-epsilon/2). No endpoint
  claim at 1/4. The argument includes k=1 and R=0.
* For the distributional corollary the event is **actual
  checked success**, not existence of an optimal decomposition.
  For each f the allowed nonuniform test can include that table
  since I J<=N. Uniformity of the comparison over f gives a
  common eventually valid lower bound on each middle probability
  before summing. The sum under the single middle law is <2k,
  as claimed. If tests use additional compiler coins after the
  spaces are fixed, averaging those coins preserves this bound.
  Inverting one common binary change of coordinates is harmless;
  choosing it using f is a different case.

## 2. Positive result: both axes may switch

Use I=2^floor(h/2), J=2^ceil(h/2), h<=n, N=2^n. Let f be the
complete explicit I by J binary table. Fix orders on both axes.
Use any k supplied prediction tables d_t(i,j), with actual
whole-product five-state prices L_t. They and the orders may
be computed deterministically from f and common data. Include
the case k=0. A common reference predictor can first be XORed
off and put back at its own price. The target is exact, with
rightmost-first products on all five states.

**Theorem.** Suppose there exist binary labels at every cell with

    f(i,j) = sum_(t=1)^k c_it(j) d_t(i,j) + <p_i(j),q_j(i)>,   (2)

where p,q have length r. Count one change each time the combined
label (c_i,p_i) changes along a row between consecutive columns,
and one whenever q_j changes along a column between consecutive
rows. Let s be their total. These labels, counts and transition
sites need not be supplied. A deterministic polynomial-time
procedure on the explicit inputs produces a program of length

    poly(n) sum_t L_t
      + 2^O(sqrt(h)+log(n+2)) (k+1)(r+1) [I+J+(k+1)s].          (3)

The poly(n) conventions here allow the usual polynomial A5
overhead on address tests, not a power of I or J. One may add
e arbitrary scattered bit errors to (2) by increasing r by one
and s by at most 2e: use one last coordinate of p equal to
the change bit, and one constant coordinate of q. The change
sites can be unrelated across the two axes. Unlike a tiling,
there is no requirement that a change in one row persist in any
neighboring row, or that row and column boundaries fit together.

In particular with no predictors the bound for a rank-r matrix
plus e isolated edits is 2^o(n)(1+r)(I+J+e) for h=Theta(n).
It also applies to dense changes of the factors, not just edits
to the final bits. With an equal-only record supplying the d_t
the algorithm is the same postprocessing provided every choice
after receiving the record is a function of it and of f.

### A local certificate computed by the compiler

Work on arbitrary ordered subsets A of rows and B of columns,
always inheriting the original orders. A row is bad for the
proof if there is a row change in the interval from the first
to the last column of B, and analogously for a column and A.
Only the span between extremes counts; a singleton axis has
no intervening change. After deleting bad rows and bad columns,
the remaining table admits fixed coefficients per row and a
rank-r remainder. This is the only use of the labels in (2).

On the current rectangle use Q93's enlargement rule starting
from zero. In order, select the first row i with

    f_i outside U + V_i,      V_i = span_t d_t(i,B),

and add V_i and f_i to U. Stop upon reaching 2r+1 selections
or if all rows fit. If all fit with at most 2r selections,
write each f_i as its predicted combination plus an element of
U by fixed pivot choices. This gives a factorization of the
remainder with at most 2r(k+1) terms. The rows and columns at
this successful stop form one final rectangle.

If 2r+1 rows were selected, put them in a set X. Stack their
truth rows and **all** their predictor rows restricted to the
current columns. Choose a set Y of pivot columns of this stack,
so |Y|<=(k+1)(2r+1). Restriction to Y is injective on the
stack's row span. Consequently every enlargement witness
survives on Y, and it survives deletion of preceding selected
rows as their omission only shrinks U.

Let x,y count the bad rows of X and bad columns of Y. On the
good selected rows restricted to Y there is a witnessing
residual space of dimension at most r+y: extend the rank-r
terms by zero and allow arbitrary changes on those y columns.
Each of the 2r+1-x surviving enlargements adds a new independent
direction in that witnessing space, by the intersection argument
of Q93. Hence

    2r+1-x <= r+y,        x+y >= r+1.                             (4)

Remove X and Y from the working rectangle and restart there
with U=0. Accumulate the removed row and column sets P,Q,
respectively, until successful or empty. The disjoint removals
and (4) give

    |P|+|Q| <= 2(k+2) d(A,B),                                    (5)

where d(A,B) counts the bad lines of the **original node**.
Shrinking intervals during removals cannot invalidate that
bound. With k=0 these witnesses are simply nonsingular minors.
No optimal rank, labels, or bad-line locations are queried.

### Handling the two strips

Apart from the final rectangle, what remains is the disjoint
union

    P x B,                 (A minus P) x Q.                       (6)

Let g=2^ceil(sqrt(h+1)). Recurse on the first strip by splitting
B into up to g consecutive, nearly equal parts, retaining P
in each child. Recurse on the second strip by splitting A minus P
the same way, retaining Q. Skip empty rectangles. If either axis
at a node is a singleton, print its true rectangle by one row
and one column indicator; this is cheaper than further splitting.

No recursion path has more than

    D = ceil(log_g I)+ceil(log_g J)

splits: each step reduces the ceiling-log of one axis by at
least one and never enlarges the other. The total child axis
size, meaning the sum of both cardinalities over the children,
is at most |A|+|B|+g(|P|+|Q|). This is why only one axis is
split on each strip.

For counting bad lines, charge each original breakpoint to all
nodes whose corresponding line contains it between the extremes.
At the next level a particular breakpoint is charged at most
twice per parent. Indeed, for a row in P its column interval
is split into disjoint consecutive pieces; otherwise it is in
at most one child of the second strip. For a fixed column in Q
there is at most one first-strip child using it, and its
second-strip row intervals have disjoint hulls. Deleting a
nonconsecutive set P does **not** make the two strips' row
hulls disjoint. This is the reason for the factor two rather
than one. A child cannot acquire a breakpoint outside its parent.
Thus at depth l the sum of d(A,B) is at most 2^l s. By (5) the
sum of all node axis sizes is at most

    (D+1) [ I+J+2g(k+2) 2^D s ].                                (7)

Both g and 2^D fit 2^O(sqrt(h+1)). This also proves termination
and the bound when s=0. For r=0 one bad witness removes a row
and its pivot columns; the rank contribution at successful
stops is zero.

### Actual table-dependent prediction list

The final rectangles partition the entire table. For each t
assemble one coefficient table C_t as XOR over rectangles of
the selected-row indicator (zero on rows with coefficient zero)
times the rectangle's column indicator. Use coefficient zero
on literal singleton stops. Even nonconsecutive index sets of
length l cost only l poly(n) letters by scans of the original
addresses. Each rank term at a successful stop likewise uses
one row and one column indicator supported in its rectangle.
Sum the latter terms, including literal stops, into a single
table D_f. The resulting equality is

    f = D_f + sum_t C_t d_t.                                     (8)

All predictors d_t are invoked only once up to constant whole
product conversions, **not once per rectangle**. The corrections
and C_t use at most poly(n)(k+1)(r+1) times (7) letters by
Q93's XOR and AND rules. This proves (3). For example one can
retain only the root residual in the final global rank account
and use (8) minus that term as a single prediction depending
on f. Its actual implementation, not a table oracle, is priced
above. This is outside the fixed-middle list in Q94 Section 5.

All operations are public given the table and the lists. Try
each r from 0 to min(I,J), keep the shortest actual program,
with fixed ties. A polynomial-in-N library of common orders and
predictors can also be tried. The proof never needs s or any
transition indicators. Generation, including checking all
products, is bounded poly(N) for the stated explicit inputs.
Program choices, polarity, padding and any acceptance test on
length use the common inputs only.

**One-sided refinement.** If the q labels are constant along
columns, omit Y and remove just X after a failed pass: at
least r+1 of these rows are bad by the same argument. Only
the first strip remains. Split into two each time. Each
breakpoint is now charged at most once per depth. This gives
poly(n)[sum L_t+(k+1)(r+1)(I+J+s)], without the extra k on s
or the subpower splitting loss.

## 3. Application to contrasts and equal-only records

Use the public *bits* F and P^a of (94.1). They need not
be produced by a numerical representation at all. For example
they may arise from the common table and cheap public lookups
or from a record for which comparison is given only for equal
tables. Here is a sufficient generalization of the Q94 rank
certificate, stated entirely in binary.

For each cell (i,j) except e scattered exceptions, suppose

    F_i(j) = P^a_i(j) + B_M(A_(a,c)(x) + sum_l x_l Z_l),          (9)

where B_M is the high bit modulo a power of two M>=2,
x has r0 bits, a is a candidate index and c in [K] is a
column type. The functions A_(a,c) are arbitrary common
functions of x into Z/M. Allow the pair (a,x) to switch along
each row; allow (c,Z) to switch along each column, with s
total changes. For candidate-dependent column data one may
store the tuple for every a as the column label, counting
changes of that tuple. None of these labels or functions is
given to the procedure. Values at exceptions may be filled
arbitrarily for counting switches; use any witnessing extension.

Use the one-hot coefficient of a in (2). For each a,c,possible
A-value the residual bit is a polynomial in x of degree at most
M/2 as in Q94: take the coefficient of X^(M/2) in

    (1+X)^A product_l (1+x_l ((1+X)^Z_l-1))

over F2 with ordinary nonnegative representatives. A factor
using an x consumes a power of X, and the coefficient is the
M/2 bit by the binary factorization of (1+X)^z. Gate the row
monomials by a and A_(a,c)(x)=A; gate column coefficients by
c. The dot-product length is at most

    r = k K M sum_(d<=min(r0,M/2)) binom(r0,d).

The two labels change only at the indicated switches; exceptions
add one coordinate and at most 2e changes. This proves (3) for
F. Undo the binary contrast by evaluating the program at every
fixed within-block s and gating by the appropriate inverse bit.
This costs O(L) copies and poly(n) L J letters for the inverse
indicators, L=2^m. A conservative combined price using Q94's
public prediction layout is

    (I+J) k 2^(128m+o(n))
       + L 2^o(n) (k+1)(r+2) [I+J+(k+1)(s+2e)].                 (10)

The first term includes this last L factor for predictions:
the pre-inverse depth bound 48m+o(n) in Q94 leaves enough
room. Unlike the global rank argument, the second term charges
the inverse explicitly on the local rectangles. For identity
contrasts set L=1 and use the actual price of the P^a. This
works for scattered errors not confined to any small collection
of rows or columns and for moving choices within rows.

For example h=Theta(n), k=poly(n), r0=poly(n),
M=o(n/log(n+2)), K<=J^(1/4), s+e<=J^(3/2), m<=b/512 give the
second term at most J^(7/4+1/512+o(1)), and the first at most
J^(5/4+o(1)). Both fit 2^((1-1/10)h) with slack. Whether
this bound applies to a given output is tested by actual
program length and truth, **not** by evaluating (9) on private
bits. The conclusion is conditional only on this structural
description for the price proof; no existence of such a
description for every numerical record is claimed.

If a supplied equal-only record has comparison gap beta,
publishing the whole resulting list or a common blank on
price failure costs at most beta by postprocessing given f.
The same first-success and finite fallback rules as Q94
Section 2 apply. Nothing in this transfer assumes a common
middle law for that record.

## 4. Direct unconditional examples and handoff

* Every permutation indicator in Q94 Section 5 has at most
  two row changes per row. More generally add arbitrary rank-r
  perturbations to any table that is an arbitrary union of at
  most b_i intervals in row i. Take a final coordinate for the
  interval indicator and constant one on the column side.
  The one-sided price is poly(n)(r+1)(I+J+sum b_i), without
  knowing any of the intervals or factors.
* A dense two-sided example is
  1[j>=u_i] 1[i>=v_j] plus an arbitrary rank-r perturbation.
  Both threshold families are arbitrary and not supplied.
  One extra coordinate suffices and s<=I+J. With u_i=i and
  v_j=0 on the square, the threshold product has full rank
  by triangularity; the perturbed table has rank at least I-r.
  The same method allows rank-r local bilinear rules whose
  row and column labels switch independently, not only
  threshold products. In particular a rank I^(1-epsilon)
  perturbation still permits a fixed exponent saving here.
* For an application directly to positive NCT words, take
  z=floor(n/3) live bits in each orientation as in Q93 Section
  3 and [Q32](../fixed-subcubes.md). For example suppose each
  scalar slice on these bits has (2) with k=0, r<=2^(z/8),
  s<=2^(5z/8). Then (3) is <=2^(3z/4+o(n)). Summing over
  both directions, outputs and cosets gives <=2^(n-z/4+o(n))
  and fits Q32 (32.1), e.g. eta=1/32. The resulting positive
  word of public length 2^floor((1-eta/64)n) is a deterministic
  function of the known endpoint, with zero comparison gap
  for repeated calls. This uses Q32 at its internal scope,
  including its padding and finite conventions. The same
  handoff applies to actual summed prices when those fit.

**First open step.** For unrestricted short sources one still
needs a public choice of axes and cheap predictors giving a
saving in (3) or its actual total, or a separately constructed
equal-only record with that property. Section 5's fixed-space
count does not supply or preclude this. No numerical information
is extracted from encodings at any stage.
