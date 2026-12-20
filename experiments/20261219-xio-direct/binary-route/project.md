# Projected linear certificates and long state recurrences on Q32 cosets

20 December 2026. **Keep, partial; author proofs.** Direct,
unconditional [December B](../plan.md). The target is equality of
complete outputs on equivalent positive n-wire NOT/CNOT/Toffoli
spellings of any fixed polynomial length bound, not uniformity on a
fiber. Rightmost acts first. This note uses [Q32](../fixed-subcubes.md)
and the two-layer estimate in [compose](compose.md). There is no
cryptographic premise.

The change from a scalar pair P F=Q is to allow equations on a
potentially very long vector of **known tables**. They need no short
individual readers and will not be queried at execution time. Only
the desired coordinates have to be forced. This lets table evaluation
skip an arbitrary number of composition steps via one parallel rank
calculation, including when there are many solutions in the other
coordinates. It also permits projecting away additional, unobserved
variables. Sections 4-7 give sufficient circuit conditions. These
are not claimed for arbitrary circuits.

## 1. Interface and test

Write N=2^n, z=floor(n/3). In each orientation choose one z-space
as in Q32, for instance by trying all coordinate subsets. Use any
fixed deterministic poly(N,s) list of eligible choices. Work on
each coset separately. The following tables on the z live variables
x are obtained by a fixed deterministic poly(N,s) procedure from
the **endpoint**, not the spelling:

    C(x)=(1, F_1(x),...,F_n(x), other bits),   width q<=2^(z^(1/3)).

Here F is the required output vector in this orientation on this
coset. Other bits can be arbitrary functions, for example output
bits on other cosets addressed by the same live x, or products of
sets of such bits. Different dictionaries on a polynomial list
may be tried independently per coset. The procedure never guesses
all values of the other bits at execution.

Use F2 throughout. Fix integer A>=2, B=32(A+2), alpha=1/(1024 B),

    d=floor((1/2-alpha)z),   d*=floor((1/2-alpha/2)z).

Start with all x in R. By linear elimination form the space of
polynomial row vectors L of width q satisfying

    L(x) C(x)^T = 0 on R,       deg L_j <=d* for every j.          (1)

Write W(x) for the span of their values. On R, for each target i
at most one of e_i and e_i+e_0 belongs to W(x), since C_0=1.
If one belongs, F_i(x) is its coefficient at 0. Remove every x
where this succeeds for all targets at once. Repeat on the
residual, stopping after z+1 rounds for the first version below.
Keep the first successful round per input in the reader, by doing
all round tests independently and then selecting. The implication
in (1) is required only on the then-current R, so later rounds
need not be meaningful on earlier points.

**Compressing a row space.** At most (z+1)q rows suffice to
preserve W(x) at *every* x in R. Use q stages. At a stage consider
the points whose selected rows have not yet spanned W(x). One
uniform combination of the basis of (1) adds rank at any such
point with probability >=1/2. Fix its binary coefficients one at
a time to maximize conditional expected coverage among the points
not yet advanced this stage. The probability of staying in the
old span is the fraction of completions solving linear equations
at that point, thus zero or an inverse power of two by elimination.
After z+1 choices each originally deficient point has advanced
at least once. After q stages none are deficient. Empty cases
need no rows. This works even for q much larger than n; it does
not enumerate 2^q linear functionals. Every operation at compilation
has bounded poly(N,s) cost.

## 2. Printing the rank tests

The following detail matters: performing sequential elimination in
the printed reader could lose the whole saving. Let M be the matrix
of selected rows at x, possibly with one row appended to test span
membership by comparing ranks. Write h for the larger dimension,
increased to at least 2. There is a fan-in two Boolean calculation
of depth O(log^2 h) over the entry bits. Here is a derivation avoiding
an assumption on pivots or working in characteristic zero.

Over F2[t] let D_row and D_col have successive diagonal entries
t^1,t^2,... on their respective sides, and put

    Z=D_row M D_col M^T.

The coefficient of u^j in det(I+uZ) is

    sum_(|S|=|T|=j) t^(sum S+sum T) det(M[S,T])^2.                (2)

Indeed choose the nonidentity rows of the determinant, obtaining
principal minors, then expand the product by multilinearity,
discarding repeated intermediate columns by alternation. Above
the rank the coefficients vanish. At the rank r a minor is
nonzero exactly when S and T are respectively row and column
bases: restricting to a row basis preserves column independence.
The first independent rows greedily have the unique least sum of
indices, since the j-th chosen index is no larger than the j-th
index of any basis, for every j. Likewise for columns. Thus the
lowest t-power at r survives, including r=0.

Compute the determinant through u-degree h, t-degree 2h^2. For
every suffix principal submatrix split off the first row and
column of its Z matrix as (a,b;c,D). The ratio of its determinant
for I+uZ to the next suffix determinant is

    1+u a + u^2 b (sum_(j=0)^h (uD)^j) c              mod u^(h+1).

This follows by clearing the first row against the invertible
trailing block in truncated series; minus is plus. The formula
also covers the final singleton. Compute all ratios in parallel
and multiply them in a balanced tree. Each matrix product over
these truncated polynomials is binary convolution and XOR on
polynomially many terms, hence depth O(log h). Each power uses
O(log h) products in sequence by doubling and binary expansion.
Truncation cannot alter the requested coefficients since all
exponents are nonnegative. Taking the largest nonzero u-index and
making all rank comparisons also fits. This proves the depth bound.

Every matrix entry is an explicit degree <=d* polynomial, which
costs poly(z) sum_(j<=d*) binom(z,j) whole-product five-state
instructions, by monomials and the double-transposition parity
rule of [PS](../review-q9-q11/pooled-slices.md). The entire product
is identity for zero, a prescribed 5-cycle for one; constants and
single-bit A5 choices suffice. Above these entries use commutators
for AND and the inverse rule for NOT. The depth bound includes
all unfolded copies at cost 2^O(log^2 h); choosing the first
successful round among polynomially many adds only poly(n).
Thus the total per coset, all coordinates included, is at most

    2^((1-alpha^2/2)z+o(z)) <= 2^((1-alpha^2/4)z)                 (3)

eventually, using the binomial entropy bound of compose Section 4.
Here log^2 h=O(z^(2/3)+log^2 n). The size of an implicit system
witnessing success need not equal h. The printed matrix is built
from (1), and C itself is never substituted for a reader input.

## 3. Sufficient systems and rank contraction

On the current R in the *proof*, allow a common bank of <=z^A
AND/OR gates at most two deep, with unlimited intervening XORs,
negations, constants and affine inputs, as in compose. Call its
true wires, including the inputs, the base. Suppose C at every
x in R obeys a system

    A(x) C(x)^T = 0,                                              (4)

where each coefficient is a polynomial of degree <=floor(z^(3/4))
in the base. The system can have arbitrary row count. At each x
in R, subject to coordinate 0 being one, all solutions give the
same target coordinates. No uniqueness on the other coordinates
is required. Equivalently, for each target i, the row span at x
contains e_i+F_i(x)e_0. Indeed this vector annihilates all solutions
with coordinate 0 one, hence by differences and addition of the
true solution it annihilates the entire homogeneous kernel.

**Proved.** These conditions suffice for the test in Section 1. It
even suffices to have a separate system and separate base for each
target, using the individual removal procedure below.

For the simultaneous version use [compose Section 3](compose.md)
with h=z,D=2, eta there equal to alpha. On this R there exist base
polynomials of degree T=z^(1/16+o(1)) simultaneously correct outside
E with

    H_d(E)<=H_d(R)/4,

where H_d is rank of the rows of all degree <=d monomials. These
are existence witnesses only. Let Z0 consist of points in R whose
monomial rows belong to the span from E. Then H_d(Z0)=H_d(E).
For every x in R outside Z0 there exists a polynomial U of degree
<=d vanishing on E and equal to one at x, by linear separation.
Replace the base in each row of (4) by the approximation, then
multiply the row by U. This fits (1) since

    d + floor(z^(3/4)) T <= d*

eventually. It is valid everywhere on R: on E it vanishes; outside
E the base is correct. At x the whole row span of (4) is therefore
available. Different points may use different U since (1) includes
all valid rows. Hence the remaining rank is at most H_d(R)/4.
Iteration proves exhaustion by z+1 rounds. In the individual
version run (1) for one target at a time, keeping that target's
own R. The polynomial factor n in the cost fits (3).

The substantive point is that rank contraction is charged **once**
to the entire system, independent of how many dependencies or
successive uses of coefficient entries would appear in an explicit
evaluation of the witness. It is not a degree estimate on a
determinant expanded in the raw variables.

## 4. Projecting unprinted variables, also at varying rank

The following extension of (4) has no requirement that all internal
values occur in C. Suppose the true visible vector extends to a
solution of

    A(x) C(x)^T + B(x) H(x)^T = 0,                                (5)

and all solutions with visible coordinate 0 equal to one agree on
the targets. No table of H is required by the compiler. If the
coefficients have degree <=b in the base and the pointwise rank of
B is <=r, require

    (r+1)b <= floor(z^(3/4)),     r<=poly(n).

The column count of B itself need not be small. For constant rank
one can also use arbitrarily many independent groups of such
equations with distinct hidden variables, using the bound per group,
not on the sum. The target need only be forced by all groups together.

At a point of rank j choose j rows and j hidden columns giving an
invertible minor of B. For each further row form the determinant on
these rows and that row, these columns and the last column A C^T.
This is **linear** in C and has coefficient degree <=(j+1)b in
the base. It vanishes on the true C wherever rank B<=j, by (5).
At rank j, using the chosen minor, the whole set of such equations
is equivalent to extendibility in (5): the last column is in the
span of the j independent columns if and only if its coordinates
on the pivot rows give the right prediction at all remaining rows.
For j=0 the equations are just the entries of A C^T. For constant
ranks these projected equations suffice in (4), also independently
for each constant-rank group.

For varying rank use r+1 successive rounds of (1) per block of
Section 3. Fix the base approximation and E at the **start** of
the block. In the first round use the argument of Section 3 on
the j=r minors. Outside Z0 all points of rank r are removed.
In the next round the minors for j=r-1 are valid on all remaining
points outside Z0. Use separators U vanishing on Z0 (equivalently
on E), so they are valid after multiplication on every remaining
point. Continue down to zero. This uses all possible minor rows
only in the existence argument. The compiler does not need to
know the ranks or the descending assignments. At the end of the
block only points of Z0 can remain. Thus (z+1)(r+1) rounds suffice
and (3) is unchanged. For multiple varying groups combine them
in one block diagonal B and use the total rank bound; one may
retain constant-rank groups separately throughout.

For example a long affine recurrence on many observable states
can have a different private linear system between each two
successive states. If each system has constant hidden rank and
fits the local degree bound, it costs no total degree across
the steps. Pointwise singular systems are also allowed provided
that the targets are forced, not just that one solution gives
the right labels.

## 5. Arbitrarily long nonlinear state updates

Here is a concrete circuit theorem without the matrix language in
its hypothesis. In a coset let D be a prescribed polynomial-size
list of bits from the endpoint table, including 1 and the targets.
The compiler knows these tables but is given no recurrence. Put
w=floor(z^(1/4)). Allow polynomially many checkpoints with states
of <=w bits, padded to w if needed. Require:

1. Every checkpoint bit is an arbitrary F2-linear combination of
   D as functions on the coset. The combinations are not supplied.
   The initial state can be taken fixed by adding a first transition.
2. Between each two checkpoints, for each fixed input state a and
   proposed next state b, the transition indicator T_(a,b)(x)
   is a polynomial of degree <=floor(z^(3/4)) in the common base
   of Section 3. This is a deterministic next-state rule; only
   its values where a is reached matter. Allow different
   transitions at every time. A required answer can be a bit
   of any checkpoint or any fixed linear combination of state
   indicators, including an output bit added by a final transition.

**Proved.** This suffices for (3), regardless of the total depth
or the number of repeated reads of the live inputs. It also works
with different recurrences per target as in Section 3. Put in C
all products of <=w entries of D, including the empty product.
There are at most (|D|+1)^w=2^o(z^(1/3)) of them. For the proof,
write the indicator I_(t,a) of state a at checkpoint t as the
product of its w matching literals. This is a linear form in C
by expansion, regardless of the unknown linear combinations.
Use as (4) the initialization, the output relations, and

    I_(t+1,b) = sum_a T_(t,a,b)(x) I_(t,a).                       (7)

All are linear in the formal C columns. Even a spurious assignment
of those columns not respecting any product identities induces the
correct indicator values by induction on t. Thus the targets are
forced. No enumeration of the linear combinations, transition rules,
or sequences of states takes place in the compiler. In particular
there is no charge proportional to the number of possible transcripts.

The gaps need not be single ordinary circuit layers. Concatenating
length l state machines whose transitions have coefficient degrees
b_1,...,b_l costs at most sum b_j in the single combined transition
matrix: matrix multiplication sums over the internal states, and
every product takes only one factor from each matrix. This does
not require observing the intervening states or even bounding their
number in the proof. In particular a gap may contain floor(z^(3/4))
adaptive transitions each reading one arbitrary base wire selected
by the current state. Its branches can test the same input again
and again. The number of gaps has **no** analogous degree charge.

**A useful linear version.** If the state is updated linearly
over F2 with allowed coefficients and an affine constant, there
is no w-bit cap: use C=D, and the direct linear equations on the
state bits. Even polynomial-width linear recurrences of polynomial
depth work if their checkpoint bits are in the specified span.
For nonlinear updates (7) only requires the indicator functions
in the span of C; a polynomial list of one-hot checkpoint columns
therefore also works without the w-bit cap.

## 6. Example where coset choice supplies the extra tables

Write the input as data of n-O(log n) bits, a polynomial-size
selector (O(log n) bits), a target b, and O(1) unused bits.
Take a sequence of state updates as in Section 5 on **all** the
data, with polynomially many checkpoints, starting in a fixed state.
Let the permutation
keep everything but b and add to b the bit of the checkpoint
indexed by the selector (time and coordinate). Use zero for invalid
indices. Both orientations are the same. The updates can be
arbitrary, subject to the gap condition, with **no observability
hypothesis** in this example.

Indeed choose any z data positions as the live space, keeping the
remaining data fixed separately on each coset. Include the values
of the target coordinate with b=0 under all selector settings, at
the same data, among D. These contain all the checkpoint bits,
irrespective of the order of the selector values. Restricting the
base to the coset preserves its bounds. The unchanged outputs
are forced by equating their columns to their affine input bits
times C_0, and the target by the indicated checkpoint form plus
the fixed b times C_0. All choices of
the live subset, target wire, and selector positions through any
fixed logarithmic bound can be tried in poly(N) time. Unused bits
can be fixed at zero for obtaining these helper tables; none are
assumed initialized in the output circuit. One can also output
linear mixtures of the checkpoints whose span contains them and
use those instead, when the requested output equations are as in
Section 5. Thus the intermediate labels need not be identified.

For an example within polynomial NCT size take constant-width
permutation-state updates, each step a choice of two permutations
of w0 bits (w0 constant) by a literal of any data bit. Use
polynomially many steps with arbitrary input order. For fixed
checkpoint time and full data X let W_X be the permutation of the
state at that time. A dirty state
register u is available among the otherwise unused bits. The
condition W_X(0)_j=1 can be applied to the fiber u=0, then to
every u by translation. Explicitly, on a spare dirty bit flip by
W_X(u)_j via computing W_X on u, CNOT and reversing. Commute
this toggle in a four-factor commutator with a flip of b controlled
by the spare, u=0 and the given selector. The spare is restored
and b changes by the indicated bit at u=0 and selector match.
Conjugate by all translations on u and compose. Each input u is
hit once, with the supplied state zero at the test, so the final
answer does not depend on its original contents. Use one such
routine per valid selector. This costs poly(n) positive gates by
the borrowed-bit rule, since w0 is fixed. The depth of the source
sequence need not be bounded by a constant or sublinear in n.
This is an example of coverage, not a claim that arbitrary
computations expose such a family of projections.

## 7. Direct application: nonlinear sweeps in arbitrary affine coordinates

This version requires **only the input and final output bits**, not
selector access. Take a reversible computation, with arbitrary
invertible affine changes before and after it. In its own coordinates
each step flips a distinct target i, in an arbitrary order, using a
Boolean function of the other bits at that time. A step can itself
be a long circuit if its net effect has this form. In each direction
separately regard an already updated bit as a formal y_j and a
not-yet-updated bit as a known input. The sweep thus has triangular
equations

    y_i = sum_S a_(i,S)(x) product_(j in S) y_j,       j<i.        (8)

Include untouched outputs as input bits. Each a_(i,S) must have
degree <=floor(z^(3/4)) in a common two-layer base of Section 3 on
the inputs. In reverse use the reverse order, with the old and new
roles interchanged. Arbitrary affine substitution of raw inputs
preserves the base convention.

Here is the only width requirement in this version. Starting with
each singleton product y_i allow formal substitutions from (8).
At a pending product on T, choose an index i in T, replace it by
its right side, and consider separately each resulting product on
(T minus i) union S. Require some such choices keeping the size
of each pending set <=w=floor(z^(1/4)), through to empty sets.
Use both orientations. No bound on the number of substituted
products is needed. The choices can vary by term and direction.

**Proof.** On each coset put in C all products of <=w actual
endpoint coordinates, including constants. Each y_j is affine in
those coordinates even after changes of basis. Hence each pending
product denotes a linear form in C, via binary square reduction.
For every chosen substitution put the corresponding relation
between these linear forms in (4), with the original coefficients
a_(i,S), not accumulated products of coefficients. These relations
hold pointwise on the true C. In any solution with first coordinate
one, the values of the pending forms are forced starting from the
empty product. In fact replacing a bit by any subset of lower bits
strictly decreases the binary integer with support T, so there is
no cyclic reliance, even when the substitutions have been shared.
The singletons determine the actual output bits by the final affine
change. Thus Section 3 applies on every coset, without knowing
the sweep order, the affine coordinates, or the equations.

For examples, this includes fully dense **linear** triangular
updates with separate coefficients as in (8) whenever the reverse
rule also fits. For nonlinear updates, if every control only uses
the preceding and following w-1 targets in order and arbitrary
untouched data, substituting the latest pending index keeps all
pending indices in one interval of width w in either direction.
For each fixed setting of the neighboring bits the control can be
an arbitrary base wire on the untouched data, with a common base
of the indicated size; expanding the at most w-1 not-yet-updated
bits as literals costs at most w-1 additional degree. In particular
a chain of n-O(1) overlapping ordinary Toffolis with distinct
successive targets and two preceding controls qualifies despite
long sequential dependence. No condition of disjoint input
supports between the equations is needed.

Another sufficient bound in an orientation is that for every
singleton its unfolded substitution tree has <=2^(w-1) leaves
when products have at most two children. More precisely at a
coefficient sum take the **maximum** leaf count over its terms;
at a binary product add the two recursive leaf counts, with
constant terms counted as one. To expand a product, expand the
factor with smaller count first while retaining the other as
one pending factor. The smaller count at most halves. Induction
gives at most 1+floor(log2 count) simultaneous factors; the
remaining factor can then be expanded alone. In case of repetitions
one can keep a formal multiset of factors for this argument:
each moment still has a linear expression in C by binary square
reduction. Equivalently in the set rule one can skip an expansion
when the factor is already pending outside the current subtree,
leaving it for that outside expansion. This covers unbalanced
formulas of large depth; it is not a general bound on shared DAGs.

## 8. Sparse failures of the equations

The known tables may be inaccurate as checkpoint descriptions or
the witness implications may fail, on an arbitrary fixed exceptional
set B0 per coset. The compiler need not know it. Here assume the
conditions of Section 3 or 4 only off B0 (on every residual there).
In a block apply the base estimate to R minus B0, and include
R intersect B0 with its bad set before taking the degree-d span.
The same induction with separators shows

    H_d(next R) <= H_d(R)/4 + H_d(B0).

After z+1 blocks the rank is at most 2 H_d(B0), also for H_d(B0)=0
by rounding down. To turn this into a literal price use

    H_d(S) >= |S| M_d / 2^z,       M_d=sum_(j<=d) binom(z,j).

Indeed by the downward-closed independent monomials argument of
[compose Section 2](compose.md), their retained fraction decreases
by degree. Through degree z they span all |S| functions' coordinates,
so the fraction through d is at least the overall fraction. Therefore
at most 2 |B0| 2^z/M_d points remain. With the convention that a
failed reader returns zero, compare the actual answer to the known
table and XOR back all discrepancies by point indicators. A removed
point is always correct, even if it belongs to B0: the compiler
uses the **true** columns in (1). Thus no unknown exceptional-set
selector is printed.

For example 2^z/M_d<=2^(8 alpha^2 z) eventually, by the binomial
mode bound binom(z,d)>=2^(z H_2(d/z))/(z+1) and the second derivative
of binary entropy near 1/2. Total exceptions <=2^(n-12 alpha^2 z)
over the cosets in a direction fit even after the indicated overhead
and polynomial costs. The same applies with a polynomial factor for
different target-specific systems. This is separate from skipping
whole cosets by ordinary full lookup.

## 9. Q32 costs and limit

Take eta=alpha^2/32. The dimension z meets Q32's upper bound.
By (3) the sum over cosets and targets in either direction is
at most poly(n) 2^(n-alpha^2 z/4), which meets (32.1). One can
also tabulate failing cosets of total relative size <=2^(-eta n).
Use fixed ties and verify every product. [Q32](../fixed-subcubes.md)
Sections 2-4 then give the deterministic same-wire conclusion for
the original polynomial source bound, with eventual common length
2^floor((1-eta/64)n), including the routing dependencies there.
Use its six spare positions, exact correction, maximum with s(n)+6
for n>=2, fixed finite enumeration, n=0 empty and n=1 shortest
spelling with its parity exception. Outside the qualifying class
only correctness and length are asserted by the original fallback.
No claim concerns uniformity in a fiber. On qualifying endpoints
all choices use the table, so the full comparison gap is zero.

**Boundaries and remaining step.** At rank zero (2) retains its
constant coefficient, and a forced constant bit is covered by
one linear relation. Rank-deficient systems do not permit guessing
an arbitrary solution's free coordinates. If every table was
allowed as an extra column without requiring (4) to force the
answer, the condition would say nothing. In particular, adding
the output bit itself to the dictionary does not supply an
equation determining it. General polynomial-length words do not
come with a table-only dictionary exposing their checkpoints.
It remains to obtain enough such projections, or eliminate long
unobserved gaps without exceeding the degree budget. This does
not prove a fixed saving for unrestricted higher AND/OR depth
with parity or for arbitrary polynomial-depth circuits.
