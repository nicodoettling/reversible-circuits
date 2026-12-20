# Q126. Variable degrees and genuinely hidden repeated writes

20 December 2026. **Author extension, restricted unconditional
construction.** [Q125](batch-or-branch.md), [Q124](one-sided-sweep.md),
[small-fiber routing](binary-route/row-route.md). The point of the
weighted search is that its running time depends on the **sum**
of the needed degrees, not the length of a list times its maximum
degree. There is also no such sum restriction on the two full lists.

## 1. Statement

Use the conventions and length of Q125 Section 1. In particular
N=2^n, the positive n-wire gate alphabet is NOT, CNOT, Toffoli with
distinct wires, and rightmost acts first. Fix the source polynomial
and an integer C>=1. All functions are Boolean with squarefree
degree over F2. Use

    b=floor(n/2^20),   g=floor(b/4),   M=2^b,   K=1024.

The following hypotheses are eventual. For records x,y=P(x) use
forward and reverse lists as in Q125, now with separate positive
integer degree bounds d for the successive masks.

* There is a full list each way with each d<=g.
* There is a short list each way with length <=ceil(5n/8), each
  d<=g and sum of d at most C n **on each side**. Write A for
  the short forward y masks and B for the reverse x masks.
* On the N records, (Bx,Ay) has fibers of size <=2^g. The space
  of functions on the records simultaneously expressible by
  degree <=g polynomials in (x,Ay) and by degree <=g polynomials
  in (Bx,y) separates the records.

No lists, polynomials, bases or order are given. **Conclusion:**
there is deterministic bounded poly(N,s) compilation with exact
correctness on every input, n wires and common eventual length
2^floor((1-2^(-26))n). For every endpoint satisfying these
hypotheses, all source spellings yield the identical whole word,
so comparison B has gap zero, including both inputs, unequal
lengths, and any number of fresh calls. On a failed test retain
only length and correctness as in Q125. This is a sufficient
condition, not a claim for arbitrary polynomial size.

## 2. Weighted search

Build two trees. At each node try every d in [1,g] keeping
total degree spent along the path <=(C+2)n. For each d compute
the corresponding space V of eligible masks as in Q125 Section
2. Use Kd instead of K throughout the branching rule: either
append Kd independent masks modulo W in **one batch** using
only earlier variables, or make one **single** step branching
over all nonzero cosets of V/W. In either case charge d, not
d times the batch width. Keep intermediate nodes. Stop at
p>=ceil(5n/8) singles or u>=n/8 batch bits; a degree with no
cosets offers no child. At the second stop u<n/8+Kg<0.135n.
These are independent masks on the opposite formal side, and
expressions are chosen once by deterministic elimination.

There are at most 2^((C+2)n) degree sequences including all
prefixes, by compositions, with at most 2^(K(C+2)n) branches
per sequence. All operations on monomials and tables take
poly(N) work, including testing all pairs of nodes. Following
the first as yet uncovered true short mask at each step, use
its degree d. If this gives a single, choosing its coset
covers it and advances the covered prefix by at least one.
Hence the total single charges are <=Cn. If it gives a batch,
the prefix need not advance, but the total batch charges are
u/K<n. The budget cannot prevent the next indicated step,
since even an extra g fits. As in Q125, either one tree reaches
its batch cutoff or both trees contain nodes covering the
respective short lists.

## 3. The narrow join

If both short lists are covered, use all masks of those two
nodes for A,B. Substituting linear combinations shows that
the common label fibers cannot increase in size, and the space
of common polynomials can only grow. Find a qualifying pair by
testing these two assertions directly on the records. For the
second, intersect two evaluation spans by elimination and retain
polynomial representatives on each side. Check that the rows
of an evaluation basis are distinct. The entire basis is an
offline device, not a list of programs to be printed.

Use the affine label (Bx,Ay) for common addresses and the common
polynomials for the 4b tag bits, as in the row note Sections
2-4. The estimates there use only the two tested conditions.
In particular E W<=2N 2^g, E Z<=3N/M^3 for squared deviations
and ordered address/tag coincidences, respectively. Fix
coefficients by minimizing conditional expectations of the sum
of W+M^3 2^g Z. At the shared position the tags agree on real
records even if the two representatives differ on arbitrary
formal arguments. Independence of address bits on each formal
cube follows from the same empty-bucket count as Q124. No
nonlinear form is used to impose an address restriction on
formal rows. On each side the exact membership test checks
all the triangular rules together, as in Q125 Section 3.

Each list adds at most 3n/4+Kg+2 coordinates beyond n. A
polynomial on <=2n formal variables of degree <=g has at most

    sum_(i<=g) binom(2n,i) <= (2 e n/g)^g <= 2^(n/10000)

monomials for all large n, by the binomial bound. After affine
substitution the whole-product price is polynomial per monomial
using balanced AND, then linear-price XOR across monomials.
The same applies to the chosen tags after combining their
coefficients offline. Conjunction of O(n) equations also has
polynomial overhead. The row note Sections 3-5 thus give length

    poly(n) (2^(0.78 n+8201 b) + N 2^(-3 b/8)),

where the second term covers overflow N sqrt(2^g/M) and
the smaller tie and reserve charges. These estimates require
no restriction on the number of genuine records at an
individual formal address beyond what was derived by balancing.

## 4. Paying for a batch of variable width

The same grouping of monomials as in Q125 Section 4 works
with a different price induction. Treat x and all singles as
formal inputs. Consider a batch of width w=Kd after m previous
batch bits, indexed 1,...,m. Put A0=poly(n) 2^(n/1000),
choosing a sufficiently large polynomial. In the descending
expansion of one bit, all the costs **other than substituted
copies of earlier batch bits** are <=A0. Indeed there are at
most the preceding binomial bound many monomials, and each
coefficient is printed once per subset before repetitions.
Empty terms can be omitted. Even the whole tree of subsets of
size <=d fits the same bound up to polynomial factors. Each
path has at most d ANDs and d+1 XORs, with constant repetitions
per argument from the row note Section 5. The loose bound
2^(40d) on these repetitions follows already from 1024 per
operation and d>=1. Since 40g+n/10000<n/1000, the estimate
holds including constants and affine substitutions.

The number of substituted copies of earlier bit i is at most

    2^(40d) sum_(0<=a<d) binom(m-i,a) <= 2^(45d+(m-i)/16).

For the first inequality use one occurrence per subset of
later variables of size <d, not arbitrary earlier ones. For
the second bound the sum by 32^d (1+1/32)^(m-i).

Claim that each bit in the current batch costs at most

    2 A0 2^((m+w/2)/4).                                         (126.1)

The halfway point here is essential to the induction. An
earlier batch containing i had starting count <=i-1 and end
count <=m. Therefore its midpoint is <=m-(m-i)/2. Substitution
of (126.1) for the earlier bits adds at most

    2 A0 2^(m/4+45d) sum_(i=1)^m 2^(-(m-i)/16)
      <= 2 A0 2^(m/4+45d) 32.

Since 32 times 2^(45d) is at most half of 2^(w/8), the
additive A0 also fits, proving (126.1) from the empty start.
In total all recovered bits cost poly(n) 2^(n/1000+u/4).
There are no intermediate stored bits in this accounting.

## 5. Wide join and conclusion

Use Q125 Section 5 with the same p singles, u batch bits
and r=floor(7n/8) greedy opposite masks. Full lists of degree
<=g suffice for greedy extension and the whole-graph test.
The complement has l=n-p-u>0.23n eventually, so averaging
the twist on its rows still gives <=N 2^(n-r-l)<=N/M^3
coincident ordered pairs. Use (126.1) to recover missing
values before verifying the full graph. The graph test costs
at most poly(n) 2^(n/1000) copies of the reconstructed inputs,
by Section 3. The opposite triangular test has the same price
without substitutions. Thus the dimension surcharge plus
literal exponent is at most

    max(n-3u/4+2n/1000, r+n/1000) <= 0.92n.

Use Q124 Section 3 directly, with length bounded by
poly(n)(2^(0.92n+8201b)+N/sqrt(M)). Both joins fit the
public length with exponential slack. Apply the same finite
conventions, deterministic order of searches, verification,
failure and padding as Q125. Time includes the printed program
and all offline elimination, poly(N,s) with fixed constants.
The conclusion follows subject to the cited internal lemmas.

## 6. Gate application with a degree-sum promise

Let X,Y be any hidden affine input and output coordinates as
in Q125. Use an arbitrary chronological list of single-target
updates, each adding to the target a quadratic in the other
current bits (degree at most two). Put

    h = sum_i max(0, number of writes to target i - 1).

Insert one zero update for each untouched target. Each direction
has exactly h nonfinal writes. Assume h<=g-2. At a cut just
after floor(n/2) different targets have first been written,
select the forward final writes before or at the cut, and
the reverse final writes strictly after it (in the original
chronology). There are at most floor(n/2) and ceil(n/2) such
writes respectively. To see the reverse count, the selected
targets are exactly those with first forward write after the
cut. The h bound implies that at most h other targets are
neither selected: each straddles the cut. In particular these
are truly intermediate values, not assumed affine in x,y.

List forward final writes chronologically as y masks, with
constants restored in expressions, and likewise reverse final
writes as x masks in reverse order. Stop substitution at raw
input bits and earlier finalized coordinates. In a rule for a
final write, backwards substitution for one nonfinal value
replaces a variable by a polynomial of degree at most two.
Reduce squares each time, so degree increases by at most one.
Eliminate each value just once, latest first. If c_j distinct
nonfinal writes are needed by that rule, its degree is thus
<=2+c_j<=g. The same proof works in reverse because each
individual update is its own inverse. This gives both full
lists. For this section require on each side that the sum of
2+c_j over its **selected** writes is <=Cn. Section 2 then
gives the short-list search.

The selected labels are all but at most h bits of the true
register at the cut. That register is a bijection of x.
Consequently the common label has fibers of size <=2^h, and
every missing bit is degree <=1+h in the corresponding ambient
coordinates from **either** side, by the same substitutions.
This proves both interface requirements.

For example, write floor(n/2)-h targets just once, then update
a different h targets twice in two passes of arbitrary order,
then update the remaining ceil(n/2) targets just once. At the
cut between the two passes, all selected rules in both short
lists have degree <=2 before eliminating anything. All updates
may depend on every other current bit. This example needs no
shallow layers or sparse controls. The next note removes the
sum promise even for arbitrary placements.
