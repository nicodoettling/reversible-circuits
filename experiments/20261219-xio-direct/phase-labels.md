# Q182. Fit labels by rational phases using just tables

21 December 2026 on 146675c with the direct drafts.
[Q181](corrected-read.md), [Q121](universal-graph.md),
[Q130](formula-products.md), [December B](plan.md).
**Unconditional algorithm for a specified family of readers.
Conditional reduction, not all-input coverage.** There is no
encryption layer or security hypothesis in this note. Even
the table of labels can be chosen from the truth table by
the compiler. It is not available during evaluation.

## 1. Phase codes on a given partition

Let the domain have M addresses. Supply an integer matrix Y
with w>=1 columns, maximum absolute entry H>=1, and actual
programs for their signed bits. Give each address z a label
l(z) among K nonempty classes and write B for their one-hot
matrix. Inputs to the **compiler** are complete tables. A
phase code for these labels is a pair of real vectors t,a
such that

    Y t = B a mod 1,                                           (182.1)

meaning entrywise equality up to integers. A reader evaluates
only the left hand side. Two labels are identified if **every**
such code has a_i=a_j mod 1. This is an equivalence relation.
There is a deterministic polynomial-time algorithm in the
table and integer bit sizes computing the entire partition
into identified labels. For each nonidentified pair it finds
a rational code separating the labels by circular distance
at least 1/3. Rational numerators and denominators have
polynomial bit lengths. The eventual reader will not have
to store them at this precision.

**Construction.** Write C=[Y | -B]. Compute a rational basis
of the nullspace over the reals by elimination. If some basis
vector has nonzero difference on the two label entries, scale
it to give difference 1/2. This suffices for that pair.
For all other pairs the difference factors through the image
of C. Select independent columns of C giving a full column
rank matrix P of rank r, and select independent rows I there.
Put A=P[I,:], D=|det A|, J=P A^(-1). At rank zero the
nullspace step suffices. For positive rank all possibilities
for the integral column C(t;a) are

    J b,   b in Z^r,   J b integral.

For each such b there is a specified preimage with coefficients
A^(-1)b on the selected columns, zero elsewhere. Every other
preimage differs by a nullspace vector. Generate the allowed b's
by the columns D times the units and lifts of generators of

    { b in (Z/D)^r : (D J) b = 0 mod D }.                       (182.2)

Indeed reduction mod D followed by these lifts leaves only a
multiple of D. Use the row-by-row integer gcd construction of
[Q178](span-noise.md) (178.3). It keeps r generators even
for dependent subgroups, and needs no enumeration up to D.
All operations have polynomial bit cost by minor bounds:
D<=r! H^r and the same bounds apply to the replaced minors.
When D=1 the D times units already suffice.

Take the specified preimage of each generator. If every
difference on the given labels is an integer, all codes
identify them since the nullspace has already been checked.
Otherwise write one nonintegral difference as p/d in lowest
terms, d>=2. Using the inverse of p mod d and multiplication
by floor(d/2) choose an integer multiple with residue
floor(d/2)/d mod 1. Its circular distance from zero is at
least 1/3. This proves the claim without choosing a prime
or factoring any determinant. Ties throughout may use index
order and least nonnegative residues.

**Exact binary criterion.** For a nonconstant Boolean f let the
two labels be the answers and include the constant column one
in Y. There is a code separating them if and only if

    Y t = beta f mod 1    for some nonintegral beta.             (182.3)

Subtract the phase of the zero label using the constant
column. In particular beta=1/2 is possible if and only if
an integer column in col_R(Y) has parity exactly f:
multiply or divide by two. This proves the reading converse
to (181.10). The exact half-phase condition can be checked
by the same algorithm. A nullspace difference suffices, or
one of the generator differences must have **even** reduced
denominator. Odd denominators alone cannot generate 1/2
under integer combinations. In the even case multiply by
half that denominator. Constant answers are handled directly.

Other fractions really extend the criterion. For example take
Y with columns one and (0,1,3)^tr, and f=(0,1,0)^tr.
Any integral column in the real image has the form (b,b+c,
b+3c) with b,c integral, whose last two entries have equal
parity. But a third of the second column gives (182.3).
Even with binary columns one can use four variables x_i,
one row zero, the four rows sum_(j!=i) x_j and one final
row x_1, plus the constant column. Give answer one only
at the final row. Assign each x_i=1/3 and constant zero.
For an integral table with the required parity the zero
row forces an even constant, and the middle four rows
force the other contributions to be even. Inverting the
off-diagonal ones matrix gives x_1 an even numerator
over 3; if integral it cannot be odd.

## 2. Short literal comparison

Use any code from Section 1 with distance >=1/3 on i,j.
Let Q be a power of two greater than 64(w H+1). Reduce each
entry of t and a mod 1 and round down to multiples of 1/Q.
Using these rounded values, the circular distance between the
computed phase at an address and the rounded label phase
is <=(w H+1)/Q <1/64 for its **own** label. This uses
integrality of Y, and holds simultaneously at every address.
Hence the test of distance <1/8 from the rounded phase of i
is true at every i and false at every j. Outside those two
labels the test is still an ordinary well-defined Boolean
function. Evaluate with signed integer products and reduction
mod Q; no real arithmetic is needed by the reader. Choose
the least such Q, so O(log(w H+2)) bits suffice even when
the exact rational coefficients have much larger bit lengths.

Let m be the number of equivalence classes of labels, and let
the value for each class be the majority of its target answer
bits, breaking ties towards zero. Each pair of distinct
classes has a separating code for its representatives.
All labels in a class have the same phase in this code.
For each positive class AND its tests against **every**
negative class, with this positive class as i. OR the
results. This prints the designated bit on every address.
The empty cases are constants. Thus the algorithm constructs
the best agreement with the target among all classifiers
using the values of any number of (182.1) codes: indistinguishable
labels in this paragraph mean equality of phases, so no such
classifier can split a class. This is not a statement about
arbitrary other uses of Y.

In particular let s_z=(-1)^f(z). Its exact absolute signed
correlation on uniform addresses is

    sum_C | sum_(z:l(z) in C) s_z | / M.                        (182.4)

Use weights instead of counts for any given nonnegative
rational distribution on addresses. If the problem is exact
rather than prediction, require that no class mixes answers.
There is no need to test a conjecture about random classes;
all values in (182.4) can be calculated at compilation.

## 3. Additive price: a small number of rounded phases

There is a substantial price improvement over printing a
different phase computation for every pair. In particular
one does not have to multiply the label-table size by the
cost of evaluating a phase. For the application put M=2^k,
k=floor(n/3), and m the number of identified classes **after**
merging. All operations on tables here are at generation only.
A class means a member of this resulting partition. When m=1
just output a constant. Otherwise put

    p=n^2+2k+2.

Take the codes of Section 1 for every unordered pair of
classes. Form p new codes, each an independent sum of these
codes with individual independent uniform zero-one multipliers.
Use exact rational arithmetic mod 1. This is polynomial in N
even if all pair codes are different: adding polynomially
many rationals uses at most the sum of their bit lengths plus
logarithmic overhead. For each fixed pair, condition on every
multiplier in one sum except that of its own separating code.
The two possible differences on the circle have distance
>=1/3 from each other. At least one has distance >=1/6
from zero by the triangle inequality. Hence, except with
probability <=m^2 2^(-p), **each** distinct pair has some
sum with distance >=1/6. Verify this against the exact
tables. Return blank on failure. No independence of the
different pairs' events is needed.

Use the least power of two Q>=1024 p (w H+1) for the rest
of the construction. Round the coefficients of each new t
down as in Section 2; retain the exact class phases for the
proof. For code j the actual value at address z is

    r_j(z) = sum_l Y(z,l) floor(Q (t_jl mod 1))    mod Q.

Thus r_j(z)/Q differs from its class phase on the circle by
<=delta=w H/Q. We will apply the same shift to all addresses
for this j and take the high four bits. This defines 16 bins,
of width 1/16. At distance >=1/6 two class phases give
**disjoint** possible bins, since 1/16+2 delta<1/6. This
holds for every shift. A single class, however, may give
different bins at its different addresses near a boundary.

**Bounding the prefix count.** Count observed prefixes
*separately within each class*, so this count starts at m.
For the
next code choose an integral offset uniformly mod Q for the
moment. Within one class all the observed residues are within
circular distance delta of its phase. An interval of length
2 delta can meet at most two bins. For a uniform offset the
probability of touching a boundary is at most
16(2 delta+2/Q)<=1/p, by counting grid points within delta
of each of the 16 boundaries. This includes wraparound and
ties. Unless this happens no prefix in that class splits;
even if it happens each prefix at most doubles. The expected
new count, conditioning on all prefixes so far, is therefore
at most 1+1/p times the previous count.

Use the first offset attaining this bound by a direct scan
of Q possibilities, which is affordable with the parameters
of Section 5. This needs no random offsets during issuance.
After any number of steps the within-class count is at most
m(1+1/p)^p<3m. In particular the total number of distinct
observed prefixes, counted without class tags, is <3m.
After p steps each observed string specifies just one class
by the pair separation argument. No very long precision word
is required to force rounding to be identical inside a class.
The phase calculation will use only

    a=log2 Q bits,    c=ceil(log2(3m)) prefix bits.             (182.5)

## 4. Using the fixed slot as temporary storage

Use specifically the layout of [Q121](universal-graph.md)
Sections 3-4. At any boundary let z=m0 or m0-1 there,
where here m0=n-b and b=floor(floor(alpha n/10000)/16).
The z address bits split by a reversible linear change into
the k question bits u and z-k slot bits i. The remaining
n-z bits form a pile register. We need the predictor
**only on i=i0**, acting there as a prescribed triple on
the pile, and the identity elsewhere. The following
construction is for this localized action, not an ordinary
output bit on an unconditioned n-wire input.

On the specified slot, NOT conjugations make the slot bits
zero at entry, without any condition on u or the pile.
Temporarily use a+c+O_eta(1) such bits, subject to the budget
in Section 5. No operation needs initial zeros outside this
slot. We first specify a reversible calculation Z on u and
slot bits with one designated answer bit, correct when started
at this chosen slot. All operations are actual permutations
even on the other slots.

1. Begin with the code of the empty prefix equal to zero.
   Give distinct c-bit names to distinct **observed** prefixes
   of each length, using a fixed order. For step j, compute
   r_j(u) plus its chosen offset in an a-bit register by
   addition mod Q. Leave the input u unchanged.
2. Holding its high nibble d fixed, update the c-bit prefix
   name. On observed transitions with next nibble d this
   map is one-to-one: distinct old prefixes give distinct
   extended prefixes. Complete to a permutation for each
   d by matching the unused strings in order. Apply these
   permutations controlled by the nibble. A permutation on
   2^c strings takes fewer than 2^c string transpositions,
   and each one takes poly(n) positive gates with a spare
   wire by the path and borrowed-bit rule of [Q24](
   orbit-copies.md) Section 1. Keep u out of the permuted
   bits. The 16 controls cost just a constant factor.
3. Reverse the phase computation, which did not use the
   prefix name as data. This returns the phase register
   to zero at the specified slot. Reuse it for each step.
   At the last step a lookup on the name toggles the answer
   bit by the assigned class answer; use zero outside the
   observed names. On that slot it gives exactly the
   predictor of Section 2, even if a class split at a bin
   boundary.

For the phase calculation, add each column's rounded integer
weight, signed as needed, conditional on its individual input
bits. A constant addition modulo 2^a is a product of at most
a increments of suffixes starting at the nonzero bit positions
of the constant. Increment by toggling high bits first,
conditional on all less significant bits of that suffix
being one, and then toggling its lowest bit. These are
polynomial-cost controlled flips with a spare. A column bit
given as a formula of size S can be prepared and unprepared
in O_eta(poly(n) S^(1+eta)) gates using [Q130](
formula-products.md) Section 1 with a constant bank in the
slot: set its source bit to one on the specified slot by a
NOT, use the initially zero destination as the bit, then
reverse. Its other wires are restored. Arbitrary signed
integer columns may instead be split initially into signed
bit columns and their constant weights; charge w,H and the
bit prices for the layout actually used. This step does
not call a table of unprinted values.

**Localization on all inputs.** Undo the entry NOTs as part
of the inverse of Z. First run Z, apply a fixed local pile
triple controlled by its designated bit, and reverse Z. This
operation fixes all address bits, including the slot, on
**every** input. It applies either that triple or the identity
at every address, but the choice can be wrong away from i0.
Now take its commutator with a second pile triple gated by
the *original* i=i0. Use five pile labels; for example
(1 2 3) and (3 4 5) give a 3-cycle in their commutator
since conjugation fixes 4 and 5 and moves 3 to 1.
With the order A B A^(-1) B^(-1) it is (1 4 3).
Rename the five labels to obtain the prescribed triple.
At large n the pile has at least three bits. Each fixed
gated triple is implemented by the positive sparse even
rule in Q24 with the usual borrowed bits restored.
Outside i0 the second operation is the identity and the
first does not change the slot, so the commutator is
exactly the identity there regardless of Z's wrong answers.
On i0 the result is precisely the desired conditional
triple. Reverse the public coordinate change at the end.
The pile itself needed no initialization. This reasoning
does not presume that a gate acting on dirty slots will
preserve a subspace during its computation.

## 5. Deterministic selection and the Q121 bound

The random bits of Section 3 can also be eliminated, making
(182.4) the actual score with no loss. Use p=32(k+1) phases
instead, and require separation >=1/12 rather than >=1/6.
The same proof with the corresponding Q applies because
1/16+2 delta<1/12. At each step take the set of unordered
class pairs not yet separated. If it is empty, stop.

For a new sum of the same pair codes with independent fair
multipliers, the conditional expected cosine of the phase
difference for one pair is the real part of

    product_fixed exp(2 pi i b_j x_j)
       times product_free (1+exp(2 pi i x_j))/2,

where x_j is that pair's rational difference on code j,
and b_j the fixed zero-one multiplier. Before fixing any
multipliers the modulus is <=1/2 by the factor of the
pair's own code, since its distance is >=1/3. Average the
cosines over outstanding pairs. By successively choosing
the bit with the smaller approximate conditional mean one
can reach a sum with mean <=5/8. Indeed for J pair codes,
mean errors <=1/(32J) at each choice cost <=2/(32J) per
bit. One can approximate each complex exponential within
1/(256 J^2) and multiply the rational approximations
exactly: the product error is <=J times this tolerance
times (1+1/(256 J^2))^J. Use angles reduced to one turn.
For completeness, pi can be approximated from
4 integral_0^1 (1+x^2)^(-1) dx by integrating the finite
geometric series, with remainder at most 4/(2r+1) for
r terms. Then the Taylor expansions of sine and cosine on
[-7,7] have remainder <=7^(s+1)/(s+1)! after degree s.
This costs polynomial bit work even using a polynomial
number of terms, and no exact order test on real numbers.
Use exact rational comparisons to mark separated pairs.

An unseparated pair has cosine >3/4, all others at least -1.
Mean <=5/8 therefore leaves at most a fraction 13/14
unseparated. Since m<=2^k, m^2 (13/14)^p<1. This proves
deterministic termination. No branch enumerates all subset
sums of codes. The offsets and prefix updates are unchanged.

**Application.** Use Q121 Sections 1-4 with their exact law.
Fix rational 0<alpha<=1/8, 0<beta<1-alpha, and eta>0. Here
beta denotes an exponent slack, not Q121's correlation
parameter. Split columns into signed bit columns first, so
H=1; this may refine the identified classes. Count the
resulting actual digit dictionary. Let S_l>=1 be the sizes
of ordinary formulas for its columns, and write

    m + sum_l S_l^(1+eta) <= 2^((1-alpha-beta)k).              (182.6)

All terms are charges for actual supplied expressions,
not for the size of their value tables at generation.
Then both c and a in (182.5) are at most
(1-alpha-beta)k+O(log n). Their sum plus the constant
bank in Section 4 fits z-k>=2k-b-1, since b is as in that
section and k=floor(n/3). The slack is linear in n even
when b is floored. The p phases and their inverse passes,
the c-bit permutations, one lookup for the final class
answer, localization, and affine substitutions together
cost

    poly_eta(n) (m + sum_l S_l^(1+eta))                         (182.7)

positive NCT symbols, below 2^floor((1-alpha)k) eventually.
The p=O(n) passes use only the **same** bits each time.
The 2^c lookup expense is O(m) times a polynomial, not m
times the phase cost.

A precise sufficient task is thus to supply, by a uniform
deterministic table-only algorithm in bounded poly(N)
time on the Q121 questions (or blank), a dictionary and
label partition with (182.6) whose (182.4) averages at
least (n+1)^(-C) for some fixed integer C>=1, using Q121
with exactly this parameter. The algorithm may try any
polynomial-in-N number of layouts with public ties and
keep the best score computed by enumeration. It may read
the full permutation table and the whole question. It
does not get a preferred source spelling. No bit of the
label partition needs a short formula: only the columns
of Y do. The compiled answer is a function of u only.
The good-slot behavior in Section 4 holds for **every**
slot i0 and every requested triple, so the common shift
in Q121 can be ignored, with its marginal proof unchanged.
It is the direct conditional response in that argument;
this is not a request for initialized wires.

With that score bound for all sources (hence also their
inverses), Q121 gives the December B objective with eps
alpha/10^6 for every fixed polynomial source bound, rightmost
first, positive NOT/CNOT/Toffoli on n wires, N=2^n, exact
same permutation on every tape, fixed eventual length
2^floor((1-eps)n), bounded poly(N) generation, and **identical**
complete words for equivalent inputs even at different lengths.
The comparison includes both input words and any polynomial
number of fresh calls. Retain the Q121 finite conventions
and verification. This implication is subject to that
earlier proof chain. There is no general proof of the
score condition here, and labels chosen to contain the
desired answers need not survive the identifications.

One instance of the remaining investigation is to select
partitions of the row index into chunks by a small number
of known features and the answer bit. The question then is
how many opposite-answer chunks the phase equations **force**
to merge, not whether all rows have different signatures.
A singleton partition is always available, but if all
classes stay distinct it costs 2^k and violates (182.6).
The compiler selects layouts on actual Q121 questions.
No inference from arbitrary random Boolean tables is needed.

## 6. Discovering a partition from pairs

Here is one actual table-only algorithm when even the labels
are not supplied. It allows mistakes in the latent explanation
and does not require the algorithm to find its coefficients.
Fix Y and a nonnegative integer e<=M. For each unordered pair
of distinct addresses x,y form the row difference

    d = Y(x,:) - Y(y,:).

Consider all opposite-answer pairs u,v whose difference is
an **integer multiple** of d, including zero and either sign.
For d=0 use just zero differences. Greedily take a disjoint
collection in index order. Keep the link x,y if at most e
pairs were taken. Take all kept links simultaneously, with
no further requirement of joint consistency. Use their
connected components, including isolated vertices, as the
supplied labels in Sections 1-3. Merge the identified labels
as specified there and score by (182.4). This uses polynomial
table time even by direct enumeration and rational equality
checks. One can try all e. A stronger admissible rejection
test uses *all* opposite pairs identified by Section 1 with
only x,y linked and all other addresses separate. This still
uses polynomial time and includes every multiple above.

Here is a guarantee for this algorithm. In the proof only,
let phi be **any** tuple of rational phases of Y, with d0
distinct observed values. Suppose a bit assignment to those
values has at most e wrong addresses. Regard the values as
points of G=(Z/D)^r by clearing a common denominator D, for
r phases. Let L be the subgroup generated by

    phi(x)-phi(y) for every kept link x,y.

No knowledge of phi,D,r or L is needed. The number m charged
by the algorithm and the achieved correlation obey

    m <= d0,
    score >= (1/M) sum_(A in G/L)
                      | sum_(z:phi(z) in A) (-1)^f(z) |.        (182.8)

**Proof.** Whenever phi(x)=phi(y), every opposite pair
considered for this link has equal phi values. In the
stronger test this holds because every individual coordinate
of phi is an admissible code on that one-link partition.
At least one endpoint of each such opposite pair is an
error of the latent assignment. Disjoint pairs use disjoint
errors. Thus all within-value links are kept, proving
m<=d0. In particular this first inequality is not a packing
heuristic.

Conversely every final identified class lies inside one
coset of L under phi. Indeed if g is not in L there exists
a row a of r residues with a L=0 and a g!=0 mod D. To see
this, take a primitive complex Dth root w and sum

    sum_a sum_(l in L) w^(a (g-l)).

Summing over a first gives zero by a nontrivial geometric
sum. Summing over l first gives zero unless a kills L,
by translating l by one group element. If every such a
also killed g, the total would be positive since a=0
contributes |L|. This proves separation. For D=1 the
premise g outside L is empty. The phase a phi / D,
interpreting phi here in residue coordinates, is a code
on all the link components since it is constant along each
edge. It separates the two cosets with difference g. So
Section 1 cannot merge them. Summing the absolute signed
mass over the finer partition gives (182.8) by the triangle
inequality.

For example, if every pair of distinct observed values has
a translation producing more than e disjoint conflicts
**in the collection actually taken for that pair**, no
spurious link occurs, L=0 and the score is >=1-2e/M.
For a sufficient test independent of greedy order, existence
of more than 2e disjoint conflicts suffices: every edge of
a disjoint packing meets the greedy maximal matching and
each greedy edge can meet at most two of them. With e=0
one opposite pair for each cross-value difference suffices.
At the other extreme, a constant phi and e>=M/2 can make
the first bound trivial while the second is just the bias.
This is why getting the size down alone is not progress
on the score in (182.6).

As an application one can take one-hot columns of short
projections of the address. Any additive table in those
projections gives admissible phases for the *proof*, even
when its summands are missing. Differences of rows agreeing
off a given block then depend only on that block's change.
A conflict in any context is a witness at zero error.
When several blocks differ this simple context argument
can have no alternate context at all. The outstanding
issue is a family of affordable dictionaries and a score
guarantee on the Q121 distribution for **every** short
source, not the ability to enumerate e or compute the
observed score for a proposed dictionary.

## 7. Reproduction and limits

At 146675c with the direct drafts, from the repository root,
Python 3.14.4, standard library, deterministic inputs:

    python3 -B experiments/20261219-xio-direct/check_phase_labels.py

[Record](phase-labels-results.json). The one-column test compares
38,400 label pairs to an exhaustive grid; with row entries from
-1 to 2, the gcd of within-label differences is zero or divides
12. At zero the free circle distinguishes every pair with
different values, already witnessed on that grid. The prefix
examples have two columns with phases 1/p for p=3,5,7 and
include negative values. Each record gives the number of
addresses, extra splits, final distinct prefixes and entries
in the checked transition permutations. The examples deliberately
include splits; they do not depend on identical rounding inside
a label. The slot check examines 4,096 settings using invertible
maps of the entire three-bit slot and both true outputs.

Finally on all Boolean tables at seven successive integer
addresses, 2,688 cyclic label choices verify the two bounds in
(182.8), with 1,588 cases having a positive minimum error count.
In **1,008** cases the achieved score was strictly below that
from the hidden labels themselves. This explicitly rules out
crediting this particular merge rule with the entire latent
score merely because all within-value links survived. It does
not estimate any Q121 average. These checks cover stated
identities, not a gate implementation or all of the proof.
