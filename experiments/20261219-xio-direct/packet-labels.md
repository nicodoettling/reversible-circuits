# Q27. From many short symmetries to a table-only compiler

20 December 2026. **Author proof, restricted, unconditional.** Use
[December B](plan.md), N=2^n, all fixed polynomial bounds on the
given positive NCT words. Rightmost acts first; vector addition is
binary. No security premise. This proof uses neither a supplied
change of basis nor a supplied splitting of the input.

The issue in [Q26](two-charts.md) is that the dimensions can be
large without an apparent polynomial-size list of the relevant
spaces. Here, in a different sufficient regime, we need not find
the spaces. The linear degrees of freedom in the proof are used
twice: binary ones to separate edges, real ones to keep the set of
displacements short. The selected relations need not be permutations.

## 1. Statement

Put eta=2^(-28), a=floor(eta n), R=2^a, k=floor(a/256),
d=floor(k/100). Work at sufficiently large n. For an involution C
on the n-bit points, write

    U(C) = span { Cx+x : all x }.

Suppose a C-invariant set Z of at most N R^(-1/4) centers is
available on a deterministic poly(N) list on the table. Require
that its indicator circuit (fan-in two AND/NOT, depth <=a+O(log n))
also be constructed in deterministic poly(N) time from the table.
Suppose there are R permutations S_i, not supplied, with

    S_i C = C S_i,                                                 (27.1)

and for all but <=N R^(-1/4) points x there is an i with S_i x
in Z. Require also the following bounds for each i separately:

* S_i x+x takes at most R^2 different values;
* it depends only on at most 4a linear forms of x, not necessarily
  specified, independent, or common to the different permutations.

**Claim.** If C is even, it has an exact deterministic table-only
n-wire positive NCT synthesis of length <=poly(n) N/2^k in time
poly(N). The S_i are not given. In particular no basis search on
the 4a forms is necessary.

For P the input permutation use C_b=P^(-1) T_b P, T_b translation
by b. If the claim applies for d independent b, the [Q24 Section 2
assembly](orbit-copies.md) gives December B for this class, with
eventual public length, for example,

    2^floor((1-eta/100000)n).                                      (27.2)

Check the claim for every b!=0 and all proposed Z by running the
bounded algorithm and verifying the actual length and table, not by
testing for witnesses. Take independent passing b greedily. Use
fixed orders and ties everywhere. Apply the same finite conventions,
verification, spare slots and fallback as Q24, including n=0,1. The
positive exponent slack absorbs polynomial costs. The complete
printed word agrees literally across all spellings of a qualifying
endpoint, even across arbitrary numbers of calls. On ordinary
nonqualifying fallback only length and exactness are asserted.

### A sufficient count and position condition

For illustration allow a spelling with unlimited affine gates and
at most n+floor(a/4) Toffolis. Split in execution order into F1,F2,F3,
filling F3 with up to floor((n-a)/2) Toffolis from the end, then F1
with up to 2a from the start. In coordinates after F1 identify its
affine linear part with the identity by a linear change. Thus

    F1(x)=x+c+e(x),   e(x) in E,   dim E<=2a,

and e depends on <=4a linear forms. Indeed propagate each Toffoli
target through the subsequent affine parts. Each control depends
only on the corresponding propagated affine input form, a constant,
and the earlier gate products; two forms per Toffoli suffice. The
inverse also preserves each displacement modulo E up to c.

Let B be the dimension >=a space of translations passing backwards
through F3 as translations. Let K be the space of translations at
the start of F2 passing through F2 as translations, using the zero
control constraints in [Q26 Section 3](two-charts.md). For large n
the middle count is <=n/2-5a/4+1, so dim K>=5a/2-2. For b in B
the involution F1 C_b F1^(-1) commutes with T_u for every u in K.
Consequently

    S_u = F1^(-1) T_u F1

commutes with C_b. Its displacement lies in u+E and is a function
of the same <=4a input forms as e: solution of F1(x+v)=F1(x)+u
depends on x only through those forms, since v is the unique
solution of v+e(x+v)+e(x)=u.

Here is the **extra position condition**, separately for at least
d independent b in B:

    dim ((K+E+U(C_b))/(E+U(C_b))) >= a.                            (27.3)

No list containing E is needed. In the proof select an a-space
inside K projecting injectively modulo E+U(C_b), and take its R
permutations S_u. For each x, all R images project differently even
modulo just U(C_b), since S_u x+x belongs to u+E.

Take the quotient by U(C_b) in any table-chosen basis. Try as Z
the inverse image of zero under each affine hash on this quotient
to floor(a/2) bits, using a binary Toeplitz matrix and a bias.
There are poly(N) choices. For a nonzero difference vector a
uniform Toeplitz matrix gives a uniform result: solve for the
diagonal variables meeting its first nonzero coordinate in
successive rows, as those in the later columns have smaller
row-minus-column index. With independent bias the two values
are independent uniform. Thus expected |Z| is N 2^(-floor(a/2));
for fixed x the number of hits among the R images has mean
R 2^(-floor(a/2)) and variance at most that mean. The probability
of no hit is <=2^floor(a/2)/R. Averaging the sum of center and
miss counts gives a choice meeting both bounds. Its indicator
has depth O(log n) and it is C_b-invariant. Just run the compiler
on every size-eligible choice. No assertion that this rank condition
follows from the count. The outside control forms in this example
may use arbitrary CNOTs; no cost bound on their coefficients occurs.

## 2. Separating labels, independent of the number of solutions

Work with ordered pairs of points (x,z), written (x,v) with z=x+v.
The induced involution on pairs is

    J(x,v)=(Cx, Cx+C(x+v)).

Compute a basis over F2 of the functions L(x,v) invariant under J
whose restriction at each fixed v has degree <=4a in x. Set up
the linear equalities on the whole pair table using the squarefree
monomial coefficients as unknowns. Write lambda(x,v) for the vector
of basis values. It includes by linear combination **each**
indicator 1[S_i x=x+v]: invariance uses commutation, and any
function of 4a binary forms has degree <=4a. Therefore for a true
edge x -> S_i x its label is unique among **all** edges from x
and also among **all** edges into S_i x, by bijectivity. We do
not require uniqueness for all edges.

Use at most 5n linear combinations of the basis columns preserving
all label inequalities. For every unequal pair of labels a uniform
linear functional agrees with probability 1/2. Halve the number of
still unseparated unequal pairs at each round by fixing the bits
of this functional one by one to minimize the conditional expectation:
a pair still differing on an unfixed bit contributes 1/2, and all
others contribute zero or one. There are <N^4 pairs initially.
This compression preserves all equalities too. Continue to write
lambda for the compressed label. This limits the later formula
cost despite the potentially very large dimension of the system.

## 3. Covering by invariant scores with a short displacement list

For a fixed v, let D_v be the x for which x+v is a center and the
edge label is unique in its whole row and column. This **global**
test is only done in the compiler. Start with all sources uncovered.
While the uncovered set A has size >2N R^(-1/4), seek v and a score
f(x,w) that has the following properties, with W=R^6, delta=R^(-160):

    sum of absolute coefficients <=W in the dictionary
         1[w=u] (-1)^(l x),    all u,l;
    |f - f composed with J| <= delta everywhere;
    (1/|A|) sum_(x in A intersect D_v) f(x,v) >= 1/(4 R^3).        (27.4)

There is a witness with zero discrepancy and twice the last bound.
For at least half the points of A some S_i x is a center.
There are at most R^3 choices of (i,v) with v=S_i x+x.
Some fixed choice covers at least
|A|/(2R^3) sources. Use the whole permutation indicator for that
i, nonnegative on the other sources too. For each of its <=R^2
displacements, the Boolean condition on <=4a bits is a linear
combination of their parity signs with each coefficient of magnitude
<=1. This follows by the binary Fourier inversion identity obtained
by summing all parity signs at a difference of two inputs. Substitution
of linear forms only combines coefficients. This proves the claimed
absolute norm bound even when the forms are dependent.

Here and below the procedures are capped on all inputs. One explicit
finite algorithm for (27.4) tries all v. For each v use the atoms
plus and minus W times each dictionary member, and zero. Write the
inequalities with zero required discrepancy (both signs), and the
last bound strengthened to 1/(2R^3), as linear left sides minus right
sides >=0. Divide those scores by 4W so on every atom they are in
[-1,1]. Start all constraint weights at one, put gamma=delta/(16W),
and for ceil(16(n+1)/gamma^2) rounds choose an atom maximizing
weighted sum of scores. If that sum is negative skip this v.
Otherwise multiply each weight by the factor (1-gamma*score).
Use the average atom as f. For the witness v an exact convex
combination is feasible, so total weight
never increases and this trial cannot be skipped. For any one
constraint the log of its weight after t rounds is at least

    -gamma sum scores - t gamma^2

by log(1-u)>=-u-u^2 for |u|<=1/2. Total initial weight is at most
2N^2+1. Hence average score is >=-2 gamma, giving loss <=delta/2
in the original inequalities. This implies (27.4). Check directly.
This uses <=R^340 atoms eventually, of which only one displacement
is mentioned per nonzero atom. All scanned sets, rounds, rational
bit lengths and total bit work are polynomial in N. Denominators
may be cleared using the common |A| and powers of two.

Record the score. Cover all x in A intersect D_v with f(x,v)
>=1/(8R^3). Since f<=W, these comprise at least 1/(8R^9) of A.
Thus <=ceil(16(n+1)R^9)<=R^11 scores suffice. Put

    tau=1/(16R^3).

For each score include in a public list S every displacement whose
total absolute coefficient for that score is >=tau. Thus |S|<=R^21
eventually, and any edge attaining any score >=tau has its shift
in S. This argument uses the norm, not the number of sampled atoms.

Use edges from x into Z whose **maximum** score reaches a common
threshold t in [tau,2 tau]. Every covered x has an eligible edge
unique in its full row and column, including at the upper endpoint.
Choose t so that at most

    B <= 2N R^21 delta/tau <= N R^(-130)                           (27.5)

ordered edges disagree in eligibility with their images under J,
eventually. Indeed the center condition is invariant, the maximum
scores differ by <=delta, and a mismatch requires at least one of
the two shifts to be in S. Thus at most 2N R^21 edges can contribute
to the average and each contributes at most delta/tau. Average a
uniform real threshold and choose among midpoints of the rational
break intervals. There are only polynomially many breaks.

## 4. Grouping without an invariant matching algorithm

Retain the eligible edges whose label is unique at both endpoints
**among the eligible edges**, with source and destination as distinct
roles. At each source with some retained edge take the one with
smallest label. Send that source to its destination z with this label
as its ordering key. If none was retained, send x to x with a special
key distinct from all ordinary keys. At most 2N R^(-1/4) sources use
this fallback by Section 3. Thus there are at most 3N R^(-1/4)
nonempty destination lists. The keys are distinct within each list
by column uniqueness and the special key convention. The list sizes
m_z are <=1+|S|<=R^22 since every assigned displacement is in
S union {0}. One need not find a perfect matching.

The resulting assignments are transported by C, including the keys,
up to the following explicit charge. Mark the sources and destinations
of edges mismatched in (27.5), at most B of each, both sets C-stable.
At an unmarked source with no eligible edge into a marked destination,
all incident eligible edges and the eligible stars at their destinations
correspond bijectively under J, with equal labels. Thus the assignment
transports, including when both sources use fallback. There are at most
(1+|S|)B exceptional sources. Discard in the analysis every list touched
by an exceptional source and its partner list under C. These contain
at most 2(1+|S|)B R^22<=N R^(-80) points eventually. On the other
lists the correspondence of members is bijective and order preserving:
apply the same argument to the partner. These assertions are about
the actual selection algorithm, not a simultaneous choice of S_i.

## 5. From lists to intervals without a full prefix table

A chart will place each list on one interval. The difficulty with
ordinary prefix sums is that a large table of starting offsets is
not a cheap bit predicate for the routing algorithm. Use bins of
size M=R^40 instead. Hash z to a bin by the leading n-40a bits of
an invertible linear change with a fixed basis for the remaining bits.
Write L_j=sum m_z in bin j. There is a deterministic change with

    sum_j (L_j-M)^2 <= sum_z m_z^2 <= N R^22.

Indeed for two distinct z the chance of collision under a uniform
invertible change is (M-1)/(N-1)<=M/N. Expand the squares and use
sum m_z=N. Fix independent rows one by one minimizing the conditional
expectation. After i chosen bin rows the probability for an as-yet
unseparated difference is (M-1)/(2^(n-i)-1), by uniform completion
on the nonzero remaining strings. Complete the other rows in any
fixed order. By Cauchy-Schwarz, sum |L_j-M|<=N R^(-9).

Within a bin order the M possible z by their remaining bits, then
the sources assigned to each z by their keys. Map a source to the
bin and zero-based rank in that order. Keep only the first M
positions of each bin. This is a partial bijection with at most
N R^(-9) missing points on either side. Match the leftovers
deterministically, and if necessary interchange two images to make
the completed chart A even. Both the forward and inverse functions
can be computed off at most N R^(-9)+2 arguments by small formulas:

* Forward: compute the assignment, get its bin, enumerate all M
  possible z there. For each, the only possible sources are z+w
  for w in the distinct list S union {0}. Compute their assignments
  independently and check the destinations. Count the valid ones
  preceding the requested destination and key, retaining the low
  40a count bits. For a kept source this gives its exact position.
* Inverse: use the same enumeration for the supplied bin. For each
  valid proposal count all preceding valid ones in parallel. Select
  the source with the specified **full** rank, using zero if absent.
  There are no duplicate valid proposals. This is correct on the
  range of the partial bijection, before any parity adjustment.

Here are deliberately loose depth bounds in the fan-in-two AND/NOT
model. A label bit at a fixed displacement uses at most
sum_(j<=4a) binom(n,j)<=R^128 monomials eventually by
( exp(1) n/(4a) )^(4a). Form their parity by a balanced XOR tree.
For each score at a specified shift, count its signed parity atoms
and compare to a fixed integer threshold computed in advance.
No long rational denominator is an input to a formula. This uses
at most R^340 terms. For specificity, counting up to R^400 terms
of polynomial bit width followed by comparison uses depth at most
40000a+O(log n): parallel triples become two words by bitwise
full adders of depth <=24, retaining enough high bits. Until a
constant number remain the count falls by a factor at most 4/5
per layer, then use carry look-ahead by all propagate/generate
intervals in parallel. At most 4 log2(number of terms)+O(1)
layers suffice. Signed sums of signs reduce to counts, including
constant zero terms by deleting them and adjusting the threshold.

All comparisons to test uniqueness and least label use parallel
candidates indexed by shifts from S at each endpoint, not a walk
along a list. Column tests at z try z+w as the source. Reduce
conjunctions, disjunctions and multiplex bits by balanced trees.
The center test has the stipulated depth. In particular one
assignment has depth <=60000a+O(log n): after the scores and
labels, a maximum test is an OR over <=R^11 choices, uniqueness
and selection each use simultaneous comparisons and reductions on
<=2R^21 choices, then a bitwise multiplexer. Here an OR or AND
reduction on R^q inputs has depth <=qa+O(1) by De Morgan's law,
and two n-bit strings compare in depth O(log n) by all first
differences in parallel. Each chart direction uses at most two
successive assignment stages and a parallel rank computation on
<=R^62 proposals. Thus depth <=300000a+O(log n) suffices even
with the final comparison and multiplexer. No enumeration here
uses unknown chart data as constants. The binary linear changes
cost O(log n) depth.

Compile each formula after any affine restriction to an identity
or fixed 5-cycle on all five states as in [Q22](threshold-layers.md):
AND by a commutator with four child uses, NOT by inversion and a
constant. Thus the gate count per formula is <=2^(n/16) eventually.
Use [PS Section 5](review-q9-q11/pooled-slices.md) and its cited P7
routing as in Q22, with chi=eta. For clarity, at any fixed routing
stage choose the side with at least h0=floor(n/3) address bits,
leaving h0 as variables and specializing the other n-h0 bits in
that chart. The parallel slices partition that whole side. Repair
formula errors on each slice by equality tests on the actual
exceptional points found in the complete table, XORed into the
formula bit. Hence the total per coordinate is at most

    poly(n)( 2^(n-h0+n/16) + N R^(-9) + 2 ) <= 2^(n-eta h0)

eventually, **not** a per-slice charge for all errors. This is
exactly the bank bound used in PS. The explicit price there
with b0=floor(eta h0/16), M0=2^b0, l=b0+ceil(b0/2), is

    poly(n)(N/sqrt(M0) + (M0^5 + M0 2^l) 2^(n-eta h0))
        <= poly(n) N/2^k.

This gives A and its inverse exactly on the same wires. This is
the deterministic, even-table portion of that proof only: no
random issuer, hardness assumption, or syntactic fallback for A.

## 6. Transport and repair

For each undiscarded pair of lists retain the common initial part
that survived bin clipping on both sides. The matched parts are
contiguous intervals of equal length in the chart before the possible
parity adjustment. Their ranks agree under C by Section 4. The number
of lost points is at most the Section 4 charge plus twice the total
bin overflow. Include an additional four possible disagreements
for changing two chart images and their partners under C.

Permute the matched intervals in pairs and act by identity on their
complement. The cut count is O(1+N R^(-1/4)), since this many
lists suffice and gaps between intervals need only one piece each.
Use [Q25 Section 2](rooted-types.md) interval rearrangement at
poly(n) times that cost, including discrepancies. Compose with A
first and its inverse last. The resulting even word differs from
C at <=poly(n) N/2^k points. Repair the exact even residual by
[Q24 Section 1](orbit-copies.md). This proves the claimed price
and exact synthesis.

## 7. Scope

For C an ordinary translation, independent complementary translations
give the desired symmetries with constant displacements, and the simpler
D2.1 test already works. If C is the identity it is harmless to pair
a list with itself. No distinctness of the S_i was needed except in
the proof of coverage from (27.3). The table algorithm explicitly
rejects an oversized list, a missing score, an overflow of a formula
bound or a failed verification instead of using promises on arbitrary
inputs. All constants are asymptotic, as in Q24.

**Remaining step.** A supply of commuting permutations alone is
insufficient for this argument. They must reach a sparse, cheaply
recognizable C-invariant set from almost every source. If all K
motion vanishes in the quotient by E+U(C_b), the hash proof gives
no such set. The method does not establish (27.3) from a Toffoli
count, much less from a general polynomial size bound. Neither
perfect matching extraction from a linear system nor knowledge
of the witnessing circuit was assumed.
