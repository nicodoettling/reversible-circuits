# Q22. A deterministic compiler for layered threshold updates

20 December 2026. **Author proof, unconditional, restricted.**
This is an actual compiler for a class of endpoints, independent of
the conditional issuers Q9-Q21. It acts on the known table. A short
input spelling need not use the presentation that witnesses the
condition below. The class allows hidden affine input and output
coordinates, arbitrary fan-in affine conjunctions inside a threshold,
many layers and a sparse set of exceptions. The constant saving does
not depend on the polynomial bound on the number of input gates.

## 1. Statement

Use [December B](plan.md), N=2^n and h=floor(n/3). Fix rational
0<rho<=1/8. Put

    E=2^(n-ceil(rho n)), l=ceil(log2(n+2)), W=2^w,
    D>=1,  w>=0 integers,    D (w+l) <= rho n / 65536.              (22.1)

Allow different parameters satisfying (22.1) in the two directions.
Use the known table P of the permutation in that direction. Let
V be the binary vector space of functions on x spanned by 1, all
input bits and all bits of P(x), with addition XOR. A sign means
(-1)^f at a bit f. In particular signs of sums multiply. A **layer**
from a space V0 of known bits is allowed to adjoin any bits f in V
with the following property. For some real numbers c_g,

    sum_{g in V0} |c_g| <= W,
    (-1)^f(x) sum_{g in V0} c_g (-1)^g(x) >= 1                     (22.2)

outside at most E points. Each f can have its own coefficients and
exception set. Close the resulting space under XOR. Start from the
affine functions of x. The hypothesis is that D layers suffice to
contain every bit of P, in **both** directions. The real numbers
and layers are existential: no arithmetic oracle for them is used.

**Claim.** There is a bounded deterministic poly(N,s) algorithm with
the following properties on positive n-wire NOT, CNOT and two-control
Toffoli words of length <=s(n), any fixed polynomial s. For all
sufficiently large n it returns 2^floor((1-rho/200)n) positive
letters on the same wires with exactly the original permutation.
For every qualifying endpoint every spelling, including different
lengths, yields the identical complete word. The comparison gap is
zero even for arbitrary tests given both sources and any number of
calls. Outside the class length and correctness still hold; there
is no general comparison claim. Finite conventions as in Q2 apply,
including the unavoidable parity exception at n=1.

For example, one can take rho=1/16. All fixed polynomial W bounds
and D=o(n/log n) eventually fit. A fixed sufficiently small **positive**
multiple of n/log n also fits for a given polynomial W bound. The
algorithm tries every allowed integer pair in order. It may also
succeed when the sufficient condition is not known to hold.

## 2. A finite rule for adjoining a bit

All tests use only the table, and all quantities in the algorithm
are rational. At a stage with current space V0, enumerate every f
in V in fixed order. For each f perform the following independently
with the **same** original V0. Put

    m=8 W E,    eta=1/(4 W),      T=128 n W^2.

Start all N weights at one. Before each of T rounds, remove any point
of weight >active total/m, updating the total after each removal and
using fixed ties. Normalize the remaining weights to a distribution p.
Take a sign from the signs of V0 maximizing its weighted agreement
with the sign of f; fix ties by first index. If the correlation is
less than 1/(2W) decline this bit. Otherwise multiply the weight
of each active disagreement by 1+eta. After all rounds take the
majority of the T chosen signs, with either fixed tie convention.
Check directly that the number of errors is <=m(T+1)+1; decline if
not, including on premature exhaustion.

A bit satisfying (22.2) always passes eventually. Indeed, while the
rule runs, p gives mass at most 1/(8W) to the exceptional points.
The weighted mean of the signed left side in (22.2) is at least

    1-(W+1)/(8W) >= 3/4.

The constant one belongs to V0, so a sign may always be reversed.
The best correlation is at least 3/(4W). This argument works with
arbitrary real witnesses and on every distribution encountered by
the algorithm. There is no need to find c_g or the exceptional set.

During successful rounds the active total is multiplied by at most

    A=1+eta (1/2-1/(4W)).

Each retirement contributes a further factor <1-1/m. Up to the
first time half are removed the active total is >=N/2 and at most
N A^T exp(-d/m) after d removals. Therefore d<=m(T+1)+1 up to
and including that time. The latter is <N/2 eventually by (22.1),
so exhaustion does not occur. Any majority error still active has
weight at least (1+eta)^(T/2). But

    log A - log(1+eta)/2
      <= -eta/(4W)+eta^2/4 = -3/(64 W^2).

Thus the active error count is at most N exp(-6n)<1. This proves
the stated cap even for a tie. A sign declining early has not been
asserted to lack a representation; passing is all that is needed.

Enlarge V0 by the span of all passing bits. Retain the old basis,
then append just a maximal independent subset of the new ones,
together with their majority formulas in the old basis. All
dependence tests use the **true** columns of the known table,
not their approximations. The new space contains the promised next
space, inductively by monotonicity of (22.2). There are <=2n+1 basis
bits total no matter how many redundant features pass. At the end
require all output bits in the actual span. No test on the input
spelling is used to accept a stage or to order two candidates.

## 3. Price of composition and sparse correction

Each chosen sign is the parity of <=2n+1 earlier basis columns and
an optional complement. In a program substitute the earlier approximate
formulas, with no error lists inside the substitution. Outside the
union of the retained majority error sets all these substitutions
are exact by induction. In particular all final coordinate formulas
agree simultaneously outside at most

    (2n+1) [8 W E (128 n W^2+1)+1] <= 2^(n-3 rho n/4)              (22.3)

points eventually by (22.1). Compute the actual correction sets by
full verification. There is no union charge for the exponentially
many considered but discarded functions.

Use whole A5 products of identity or the prescribed 5-cycle, on
every initial state, rightmost first. Parity costs a constant times
the sum of lengths by the double-swap conversion of PS Section 3
and the [line proof](binary-route/report.md), Section 4.
A majority on T bits uses carry-save addition and a final binary
comparison, with fan-in two AND/NOT depth <=64 log2(T+2)+O(log log(T+2))
by the triple reduction counted in Q10 Section 5. Each AND costs
four copies in the worst path bound by a commutator; negation
inverts and appends a constant. Hence the logarithm of the expansion
factor for one layer, counting the parities and all constants, is
at most 1024(w+l) eventually: log2(T+2)<=8+l+2w. Output parities
and affine substitutions cost another poly(n). By (22.1) the log
length for one approximate coordinate is <=rho n/64+O(log n).

On the assignment bank of h-bit affine slices at a fixed routing
stage, the approximate part therefore costs at most

    poly(n) 2^(n-h+rho n/64).

Append the actual equality and XOR repairs to the **final**
coordinates. These slices are a partition, so the total per
coordinate, not per slice, is <=poly(n) 2^(n-3 rho n/4). Use
the bank for all needed tags. The two prices combined are
<=poly(n) 2^(n-rho h). No average-case guarantee for a particular
choice of chart or a particular slice is required.

Apply [PS Section 5](review-q9-q11/pooled-slices.md) at chi=rho:
choose b=floor(chi h/16), M=2^b, tag width l_tag=b+ceil(b/2),
and tuple bound parameter ceil(200/chi). Use the deterministic P7
chart choice checked in [Q2](local-graphs.md) Section 4, not random
testing. The fixed-stage bank just proved gives the candidate-label
bound B_lab=poly(n) 2^(n-chi h). As there, one side of a transition
specifies at least h bits, the others on that side are enumerated,
and each point is proposed once. The total price is at most

    poly(n) (N/sqrt(M) + M^5 B_lab + M 2^l_tag B_lab).

The three exponent savings b/2, chi h-5b and chi h-b-l_tag exceed
rho n/200 by a linear margin. This uses the same deterministic,
in-place routing argument, not the conditional approximate-pool
hypothesis or its random trials. The external-to-fork input here
is only P7, publisher/charts-v1.md on the uncommitted
campaign/xio-pairing-free-20261219 base 1172f72 pinned in PS.
Use the same two reserves, even residual for n>=4, full verification
and padding by NOT pairs and the five-letter identity. Enumerate
a canonical spelling on the fixed finite prefix as in Q2; a failed
large-size test may use its own spelling plus padding.

At most 2^(2n+1) distinct functions occur in V. All truth-table
operations, enumeration, elimination and vote lists have size
poly(N) at these parameters. The unnormalized weights have a common
denominator dividing (4W)^T and bit length O(T log(4W)+n).
For p, use the integer numerators divided by their active sum.
There are at most N retirements in a trial. The trial count and
the number of permitted pairs (w,D) are polynomial in N. Use
fixed deterministic conventions for every chart, basis and list.
This proves the claim without relying on selection of one
auxiliary solution by the caller.

## 4. Examples of the criterion

The indicator of simultaneous affine conditions on already available
bits is the average of parity signs. In detail the indicator of
g_1=...=g_t=0 is

    product_i (1+(-1)^g_i)/2 = 2^(-t) sum_{S subset [t]} (-1)^(sum_{i in S} g_i).

XOR is used in each exponent. The total absolute mass is <=1
after collecting terms, including inconsistent systems, the empty
system and repeated equations. This is only an existence calculation.
In particular an integer threshold of such indicators with
polynomial total absolute weight and threshold of polynomial magnitude
has a representation (22.2) with polynomial W: double the
integer score and shift by one to break ties. Completely unrestricted
affine arities are allowed. A final XOR with any already available
bit just multiplies the score by a parity sign. OR of polynomially
many systems, a single large majority, and their complements are
examples. A threshold of arbitrary real weights without a controlled
normalized margin is not included by this argument.

For a concrete family use arbitrary invertible affine changes of
the input and output coordinates. In the new coordinates let
x_1,...,x_D and y_1,...,y_D be corresponding **blocks** of equal
input/output widths, with

    y_i = x_i + H_i(x_1,...,x_(i-1), y_1,...,y_(i-1)).

Take arbitrary thresholds as above separately for the coordinates
of H_i. This is bijective by successive inversion. The same relation
gives (22.2) in the reverse direction, using y_i instead of x_i
in the final XOR. The transformed bits are elements of V even when
the affine changes are not given. In particular these examples
qualify for any spellings satisfying the source promise. The hypotheses
also allow arbitrary changes of up to E input-output pairs to other
values preserving bijectivity: the original feature relations on
the actual coordinates persist off these points, in both orientations.

For an explicit short NCT subfamily split (m+1)t controls into t
blocks of m selector bits and one input bit per block. Toggle one
other wire if at least one block has all selectors one and its
input bit one. This OR can be
implemented without computing disjoint certificates: use a balanced
AND/NOT formula for the OR of ANDs, and hence a polynomial-length
five-state product. For clarity about workspace, reserve two
additional bits, unused by this formula, and use the toggle target
and those two bits as the three-bit register. On that register
the desired unconditional flip is a product of four transpositions,
an even permutation. Factor it into 3-cycles and implement each
cycle conditional on the formula by a constant product of renamed
conditional 5-cycles on five of the eight states. This finite
factorization follows from generation of A5 by its 5-cycles. A
conditional 5-cycle on a literal uses even permutations on four
bits, realizable by the P7 local-letter rule or the explicit rule
below. No initial values of the reserve bits are assumed. The flip
on the target is the same at each setting of the other bits.
Thus m and t may both grow, for example m=ceil(log2 t), without
an arity or two-control count bound other than a polynomial.
Independent targets may reuse the same controls.

Here are elementary details of the four-bit implementation, to
avoid relying on a choice of universal gate convention. Two
Toffoli permutations on four wires can be chosen with their
four-point supports intersecting in just one point: use controls
1,2 with target 3 and controls 3,4 with target 1. Their
commutator is one 3-cycle, since just two constituent swaps meet.
Affine conjugation carries the ordered triple to any distinct
ordered triple of binary points (two distinct nonzero difference
vectors are independent). NOT and CNOT realize affine maps by
elimination and swaps. Thus all even four-bit permutations have
constant-length implementations. Use disjoint controls and target
within each letter, and only the stated input wires.

**Boundary.** Constant features work, including a zero-dimensional
unaugmented input. In the large-size argument E>=1 and m<N/2.
Strict inequalities in the retirement rule matter for ties. An
arbitrary short reversible word may have intermediate information
unavailable in the span of input and output coordinates. No
general small-mass threshold description or shallow layer bound
is proved. The result gives zero gap on the stated class, not
security for an arbitrary polynomial-length word.
