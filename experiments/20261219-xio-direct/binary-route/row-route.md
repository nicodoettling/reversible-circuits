# Canonical labels for overcomplete signal spaces

20 December 2026. **Keep, partial; author proof.** Direct,
unconditional [December B](../plan.md). N=2^n, any fixed polynomial
source bound s(n), positive n-wire NOT/CNOT/Toffoli with the usual
distinct wires and unordered controls. Rightmost acts first. The
goal is equality of complete published words, not uniformity on a
fiber. This extends [the frame search](meeting.md) by dispensing
with the search for individual frames. It uses no external premise.

**Main result.** The overshoot can be any fixed fraction below
one, with a condition on the **row sets** of the public spaces.
A low-degree test for membership up to a small exceptional set
suffices. The compiler constructs such tests by elimination in
one version. They are only required at checkpoints a small
*linear* number of Toffolis apart. No basis of a true frame,
candidate true frames or choice of the transition gates is supplied.
The row-set condition is additional; it is not inferred merely
from the dimension bound.

## 1. Statement

Fix rational 0<=delta<1 and use

    gamma=1-delta,    theta=gamma^2 / 2^18,
    b=floor(theta n),    M=2^b,    m=n-b,    g=floor(b/4).

Use sufficiently large n below. A public space D of functions
from the N records to F2 contains 1. Write r=dim D-1=n+k,
0<=k<=delta n. Choose a deterministic basis modulo 1 with
specified representatives. On record x the vector of their
values is z_D(x), with row set S_D inside the r-bit cube.
Require distinct rows. All spaces and their order must be
computed from the endpoint table P alone and public parameters
in bounded poly(N,s) work. The initial and final spaces are
[id] and [P], with the actual input and output bits used for
their coordinates. We can replace oversized end spaces by these.

Suppose there is a polynomial sequence D_0,...,D_t as above
containing the corresponding true frames [F_i] of a computation
of P. Between successive checkpoints allow arbitrary invertible
affine changes and <=g Toffolis. This is a witness, not data
needed by the algorithm. It suffices to subsample a longer
sequence having this property.

Write D^{[j]} for the span of products of at most j elements,
including the constant. Equivalently evaluate all square-free
monomials of degree <=j on z_D. Define the degree-b closure
of S_D to be

    Z_D = {z : p(z)=0 for every polynomial p of degree <=b
                     vanishing on S_D}.

In addition to the dimension and checkpoint conditions assume

    |Z_D minus S_D| <= N/M^2                                     (R1)

at each retained space. This can be checked on the actual tables.
Changing affine basis does not affect (R1).

**Theorem (proved).** On these endpoints there is a deterministic
poly(N,s) compiler to identical complete positive words on the
original wires, of eventual public length

    2^floor((1-theta/8)n).                                        (R2)

This includes all spellings of a qualifying endpoint, regardless
of their own intermediate spaces. The gap is zero for every
number of calls, including both descriptions as side information.
Outside the class there is only the ordinary verified fallback.
No new statement about uniformity or the comparison on arbitrary
polynomial-size circuits is made.

More generally replace (R1) by the availability of deterministic
public whole-product five-state programs testing membership on
the r-bit cube with <=N/M^2 total wrong inputs (either kind),
of length <=poly(n) 2^(gamma n/8), built in poly(N,s) work.
These are intermediate programs in the proof, not oracles or
extra output wires. Section 2 gives the construction from (R1).

## 2. Two local facts

**Membership.** Compute the linear space of coefficients of the
vanishing polynomials by elimination. Its common zero set can
already be tested with <=r+1 linear combinations of its basis.
On the remaining points outside Z_D a uniform combination is
one with probability 1/2 at each point. Fix coefficients one
at a time maximizing the expected number removed. At a point
the expectation is either 1/2 or determined by the fixed terms,
so table scans suffice. After r+1 choices nothing remains.
Use AND of the zero tests. There are <=2^(gamma n/8) monomials
per polynomial for all large n, since

    sum_(j<=b) binom(r,j) <= 2^(2n H_2(theta))
                            <= 2^(2 theta log2(e/theta) n).

Here use r<=2n, r>=n, monotonicity of binary entropy below
one half and the binomial expansion at the cutoff fraction;
2 theta log2(e/theta)<=gamma/8 follows for 0<gamma<=1 from
the displayed choice of theta. Whole-product parity of the
monomials and an outer balanced conjunction cost a polynomial
factor, as detailed in Section 5. All enumerations including the
ambient cube of size <=N^2 are polynomial in N.

**Interface between spaces.** For adjacent D,E compute

    C = D intersect E,     J = D^{[g+1]} intersect E^{[g+1]}.

Then C has fibers of size <=2^g, meaning that at most this many
records agree on all its functions. Indeed two consecutive true
frames across a single Toffoli share a subspace of codimension at
most one in each, and affine operations do not change the frame.
Intersect successively within the starting frame, losing at most
one dimension per gate. At least n-g affine coordinates of the
starting frame remain, proving the bound. Moreover J separates
all records. Each starting coordinate is a polynomial of degree
<=g+1 in the final frame by backwards substitution through the
inverse word: a square-free monomial can gain at most one degree
when its one target variable is replaced. Thus the starting frame
is contained in J. For a single gate one can even take a single
additional function in J to distinguish all doubletons of C:
if any occur, the shared hyperplane of the true frame already
separates all but pairs differing by one fixed direction, and a
complementary bit distinguishes those pairs. The equations for
that function are linear. We use the general J instead.

In what follows it suffices to check the two fiber/point tests
directly. There is no need to test whether D and E contain frames
one gate apart. Express any chosen element of C as an affine
function on either row cube and any element of J by a degree
<=g+1 polynomial on either cube, by elimination. The two
expressions need agree only on the N genuine records. This is
the reason no composition of successive membership programs is
needed.

## 3. Shared addresses and canonical order

For each interface choose a common bucket address H of m bits
from independent uniform elements of C, and a tag of 4b bits
from independent uniform elements of J, all choices to be fixed
deterministically below. Thus each side can evaluate exactly the
same address and tag on true records. At the two outside ends
use the first m bits of the original input and output respectively
and their remaining b bits as tags (padded by leading zeros).
Number buckets lexicographically.

To pass through D_i connect its entering and leaving interfaces
by way of a fresh middle address of m independent uniform elements
of D_i. Change one address bit at a time, first to the middle
and then to the leaving address, in fixed order. At all internal
positions use independent uniform 4b-bit tags from D_i. The two
endpoint interfaces of this traversal keep their specified tags.
A change between these two positions is made **entirely in the
coordinates of D_i**. Repeat over i. There are poly(n,s) positions.
Consecutive addresses share m-1 affine functions.

For any one position write c_a for its bucket counts and put

    W=sum_a (c_a-M)^2,      Z=number of ordered distinct record
                            pairs with equal address AND tag.

Then E W <= 2 N 2^g and E Z <= 3 N/M^3. To verify the first bound,
for two records differing on the C part of a mixed address,
collision probability is 2^(-m), since the D_i part separates
all records before sampling. The <=N 2^g exceptional ordered
pairs may cost one each. Add the diagonal and subtract N M.
For a fixed outside address mixed with t random D_i bits, the
remaining m-t bits have exactly equal counts, and each distinct
pair agreeing there collides with probability 2^(-t); this gives
E W<=N. Pure middle or interface positions obey the same bounds.
For the second bound multiply the expected distinct bucket-pair
count by 2^(-4b) since the tag space separates points; at the
fixed ends Z=0.

Minimize the sum over positions of W + M^3 2^g Z by conditional
expectations. Each address and tag is sampled by coefficients
on its space's basis. Collision events are linear equations on
the unfixed binary coefficients, even when an interface is
shared. Exact probabilities are zero or powers of 1/2 computable
by elimination. There are at most poly(N,s) variables, events
and bits in the arithmetic. Fix ties deterministically. We have

    sum W <= poly(n,s) N 2^g,      sum Z <= poly(n,s) N/M^3.       (R3)

All m affine forms of each address are linearly independent
modulo constants on the ambient cube at the incident space(s).
Otherwise at most half the buckets occur, giving W>=N M by
Cauchy-Schwarz, impossible eventually by (R3) and g<=b/4.
In particular fixing m-1 unchanged bits leaves exactly k+b+1
free coordinates of that cube. Independence is a consequence
of balance; it does not have to be imposed during minimization.

**Ideal label at a position.** In each bucket keep the first
min(M,c_a) records in tag order, breaking ties by original input.
Put them at their zero-based ranks in the M slots. Map all
overflow records to all remaining slots by one fixed ordering.
This is a bijection on N records. In particular at a shared
interface the two incident spaces give exactly the same ideal
labeling, even on tied or overflow records. The outside labelings
are the actual input and output. Across all positions the total
number of overflow records is at most

    poly(n,s) N sqrt(2^g/M)                                      (R4)

by summing Cauchy-Schwarz with N/M buckets and (R3). We never
implement an individual ideal labeling or need it to be even.

## 4. One move on n wires

Consider consecutive positions within D, changing bucket bit j
and possibly the tag. Write y for the m-1 unchanged bucket bits
and call the 2M slots over y a pile. Its slot bits are the
address bit j and the b low bits. Reserve two fixed slots of
each pile. No reserve has an assumed initial value.

For each fixed pair of old and new names

    alpha=(old bit j, old tag),    beta=(new bit j, new tag),

form a Boolean predicate on y. Solve the m-1 independent affine
equations in the ambient cube of D. The 2^(k+b+1) solutions are
given by affine functions of y, one for each assignment of free
bits. The predicate is the XOR, over these assignments, of

    membership AND [old name=alpha] AND [new name=beta].            (R5)

Use the public membership test and the relevant polynomial and
affine representatives, with these affine substitutions. This
enumeration is a formula construction, not a physical register
of k extra wires. There are <=2 M^4 choices of each name.

For analysis discard a pile if it has a repeated true old or
new name, or if any of its ambient points has incorrect membership.
A repeated name at fixed y is precisely an address/tag collision.
Over the steps the discarded piles cost at most

    poly(n,s) M (N/M^3 + N/M^2) = poly(n,s) N/M                    (R6)

slots by (R3) and the membership bound. An incorrect ambient
point is charged to just one y per step; this includes false
positives even if they are not genuine records. No predicate for
discarding piles needs to be printed.

In a good pile (R5) is a partial matching of names. The OR of
each row or column gives presence. Rank each present name by
counting present names of smaller tag on its own side with the
same j bit. For each one of (R5) having both ranks <M put a
match between those slots, unless either is reserved. This is
the desired label transfer for every retained matched record.
The discarded slots, overflow on either side and uses of the
two reserves cost only (R4), (R6) and O(N/M) per step. In
particular a record missing the rank cutoff at one end need
not stay in the same pile under the ideal convention.

Here is an explicit realization of the partial matching without
computing cycle decompositions at run time. In the 2M-2
nonreserved slots assign each matched source a key (0,source
slot) and its target that same key. Assign unmatched slots on
each side (1,own slot). For a bad pile use the same formulas,
breaking conflicts by fixed priority or just by arbitrary total
Boolean outputs. Sort each side independently by key; compose
the first sort and the inverse of the second. Every true match
in a good pile has the same sorted index on the two sides.

To print a sort, insert successive nonreserved slots in a fixed
initial order. At stage u count earlier **original** keys less
than the current original key (break ties by initial index).
This is its insertion index. For each possible value of that
index request the corresponding fixed run of adjacent swaps,
conditional on the index test. No key is read from the modified
register: these are predicates of y only. Pair each adjacent
swap with a swap of the two reserves on the same condition.
This changes no nonreserved result and every requested operation
is even. There are O(M^3) requests including the two sorts, each
acting simultaneously over all y. Even a bad pile is acted on
by permutations, which is all that (R6) needs.

## 5. Printed price

For clarity, use whole-product five-state programs with letters
constant or chosen by one input bit, even on five states, giving
identity or a prescribed 5-cycle. At AND use the commutator of
renamed true cycles (01234),(02431), which gives a 5-cycle;
at NOT invert and multiply by the true constant. Thus a depth h
binary AND/NOT calculation above given programs costs at most
4^h times their maximum length plus the same order of constants.
Parity can instead be charged **linearly**. Convert each true
cycle to the same double swap by constantly many renamed copies
and concatenate. Two renamed copies of the resulting conditional
double swap convert back to the desired 5-cycle. Indeed the
5-cycles generate the triples by relabeling
(01234)(01243)^(-1), triples generate the double swaps, and the
product of two reflections of a pentagon gives its rotation.
All these identities apply to the entire program, not to an
accepting state.

Consequently one term in (R5) costs poly(n) 2^(gamma n/8).
An affine substitution is a parity on at most n bits, so it
costs poly(n) per substituted literal even for a general
membership program: use the constant false letter followed
by the conditional ratio, a product of constantly many renamed
conditional cycles. Monomials are balanced conjunctions and
the coordinate polynomials use the entropy bound of Section 2.
The outer XOR over the free bits gives per predicate price

    poly(n) 2^(k+b+gamma n/8).                                    (R7)

Here are loose depth details for computations *above* these
predicates. A sum of at most 2^q bits to binary and comparison
to a constant cost <=256(q+1)+O(log(n+2)) AND/NOT depth:
in parallel reduce triples of binary integers to two by full
adders (sum and shifted majority), then do a final ripple carry
and comparison on q+2 bits. A full adder needs <=20 AND/NOT
levels, the number of reductions is <=3(q+1) by rounding the
number of operands up after multiplying by 2/3, and one ripple
stage needs <=20 levels. Use q=4b+1 for the name counts and
q=b+1 for insertion counts. Presence uses a balanced OR, match
flags compare the counts to specified ranks and OR over <=4 M^8
name pairs for each possible slot pair. Matched keys can use a
bitwise OR over all incident flags with their source indices
and a default for no match. Comparing keys uses comparisons of
O(b+1) bits. These fixed additional layers, including the
balanced ORs, fit together with both counts within
4096 b + O(log(n+2)) depth. No dependency chain through M
insertion stages is unfolded.

Implement a requested conditional pair of swaps by using five
distinct pile slots, including the four involved ones, for the
five states. Every letter is an even permutation on these slots,
unconditional or controlled by one of the unchanged y bits.
Implement the two branches separately on the pile bits and
that one bit if needed. This is a bounded number of triples on
strings of that subregister, repeated identically on all settings
of the other wires. At >=4 subregister bits each triple costs
poly(n) positive gates by [Q24 Section 1](../orbit-copies.md):
affinely align the three points to the all-ones string and two
different one-bit neighbors, split coordinates into two sets
of size >=2 separating those bits, and commute flips controlled
by all bits in the opposite set. Their supports meet in one point.
Mixed-control flips use a borrowed bit, restored, and NOT
conjugations, as in [Q21 Section 2](../balanced-pool.md). This
also shows why a single unsupported odd swap was not used. All
temporary positions are within the original word's n wires.

Combining the O(M^3) requests with (R7), even charging every
copy after depth expansion, all steps together cost at most

    poly(n,s) 2^(max k + gamma n/8 + 8200 b)
       <= poly(n,s) 2^((1-gamma/2)n).                             (R8)

All implementation constants and searches are fixed independently
of n; compilation takes bounded poly(N,s) time and space. The
ideal permutations between labelings telescope to P. The number
of disagreements adds under composition of permutations. Thus
the legal even word of (R8) differs on at most

    poly(n,s) N sqrt(2^g/M) <= poly(n,s) N 2^(-3b/8)

points, by (R4), (R6) and the reserves. P is even for n>=4.
Compute the residual by table comparison and correct **once**
at this latter price: pair its transpositions and implement
each pair by at most two triples as above. Verify the entire
word and length; (R2) leaves room for polynomial factors and six
slack gates. Use NOT pairs and the five-letter identity with
two wires, the maximum with s(n)+6 for n>=2, canonical finite
enumeration through s(n) in the fixed small prefix, empty at
n=0 and the shortest spelling with the parity exception at n=1.
Outside the successful test, fall back on the padded original
with length and correctness only. The compiler's order, all
ties and the residual are deterministic from the table.

## 6. Larger degrees by substitution first

**Proved refinement.** Fix rational 0<q<1/2 with

    delta + H_2(q) < 1.

Choose any fixed rational 0<sigma<1-delta-H_2(q). Use the same
construction with theta=sigma^2/2^18 and its resulting b,M,m,g.
In (R1) take the closure through degree floor(q n), not b. Keep
the interface degree g+1 unchanged. Then (R2) with this theta
still holds.

Indeed the common zero set test still takes <=r+1 equations by
Section 2. Do **not** first print all their monomials on r bits.
Inside each term of (R5), first substitute its affine solution on
the m-1 bits y. Each substituted equation has degree <=floor(q n)
even after Boolean square reduction. Compute the coefficient list
from its truth table in poly(N) time per equation per substitution.
The number of possible monomials is now bounded by

    sum_(j<=floor(q n)) binom(n,j) <= 2^(n H_2(q)).

Thus in (R7) and (R8) replace gamma n/8 by
max(H_2(q),sigma/8)n, allowing the second term for the tags.
The exponent in (R8) is at most (1-sigma/2)n by the strict
slack and the choice of theta. Other costs and errors are as
before. In particular a public row space need not have sparse
equations in the given ambient coordinates.

## 7. Endpoint-only corollary: omitted intermediate signals

Take D=[id]+[P] on the original records and write

    k = dim D - (n+1).

For any witnessing NCT computation let A be the span of 1 and
**all** the wire tables throughout the computation, including its
ends. Put h=dim A-dim D. No basis of A or witness circuit is
needed. Use q,delta,sigma from Section 6.

**Theorem (proved).** If k<=delta n and some witness has
h+2<=floor(q n), the deterministic conclusion of Section 6
holds for all spellings of P. The number of affine changes and
the number of times the same directions are used are unrestricted.
In particular T Toffolis suffice as a witness whenever

    k<=delta n,      T-k+2<=floor(q n),                           (R9)

since each Toffoli introduces at most one new direction and
affine changes introduce none. This is a joint rank and count
test, not a count theorem independent of k.

**Proof.** In the row coordinates z of D both the input x and
the proposed output y are affine functions. Start with D in the
proof and visit the witness gates in order. Whenever the product
of the two current controls is independent of the current span,
adjoin this product as one new formal variable u_j. The current
controls are affine combinations of z and previously adjoined
variables, since the current wire tables are in the span. Record
the defining equation

    u_j = a_j(z,u_<j) b_j(z,u_<j).

At a dependent product record the equality of its two-control
product with its chosen affine expression in z and the preceding
u's. Continue tracking the target with that affine expression,
not with a new variable. Include the final equality of the
computed wires with y. Every actual gate product belongs to A
as the difference of the target wires before and after the
gate. Conversely the final enlarged span contains all wires,
so exactly h variables are adjoined.

On any proposed z the defining equations determine the u's
uniquely. The checks hold on true rows. If they hold on a
proposed row, induction through the gates gives actual execution
on x with output y. This implies z is a true row: every coordinate
of z is itself an affine combination of x and y, with these
identities holding on the entire row cube since the chosen
coordinates are a basis modulo 1. In particular the linear map
from z to (x,y) has no ambiguity.

Eliminate u_h,...,u_1 in that order from each check, reducing
squares after each substitution. A check starts at degree <=2.
Each substitution increases degree by at most one, since a
square-free monomial uses the substituted bit at most once.
The resulting equations through degree h+2 therefore have
common zero set exactly S_D. Section 6 finds enough equations
without knowing the gate order or any u's.

Use the three public spaces [id], D, [P]. There need not be a
true short path with D at a particular cut: both intersections
with D contain a full separating frame, so the two interface
tests of Section 2 hold directly. The end spaces have full row
cubes and D has exact closure, as just proved. This establishes
the claim. For example delta=4/5 and q=1/50 work since
H_2(1/50)<0.142. This permits linear excess on both the visible
and omitted sides, including witnesses using many more gates
than independent products. At h=0 quadratic equations suffice.

**Remaining qualification.** In Sections 1-5 the extra signals
need not be low-degree functions of the individual true frame:
even a long triangular chain of quadratic defining equations
in the row coordinates suffices. But neither low-degree closure
nor a replacement membership reader is established for arbitrary
overcomplete spaces merely containing the frames. In Section 7
neither the visible nor the omitted rank bound is automatic for
arbitrary polynomial-length words.
