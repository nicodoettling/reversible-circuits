# Q112. Reducing a fixed unranked list to one answer

20 December 2026. **Author proof of a general transfer. List
construction unresolved.** [December B](plan.md), [Q111](two-list.md).
This version uses P tau P, not P tau P^(-1). It does not need
large cycles, a majority, randomness of mistakes or any preference
for the right answer. The new ingredient is that an unresolved
input forces smaller lists at *many other inputs*. A common list
of translations spreads that gain even when the unresolved set
depends on all the other lists.

## 1. Sufficient task and conclusion

Fix any polynomial s(n), N=2^n, a fixed integer q>=2 and put

    s_0=s,   s_(j+1)=2 s_j + 100(n+1)^2,      0<=j<q-1.

Use positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost acts first). For sources of length <=s_(q-1) seek the
following algorithm at fixed rational 0<alpha<=1/4. It has
bounded poly(N,s) work. Return q same-wire words A_1,...,A_q of
length <=N^(1-alpha), such that for the source permutation F,

    F(x) belongs to {A_1(x),...,A_q(x)}
       on all but <=N^(1-alpha) inputs.                           (112.1)

Allow repeated words and coincident values. It suffices to succeed
with probability >=N^(-C), C a fixed positive integer. Check the
list on the table and return a fixed blank on failure. Require
negligible-in-N gap on the whole list or blank for equivalent
sources, uniformly including unequal lengths, given both inputs
at all nonuniform poly(N) sizes. Unordered lists can be sorted.
No common setup or correlated-call hypothesis. A deterministic
table-only algorithm succeeding always would suffice. This is a
**task**, not a new assumption.

**Conclusion if supplied.** Bounded poly(N,s) exact compilation
on the same n wires with an eventual common positive word length
2^floor((1-epsilon)n), epsilon>0 constant, and negligible gap
for poly(N) independent whole outputs with both inputs known.
For deterministic table-only successful lists the result is
identical across all spellings. A sufficient choice is

    z_0=alpha/2, z_(j+1)=z_j/1024, epsilon=z_(q-1)/100000.

The severe losses make this a fixed-q result. The input bound
on the calls is still one fixed polynomial. The transfer would
also work starting with a larger fixed menu and a cheap compared
selection reducing the number of active options; we prove only
the stated task.

## 2. Objects retained in the recursion

At level l=0,...,q-1, write k=q-l, z=z_l. For an input of length
<=s_(q-1-l), construct a record with these properties:

* A menu of q *original* literal candidate words A_u of length
  <=N^(1-alpha), together with computable masks selecting
  1<=|S_x|<=k distinct images of x among those words. Keep just
  one index for each distinct image, taking first occurrences.
  Misses, x where P(x) is not in S_x, number <=N^(1-z).
* For any query formed by an affine injection of the live context
  bits followed by **any supplied n-wire permutation word** Gamma
  of length poly(n) N^(1-alpha), each mask bit on the query and
  each bit of each menu image can be rendered as a conditional
  triple on the remaining >=3 wires at price <=N^(1-z), eventually.
  The polynomial in the prefix bound may be any fixed one. All
  queries actually made add only constantly many menu and affine
  words at a time through the fixed recursion. No joint inverse
  or permutation property is required of the masked answer.
* Records use only the table and compared data. The implementation
  of a query may not refer back to the private input spelling,
  except through its **table** and the record. The full records
  have negligible gap, with a fixed failure symbol of negligible
  probability. At every level the construction and checking cost
  bounded poly(N,s) work.

Level zero follows by O(n^2 N^C) draws and (112.1), with [Q108](
exact-probes.md) for image bits using the actual concatenations.
Removing duplicates uses equality tests of Boolean depth O(log n)
above those bit queries. Q108 at eta=alpha/8 and polynomial
overhead leave slack below N^(1-z_0). The common exact table can
be evaluated at generation time, not called in the printed circuit.
For clarity we prove the inductive step with a successful child
having parameter (k,z), k>=2; the result has (k-1,z/1024).

## 3. A public spreading family

Put r=floor(z n/512), J=2^r, H=N/J, M=J^3. First take a child
for P, with lists S_x. Use a linear chart sigma giving labels
(t,i), with log H high bits t for a block, r low bits i for its
slot. Choose it on the **underlying q menu words**, not just the
active masks. Except at <=q^2 N/J inputs x, the distinct images
A_u(x) have distinct slots. For each distinct pair keep the
nonzero binary difference as a separate occurrence. Greedily
choose r independent linear forms, at each step retaining at
most half of the surviving differences by the argument of
[Q111 Section 2](two-list.md). Complete to a basis. Write all
affine maps below in these coordinates.

Choose a list of M shifts a of the high bits, with repetitions
allowed, so that every nontrivial binary character has absolute
average <=4/J on the list. This needs no probabilistic premise.
With M independent uniform shifts, for each such character let
c be the sum of its signs. The expected sum of

    (1+1/J)^c + (1+1/J)^(-c)

over these characters is <=2 H exp(M/(2 J^2)). Indeed the
one-step factor is cosh(log(1+1/J))<=exp(1/(2J^2)), by the
series. If |c|>=4 M/J a single term is >=exp(2 M/J^2)
since log(1+1/J)>=1/(2J). For large n the expectation is
smaller. Fix shifts one at a time by minimizing conditional
expectation; all numbers actually compared are rationals of
poly(N) bit length. In particular for **any** two block sets
U,V with no edge t -> t+a from U to V,

    (|U|/H) (|V|/H) <= 16/J^2.                                   (112.2)

The averaging matrix on functions has the binary characters
as an orthonormal basis under the uniform inner product, by
cancellation of every nonconstant character. Its norm on the
orthogonal complement of constants is <=4/J. Subtract the means
of the indicators, use the zero edge condition and Cauchy-Schwarz,
then square. This proof includes empty sets.

For every i,j and shift occurrence a use

    tau_ija(t0,i0) = (t0 + a + L(i0+i), i0+i+j).                 (112.3)

Here L is a common binary linear map from slots to high bits.
There are J^5 maps counting repetitions. For a fixed x and
two distinct menu images y,y' of different slots, align i to
the slot of y. Then v=tau_ija(y) is fixed at (block(y)+a,j).
For uniform L the high part of tau_ija(y') is uniform. At most
q^2 points w can have S_w intersecting S_v: they must occur
among A_b^(-1) A_c(v). Thus we can arrange at most

    q^4 N J M / H = q^4 J^5                                      (112.4)

exceptional source inputs x where some such overlap occurs.
Construct L by minimizing the sum of these possible equalities
over ordered pairs, j and shift occurrences. Each equality is
linear in L after all other choices, and duplicates only enlarge
the count. This gives the bound even for adaptively formed S.
Each tau is a full affine permutation with a positive word of
cost <=100(n+1)^2 in original coordinates.

## 4. Propagating a smaller list

For each tau request a child record on the spelling for
P tau P, with lists C_tau(x). Because the **source itself**
is used twice, the child source bound holds. In particular
one does not concatenate the much longer menu words as private
input sources. For this section abbreviate E=N^(1-z).
Call an input x good if:

* it avoids the two collision exceptions in Section 3 and
  P(x) is in S_x;
* for all tau, P tau P(x) is in C_tau(x) and also in
  S_(tau(P(x))).

There are at most

    D0=q^2 N/J + q^4 J^5 + (1+2 J^5) E                           (112.5)

nongood x, by injectivity of tau P. Goodness may be computed
by the compiler; it is **not** a gate test.

For any y in S_x and tau with i=slot(y), test

    C_tau(x) is contained in S_(tau(y)).                        (112.6)

The left side is a nonempty set. Call x decided if any such
test passes, taking the first successful y with fixed ties.
For good x a passing y must equal P(x): otherwise the two
target lists at tau(y) and tau(P(x)) are disjoint by Section 3,
yet the latter and the left side share P tau P(x).
For a good **undecided** x write y=P(x)=(t,i). For every j,a,
at v=(t+a,j) we have

    P(v) in S_v intersect C_tau(x),
    1 <= |S_v intersect C_tau(x)| <= k-1.                        (112.7)

The upper bound follows because C_tau(x) of size <=k has
some element outside S_v, by failure of (112.6). No product
independence or branch-counting assumption is used.

For every high block u reachable as t+a from such a y, store
one reference to a good undecided x: record the shift occurrence,
i and an index b with A_b(x)=y. Choose fixed first ties.
On **every** v=(u,j) in that block use the intersection (112.7).
The reference recovers the required x as

    x = A_b^(-1) tau_ija^(-1)(v).                               (112.8)

Thus the full x need not be stored. For other blocks, use (112.6)
with the query v itself as the source, keeping just its selected
answer if decided and the first allowed image otherwise.
Discard repeated indices deterministically. This gives the new
lists in the old menu. Even for a bad v the stored-reference
case is sound because (112.7) was proved from the goodness of x.

If the good undecided inputs number <N/J, direct use on uncovered
blocks costs at most N/J additional misses. Otherwise their
P-images meet at least H/J blocks U. With V the uncovered blocks,
(112.2) gives |V|<=16 H/J. Thus in either case the total misses
are <=D0+16 N/J <=N^(1-z/1024) eventually. U may depend on all
of the lists and on the shifts. Merely drawing a random neighbor
for each x and assuming independence from U would not suffice.

## 5. Literal mask evaluation

The new menu is the initial child's q words. Given a query v
as in Section 2, subqueries on v, on tau A_u(v), and on the
reference x in (112.8) all use genuine precompositions by
permutation words of length poly(n) N^(1-alpha). The inverse in
(112.8) is the inverse of an **unmasked** menu permutation,
not the inverse of a choice function. Q108 similarly gives all
bit tests of precomposed slot labels. Gating on j=slot(v) is
a test on the query bits, not an instruction to erase them in
a precomposition.

For the direct mode make at most q J^5 candidate tests with
the alignment condition and (112.6). Each uses Boolean depth
O(log n) over the child mask and image probes since q is fixed.
Test first success by balanced ANDs of the negated earlier
results. Output the selected menu flag or the default. For
one flag the total cost is <=poly(n) J^20 N^(1-z): an AND
over O_q(J^5) tests costs O_q(J^10) copies, and the final
choice is an XOR of mutually exclusive possibilities over
O_q(J^5) terms. The fallback can use the all-failed test.
The priced tests use triple commutators and linear-price XORs
as in [Q109 Section 4](weak-reversible.md).

For one fixed reference type (a,i,b) try all J target slots
j and use (112.7) and (112.8), gating on the actual j. Each
term is a constant number of membership and string comparisons
at polynomial overhead. Every type uses only fixed subqueries,
with total across the <=q J^4 types bounded by the same estimate
as for direct mode. Defaults off the selected blocks are irrelevant.

To choose the mode, each of the H block labels occurs in **one**
of these type lists or direct. For a type with h labels construct
a permutation word toggling one slot bit of v exactly on these
h block labels. Use sigma, the mixed flips and sigma^(-1), with
an unused slot bit as spare (r>=2 eventually). To read the
predicate on a precomposed query, probe the chosen chart bit
before and after the toggle in chart coordinates and XOR it.
This costs

    poly(n) 2^floor(z n/4096) (N^(1-alpha)+h+1)

by Q108, using eta=z/4096 **once for each type**, not once
per label. This distinction is essential at recursive levels:
the uncharged argument of an outer table need not be affine.
Across all types the h's sum to H. AND each membership with
the already assembled decision of that type, then XOR over
types. Combining, the total per new bit is at most

    poly(n) [ J^20 N^(1-z)
         + 2^(z n/4096) (H + J^4 (N^(1-alpha)+1)) ]
      <= N^(1-z/1024)

eventually. Indeed r>=z n/512-1, so even the H term saves
7 z n/4096-O(1), strictly more than z n/1024. The estimates
hold for each fixed polynomial prefix multiplier, with the
startup threshold depending on it. The inductive statement
follows since the composed prefixes still have that form.

## 6. Comparison and final assembly

At a level, the first child is on the given P. After its data
are fixed, the charts, shifts and maps are common choices.
Replace the later child calls on P tau P one at a time, fixing
an earlier history in each test. In the two worlds the words
for that position compute the same permutation and satisfy the
right child size bound. Both original descriptions and all
preceding data can be included in the nonuniform test; subsequent
mixed calls and postprocessing depend only on available data
and the known table. The decision table, references and all
stored predicates must be constructed **without** private
source choices. On failure propagate a dummy, not the failed
source spelling. This proves comparison for the joint record
by induction, with a factor <=1+J^5 per level and the base
repetition factor. Equivalently first switch the initial
record and simulate the rest of the procedure using one fixed
source, then switch the remaining calls. There are q-1 fixed
levels; total time, data and gap multipliers are polynomial
in N,s and the error is negligible. Both original lengths can
be different. The uniform success bound and the same call
count bound the probability of any honest propagated failure.

At level q-1 there is one selected answer everywhere, with
<=N^(1-z_(q-1)) mistakes. Use [Q110 Sections 2-3](sorted-mixture.md)
with slack beta=z_(q-1)/2. The q word lengths and error meet
its bounds. For sorting, compare two selected indices at
specified original slots by a constant number of Section 2
probes and Boolean combinations, since q is fixed. These
injections pin the slot and the three temporary bits, with
identity prefix. Thus the literal sort price is
poly(n) 2^(5 beta n/16) N^(1-z_(q-1)), fitting Q110. No
new depth assumption on the actual masks is used. Conjugate
as there, correct the residuals, and apply Q24 Section 2. The
result fits the Section 1 length with slack. Verify the table,
use deterministic padding and the [Q109](weak-reversible.md)
finite conventions (including n=0,1) and on actual failure
use the padded original. Every tape is correct. Add both
honest failure probabilities and multiply the comparison bound
by the number of fresh words with enlarged test size.

**Open step.** Construct (112.1) with comparison of complete
lists. Removing the need for a unique answer is not an efficient
construction of such a list. Nor does this recursion with its
power losses give a theorem for q growing with n.

## 7. Halving instead of removing one

A stronger version uses the same costs per level. This incorporates
the surviving-hypothesis count suggested in independent review.
Use lmax=ceil(log2 q) stages, starting at s_lmax instead of s_(q-1),
k=ceil(q/2^l), and take epsilon=z_lmax/100000. Keep Sections 2-6
with the following changes.

**Disjointness for every map.** Demand pairwise disjointness of
the target lists S_(tau(y)) over all distinct y in S_x, for
**all** the maps, not just those aligned with y. When neither
slot is i, the two nonzero offsets slot(y)+i and slot(y')+i are
distinct and therefore linearly independent over F2. Both high
parts are independent uniform for uniform L. When one is i,
the other high part is uniform as before. Thus the same conflict
probability bound q^2/H applies. Replace q^4 J^5 in (112.4) and
(112.5) by q^4 J^6, paying also for the choice of i. Conditional
expectations are still polynomial: enumerate the possible pair
of conflicting target points and count the joint two high-label
conditions by elimination. All powers of J still fit the slack.

**All survivors.** At x retain y in S_x when

    C_tau(x) intersects S_(tau(y)) for every tau.                 (112.9)

For a good x the true P(x) survives, regardless of competing
readings. Set h=number of surviving images, m=ceil(k/2).
If 1<=h<=m, the direct mode keeps all these survivors. Default
to the first allowed answer when h=0 or h>m in direct mode.

Use all good x with h>m as sources of stored references. For
each map and each such x, C_tau(x) must hit h pairwise disjoint
sets. The set at the true image therefore gets at most k-h+1
distinct readings, since h-1 others are already committed.
In particular for all targets v of that reference,

    P(v) in S_v intersect C_tau(x),
    1 <= |S_v intersect C_tau(x)| <= k-h+1 <= k-m <= m.

This proves (112.7) with the smaller bound. Apply the same
spreading calculation to this high-survival set of sources.
On uncovered blocks the only possible direct errors are nongood
inputs and high-survival sources. Hence the same error argument
works with the increased collision bound. A count of h, the
comparison to m and canonical truncation use O_q(1) operations
on the survival flags since q is fixed. Each flag needs an AND
over J^5 tests on genuine precompositions, within the previous
J^20 budget. All comparison arguments and choice of modes are
unchanged.

Thus the largest required original word bound is at most
2q(s+100(n+1)^2) and the displayed saving is inverse polynomial
in fixed q rather than exponentially small in q. Even this does
not supply a **constant** final saving for unbounded list size.
In particular an enumeration with q=N is not a solution.

## 8. Quantitative version and a pointwise sampler

The halving proof has a better rate than the joint parameters
chosen for the two proofs above. Take

    r=floor(z n/11),   z_next=z/12,  eta=z/4096

in each halving step, all other definitions unchanged. One
survival flag uses a balanced AND over J^5 tests and costs
O_q(J^10) times the child price up to poly(n). No first-success
test over maps remains. The count and default choice are Boolean
functions of a fixed number of flags. The <=q J^4 reference types
use at most J slot tests each. Thus in Section 5 replace J^20 by
J^10. The exponent savings of the direct and the block-table
terms are at least z/11 and z(1/11-1/4096) respectively, apart
from o(1), strictly exceeding z/12. The prefix contribution
saves at least alpha-4z/11-z/4096 and the exceptional-set terms
save at least min(z/11,z-5z/11,1-6z/11) up to o(1), also enough.
With epsilon=z_lmax/100000 as before and z_lmax=alpha/(2*12^lmax)
this still gives a fixed positive saving.

All this continues to hold if the underlying **menu** has
polynomially many entries in n, provided the initial number q
of **active distinct images per input** is still constant and
the level-zero masks have the stated price. Give each active
image a first index, using duplicate tests in parallel. In
particular, the two q-powers in the collision estimates are
now polynomial factors only, since there are still at most
polynomially many competing preimages. The reference types
use the larger polynomial index set. Use balanced Boolean
operations of depth O(log n) on such index sets, with a count
by [Q109 Section 4](weak-reversible.md) and prefix counts if
necessary. They introduce only poly(n) additional copies per
fixed recursive level. The final Q110 sort compares indices by
such a circuit, and its number of available paths is eventually
below the required power of N. The iteration count lmax depends
on q, not on the full menu length.

**Corollary.** Fix a constant rational 0<rho<=1, take
q=max(2,ceil(2/rho)) and use the s_lmax bound above. Suppose
a bounded poly(N,s_lmax) algorithm on each such source for F
draws one positive permutation word A of length <=N^(1-alpha),
with complete-word comparison as in Section 1. It suffices that

    Pr[A(x)=F(x)] >= rho

for each x except a set of size <=N^(1-alpha) for that source.
A blank may be counted as a miss. **No comparison with any
other output probability** is required. In particular a much
more probable incorrect answer need not be identified. This
is a sufficient algorithmic target on all enlarged inputs,
not a new assumption. The constants must be consistent: one
cannot choose rho from an input bound and silently use that
rho at a larger bound where the algorithm has no such guarantee.

Draw T=ceil(64(n+1)^2/rho^2) independent candidates. At every
address keep the distinct images of frequency >=rho/2 among
the T trials, excluding blanks; fix a one-answer default if
empty. There are at most q active images. For any one promised
x, the probability of missing the truth is exp(-Omega(n^2))
by the elementary bounded sum estimate. A union bound over
N suffices, even though addresses of one word need not be
independent. At all addresses the retained mask bits use
parallel image comparisons, counts and first occurrence over
a polynomial menu. Thus Q108 supplies the level-zero price
with the same slack. Use the actual table to check the miss
count and propagate a dummy on an excessive count. At most
T single-word replacements per leaf suffice. This proves
the corollary.

This does **not** follow from constant average success on a
uniform x. Even exact agreement everywhere on a single fixed
half of the domain and no other agreements would have constant
average success without satisfying the pointwise condition.
No procedure giving the pointwise comparison and coverage for
arbitrary short inputs is established here.
