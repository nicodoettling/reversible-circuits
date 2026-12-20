# Q114. An unconditional compiler from lists of row profiles

20 December 2026. **Author proof, restricted class.** [December B](
plan.md). This combines the observation about vanishing tests in
[union ports](review-q9-q11/union-ports.md) with the [binary
fold](folded-lists.md). It does not need the routing proof in
union ports, related sources P tau P, unknown inverse circuits
for the individual choices, or a hypothesis about comparable
lists. The two orientations of the actual permutation are used.

## 1. Semantic sufficient condition

Let N=2^n, h=floor(3n/4), d>=1 bounded by any fixed polynomial
in n, and p=floor(n/(24d)). Use a fixed bit order in each
orientation, not necessarily the same order. For F=P and
separately F=P^(-1), consider each of the h+1 cuts

    x=(w,v),    |w|=l,       0<=l<=h,
    profile(v) = ( F(w,v) : w in {0,1}^l ).                       (114.1)

Suppose for each cut the profile is a pointwise choice of
at most d vector functions of v, whose individual bits are
multilinear polynomials of degree <=p over F2. For each cut
allow <=N^.05 exceptional v, with no supplied locations.
Different cuts need not have common polynomials or consistent
choice labels. At a given v **all** the entries of the profile
must use the same choice at that cut. The assumptions are
about the tables; the polynomials, choice functions and their
descriptions are not needed. An even weaker, directly testable
condition is given below.

**Conclusion.** For any fixed polynomial source bound s, on this
class there is a deterministic bounded poly(N,s) compilation into
positive NOT/CNOT/Toffoli words (distinct wires, rightmost acts
first) on the original n wires, exact everywhere and identical
for every equivalent pair of input spellings, including unequal
lengths. The eventual common length can be taken to be

    2^floor((1-1/16000000)n).

As usual this comparison is automatic even given both sources
and arbitrarily many fresh full words. This is not a statement
that every short permutation has such profiles. Fixed public
families of poly(N) bit orders can also be tried, taking the
first to pass the actual list checks by the common table.

**Example condition.** In each orientation choose among d unknown
degree-p maps by a selector with at most d different residual
functions on w as v varies, for each cut. Fix a residual function;
for each w it specifies one map, and specializing that w preserves
the degree bound in v. This gives one profile map for each residual
function. Thus the condition holds, even if the selector reads
the last n-h bits by an arbitrary initial table and then processes
bits h down through 1 with arbitrary position-dependent updates to
a d-state memory and a fixed final labeling. Neither the order of
the labels nor the state transitions need to be identified. Changing
<=N^.05 values in the permutation table also changes at most that
many entries in the inverse table, and at most that many v per
cut. These are sufficient descriptions only, not a necessity test.

## 2. Make short lists directly from a table

Use (113.1) with slot bits 1 through h and unrestricted n by n
binary matrices. At level l write G(v) for the true folded
vector, independent of w. Under (114.1) it is a choice among
<=d unknown degree-p vector functions f_i(v) with at most N^.05
exceptions: take the prescribed linear combinations of each
profile, *after* fixing the fold matrices. This holds for every
choice of matrices, even adaptively chosen ones.

Make a common family of binary linear maps L on n output bits
to k=ceil(log2(16 d^2)) bits, separating every set of <=d
values: for every such set some L is injective there. Here
is a polynomial construction. With m=16(n+1)d^2 independent
uniform maps let c_z count maps killing nonzero z. The expected
sum of 2^c_z over all z!=0 is

    (N-1)(1+2^(-k))^m <= N exp(n+1) < 2^(m/(2d^2)).

Fix coefficients in order minimizing the conditional expectation.
The factors use only probabilities of binary linear equations on
the remaining bits; even enumerating all z takes poly(N) work.
Now c_z<m/(2d^2) for every nonzero z. Sum over the at most
d(d-1)/2 pair differences to get the claimed separation.

For each L and each k-bit a, propose one entire n-bit answer
on input v. For its jth bit form the set

    D = { v' : L G(v')=a and G(v')_j=1 }.

Write R(v) for the vector of all monomials through degree
floor(n/16) in the n-l live variables. Propose bit one iff R(v)
belongs to the span of the R(v') for v' in D. These are tests of
the actual folded table, not of any hidden f_i. Each of the
q=m 2^k proposals is available at *every* v. No need to decide
which hash succeeded or to discard inconsistent strings.

To implement a test, take the annihilator of that span. Keep
at most n+1 linear combinations of its basis detecting all
nonmembers among the rows R(v): a uniform combination detects
half the remaining nonmembers in expectation. Choose one by
fixing coefficients greedily, using parity of the remaining
nonzero linear forms, then repeat. Membership is the AND of
the corresponding zero tests. Each has linear-price XOR of
<=sum_(i<=n/16) binom(n,i) <=2^(n H_2(1/16)) monomials, with
H_2(1/16)<.34. This last entropy bound follows by weighting
the binomial expansion by probability 1/16, where each included
string has probability at least 2^(-n H_2(1/16)). Each monomial
takes poly(n) whole-product gates by a balanced conjunction,
also on affine inputs. Hence each proposal bit costs at most
poly(n) N^.34 by the conditional cycles and linear XOR of
[Q109 Sections 3-4](weak-reversible.md).

## 3. Why one proposal is right

At level l let B be the exceptional set in the live domain.
Use degree t=floor(n/64) rows on the same variables, and let Z
be those v whose degree-t rows belong to the span from B. If
D_t is the number of these monomials, then

    |Z| / 2^(n-l) <= |B|/D_t <= N^(-.03)                         (114.2)

eventually. Indeed the full evaluation matrix has rank D_t
by restriction to supports and triangularity. Take D_t independent
rows. All translates are independent since translation preserves
the degree filtration. The expected number in Z for a uniform
translate is D_t |Z|/2^(n-l) and is at most |B| by rank. Finally
D_t>=binom(ceil(n/4),floor(n/64))>=N^.08 eventually:
the leading log2 exponent is H_2(1/16)/4>.08, by the binomial
mode bound (the most likely count has probability at least
the reciprocal of the number of counts). It matters here that
the rank argument uses the *live* domain.

For v outside Z there is a degree-t polynomial U zero on B
and one at v, by separation of the rows. Choose L injective on
the distinct f_i(v) and take a=L G(v). Every true one bit is
proposed since v belongs to its D. For a true zero bit j,
none of the f_i(v) can have both hash a and bit j equal to one.
For each i choose a failing equation (one hash bit or bit j).
Let g_i(v') be its left side on f_i(v') plus the required bit,
so g_i(v)=1. Then

    U(v') product_i g_i(v')

equals one at v and vanishes on D. On B this follows from U,
else the actual choice at v' kills a factor. Its degree after
multilinear reduction is <=floor(n/64)+d p <=floor(n/16).
It certifies nonmembership of R(v), so the entire proposed
vector is correct. Neither the algorithm nor the printed word
uses U or the f_i. Lifting the exceptional fraction from v to x
preserves the fraction.

**Actual check.** At each level form these lists and verify
<=N^.98 misses on x; if they pass, choose the next M by Q113
Section 2. Do this for both orientations. No search for the
profile representation or promise test is needed. By (114.2)
the procedure passes eventually on the stated class. Any
other table passing the checks also works at the stated costs.

## 4. Output the permutation, not just the profiles

Here the leaf proposals need not be permutations. Use only
Sections 2-3 of Q113 to recover the answer bits separately in
each orientation, *not* its Q110 assembly. Equation (113.2)
now charges h q^4+(2h+1) N^.98 <=N^.99 errors per direction
eventually. On every affine substitution the proposal bits cost
poly(n) N^.34, and the true root costs poly(n) 2^(n-h) per bit.
The balanced relation product, equality tests and choice of
leaf use O(log^2 n) Boolean depth above them since q=poly(n).
After expanding all copies the price per predicted bit is
<=N^.36 eventually. This is a whole-product price on the actual
live variables, including sibling calls. No extra wires are
initialized; repeated or missing affine variables are harmless
for these explicit monomial formulas.

Apply [Q109 Sections 3-4](weak-reversible.md) with its alpha=1/16
directly at the point where both orientations have predictions.
The uncorrected query enumerates <=2^(n/2) completions, paying
poly(n) N^.36 per completion including the chart tests. Correct
the parity after summation by removing each wrong graph record
and inserting the right one at its single external address, at
price poly(n) N^.99. Thus B there is bounded by poly(n) N/2^D
for D=floor(n/160000). Its P7 routing, residual correction,
verification and deterministic padding apply unchanged. The
budget 2^(n-D/32+o(n)) fits the length in Section 1. Use the
finite conventions there, including n=0,1. Any table check
failure outside the claim may use the padded original; at fixed
startup sizes enumerate canonically through s. Every successful
choice is by common table with fixed ties in polynomial work.

**Scope.** This is an actual compiler under a structural
restriction, not an unrestricted solution. In particular a
piecewise polynomial at level zero alone does not ensure the
later profile condition. Arbitrary unrelated choices on 2^l
fillings could give d^(2^l) possible profiles by that argument.
The first missing step here is short lists at the successive
folds for general short sources, or a different characterization
guaranteeing their verified coverage.
