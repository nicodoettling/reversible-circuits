# Discovery by summing out row coordinates

2026-12-20. Role 1 at 146675c, continuing 14fc7f8.
[Plan](plan.md), [checkpoint](checkpoint.md). **Keep: unconditional
structural lemma, author proof. Unresolved for all short sources.**
The local matrices below are computed on the actual public questions.
No proposed representation, circuit decomposition, or coordinates
internal to the spelling are needed.

The idea is to factor many small matrices of **coefficients of parity
sums**. We can discard about a third of the row tests before forming
each matrix, even though no such tests can be discarded in the
requested answer. The matrices overlap. A deterministic cover
algorithm finds how to use them and pays for each coefficient once.
The numerical sufficient condition is an *average* over independent
choices of tests to discard. Section 5 explains both the gain over
factoring one matrix and why a global translation-rank hypothesis on
the unmodified answers would be inappropriate here.

## 1. Statement and parameters

Use [the December contract](../plan.md): N=2^n, any fixed polynomial
source bound s(n), positive n-wire NOT, CNOT and two-control Toffoli,
distinct wires, unordered controls, products rightmost first. Use
[Q121 Section 1](../universal-graph.md) **unchanged**, with

    alpha = 1/20000,   c >= 1 a fixed integer,
    k = floor(n/3),   H = 2^k,   rho = (n+1)^(-c).

In particular use its conditioned seed D, Toeplitz T, field K,
chart/permission interpolation, Z and lambda, not independently
random bits in the answer. In what follows G(u) is (121.1) with
Z_0 set to one and f(u)=lambda(Z_0 G(u)). Unless noted, all
calculations on f are over F2 and all ranks are field ranks, not
real ranks of signs.

**Proved, structural.** Split the k row coordinates into two sets of
sizes floor(k/2), ceil(k/2). On a half of width w take as middle masks

    X_w = {S : .49 w <= |S| <= .51 w}.

Pick a uniform core of floor(w/3) coordinates in each half,
independently. For cores A,B make the following matrix M(A,B).
Its row indices are middle masks S containing A, its columns middle
masks V containing B. Masks on the two halves use disjoint coordinates.

    M(A,B)[S,V] = XOR_{supp(u) subset S union V} f(u).             (1)

For example, one can sum the original weighted records first by
the surviving row coordinates after deleting A and B, then take
the subset sums on the smaller table. All k-bit rows within each
deleted fiber are included. Section 2 gives the identity.

The following per-question numerical condition suffices:

    E_{A,B} rank M(A,B) <= H^.259.                                (2)

There is a deterministic algorithm, polynomial in N and s, producing
an **exact** ordinary Boolean formula of size

    H^(.9999+o(1)) <= H^(1-alpha-1/40000)                          (3)

on every such question for large n. No enumeration of subsets of a
set of exponentially many cores is made. One can try every coordinate
split or use any poly(N)-size table-generated menu of affine row
charts. A different choice can work on each question. One can also
use (2) over K on G, then project the result to f. A substantially
more adaptive sufficient condition is given in Section 3.

**Score and consequence.** Return blank on exceeding the right-hand
size budget in (3); keep the best measured absolute signed correlation
among all candidates within budget. The score is at least the
probability, over the actual questions, that some tried split passes
(2). Section 6 gives a partial-agreement variant. If the score bound
is >=rho in **each** orientation, apply [Q130 Section 6](
../formula-products.md) with its additional margin 1/40000 and e.g.
eta=1/100000, since

    (1+eta)(1-alpha-1/40000) < 1-alpha.

This includes affine substitutions, repeated uses, and the eventual
floor in L. By [Q121 Sections 2-4](../universal-graph.md) this yields
comparison B on that class, length eventually

    2^floor((1-1/20000000000)n),

bounded poly(N,s) work, exact action everywhere on every tape, on
the original wires. All choices, including the complete formulas
or blanks, are functions only of the common table and question.
Thus the compiled words agree identically even for unequal spellings,
given both descriptions, against nonuniform poly(N) tests and for
poly(N) fresh calls. This is not a uniform endpoint sampler. Use
Q121's verification, finite conventions and padding via [Q109
Section 4](../weak-reversible.md): canonical finite enumeration
through s(n), n=0 empty, n=1 shortest (no common length across the
two parities), and n>=2 a length at least s(n)+6 with two- and
five-letter padding. Outside the passing class the verified padded
original preserves functionality, not necessarily comparison.
These are dependencies on the checkpoint's transfer and printer;
the discovery proof below does not reprove those results.

## 2. Aggregation and printing

Write a row as a subset of [k]. For any table h over a field of
characteristic two define

    c_h(S) = sum_{u subset S} h(u).

This is the coefficient of the squarefree monomial x^S in its
multilinear expansion: summing c_h(S) over S contained in x counts
h(u) exactly 2^(|x|-|u|) times for u contained in x. For a core
C=A union B define the smaller table

    h_C(v) = sum_{p subset C} h(v union p),     v disjoint from C.

Then c_h(C union W)=c_{h_C}(W) for W disjoint from C by separating
the two summations. For G in particular,

    G_C(v) = sum_{X : U(X) outside C equals v} E_Z(X,P(X)).

Here X is Q121's oriented input and U=[I T]D_w in that notation.
This last scan does not prescribe *any* of the deleted row bits.
Applying the binary linear form with the fixed scale commutes with
the sums. Hence (1) is a submatrix of the coefficient table of the
smaller aggregate, with masks S minus A and V minus B.

Print coefficients outside the middle-by-middle product individually.
There are at most

    H^((1+h2(.49))/2+o(1)) <= H^(.9999+o(1))                     (4)

of them by the binomial tail bound, where h2 is binary entropy.
Indeed the lower tail is at most 2^(w h2(.49)) by summing the
probabilities with independent .49 bits; complement for the upper
tail. Differentiating twice gives h2(1/2-x)<=1-2x^2.

Partition the remaining cells into rectangles X times Y. In each
rectangle all X masks contain a common A and all Y masks a common
B. Factor its **actual submatrix** by elimination into r outer
products p_i q_i^t. We have r<=R(A,B)=rank M(A,B).
The rectangle's contribution is

    sum_{i=1}^r (sum_{S in X} p_i(S) x^S)
                (sum_{V in Y} q_i(V) x^V).                       (5)

The variables in a product come from disjoint halves. An assigned
mask can be omitted from all the other eligible rectangles at
generation time; there is **no** formula for choosing a core on
the live input. The partition, not a sum over all eligible cores,
is essential in characteristic two. Over F2, (5) uses at most
poly(k) r (|X|+|Y|) nodes with ordinary AND and XOR. Over K,
expand each requested projected product in a binary basis as a
bilinear form in the coordinates of the two sums. This multiplies
the bound by at most poly(n), since log q=O_c(log n). Zero rank
prints nothing; allow one constant node for an empty answer. These
are formulas, charging all repeated nodes. Substituting an affine
layout adds at most a polynomial factor.

## 3. Finding the assignment without advice

Here is a more general lemma. Let X0,Y0 be two finite mask sets.
Provide polynomial-size catalogs of subsets X_A of X0, Y_B of Y0
covering their respective sides; in the application these are
the supersets of each core inside the middle band. Compute
R(A,B) on the full product X_A times Y_B, *before* any assignment.

Consider any partition of X0 into pieces X each assigned to an A
with X contained in X_A. For **each piece independently**, partition
Y0 into pieces Y assigned to eligible B's. Charge

    W = sum_{resulting rectangles} R(A,B) (|X|+|Y|).             (6)

There is a polynomial-time algorithm attaining at most
Harm(|X0|) Harm(|Y0|) times the minimum W, where Harm(m) is the
m-th harmonic number. It may also use any upper bounds on these
ranks with the corresponding charges. This does not claim
optimization of ranks of unknown submatrices *after* assignment.
Use cost zero if either side is empty.

For each A and integer capacity s=1,...,|X_A| prepare a right
partition by greedy weighted covering. Any nonempty subset Y of
Y_B costs R(A,B)(s+|Y|). For a fixed B the cheapest ratio of price
to newly covered members is attained by taking **all** its fresh
members and no old ones. Thus just scan the catalog; use fixed
ties and skip empty choices. Record the resulting total P(A,s)
and the partition. It costs at most Harm(|Y0|) times any such
right partition for this A,s.

On the left offer any subset of X_A of size at most s for the
fixed price P(A,s). Again use the cheapest price per fresh member,
taking the first min(s, number fresh) available. For each accepted
piece install its prepared right partition. The actual left size
is at most the paid capacity. For comparison with any proposed
solution of (6), offer its exact left pieces with s their true
sizes. Their prepared prices sum to at most Harm(|Y0|) W. The
second greedy factor proves the claim. In both uses, with m
uncovered elements some set in an optimum cover costs at most
OPT/m per fresh member, by summing prices and fresh counts.
Charging each newly covered member that ratio or less proves the
harmonic bound, including free sets. All candidate ratios are
rational. Neither pass enumerates the implicit power sets.

Together with (4)-(5), this already suffices whenever **some**
assignment costs <=H^(.9999+o(1)). The catalogs may mix core
sizes, or include restrictions to particular mask families; the
same algorithm works so long as the chosen catalogs themselves
are constructed in bounded poly(N,s) work from the table. The
next section proves a simple numerical case without assuming
any good assignment is known.

## 4. Why average rank suffices

On a half of width w use all cores of size t=floor(w/3).
Write l=ceil(.49w). A uniform core is contained in any one
middle mask with probability at least

    p = binom(l,t)/binom(w,t).

There exists a list of at most D_w=ceil((w+1)/p) cores covering
every middle mask: the union bound for independent draws with
replacement is 2^w exp(-p D_w)<1. Fix any such list and assign
each mask to its first eligible core. The binomial estimates give

    log2 D_w <= [h2(1/3)-.49 h2(100/147)] w + O(log(w+2))
              < .48 w + O(log(w+2)).                            (7)

For the lower estimate on the denominator of 1/p, the term at
t is a mode under Bin(l,t/l) and has probability >=1/(l+1).
The bracket is about .4752941, with the strict .48 inequality
also checkable by clearing logarithms and integer powers.

Now independently permute the coordinate names of the two fixed
assignments, moving whole groups with their cores. A fixed pair of
nonempty groups has unchanged sizes and its two cores are independent
uniform subsets of their respective sizes. No independence between
different pairs is needed. The expected charge in (6) is at most

    (D_left |Y0| + D_right |X0|) E R(A,B)
      <= H^(.74+o(1)) E R(A,B).                                 (8)

Thus some assignment has that price. Section 3 finds one up to
poly(k) with no random coins and without enumerating permutations.
Equations (2), (4) and (8) prove (3), since .74+.259=.999.
All ranks can be computed by exhaustive table operations: even
the number of core pairs is <=H, every table has <=H entries,
and subset sums, elimination, cover preparation, and verification
are polynomial in H and n. The graph scan costs poly(N,s). Q121
has just 2^O(n) questions for fixed alpha,c, including all seeds
with their correct multiplicities. Thus enumerating the law and
running the procedure on every question still takes poly(N,s).

## 5. What can force small tile ranks?

### A hidden summand, not necessarily the observed table

Write tr(h) for the rank of [h(x+y)] on all k-bit strings over
the coefficient field; arguments add by XOR. Suppose that **only
on the middle-by-middle masks** the coefficients of the observed
table agree with those of

    h + d,    tr(h) <= H^.59,    rank [d(x_left,x_right)] <= H^.25. (9)

Neither summand is given. Other coefficients can be arbitrary.
A projected field version can be used before taking lambda.
Then (2) holds eventually.

Indeed the span of translates of h is stable under every difference
Delta_i=I+shift_i. On that span Delta_i^2=0, hence its image has
dimension at most half the dimension of the span. This image is
exactly the span of translates of Delta_i h. Iterate on C=A union B.
The result is h_C replicated in the discarded bits, with translation
rank <=tr(h) 2^(-|C|): repeated rows and columns do not change rank.
The value matrix of h_C across the two remaining halves is a
submatrix of its translate matrix, using arguments on disjoint
halves. The coefficient matrix is obtained by left and right subset
summations, so restriction to the tile cannot increase this rank.
The same subset-sum argument on the **original** d costs at most
H^.25 per tile, even if its translation rank is full. Thus

    R(A,B) <= H^(.59-1/3+o(1)) + H^.25 <= H^.259

eventually. The proof never finds h or d or tests a minimum-rank
completion. It computes the observed tiles directly. A small
number of arbitrary corrupt entries of the original table are
allowed as part of d, since a point has ordinary matrix rank one.

**Unlocated perturbations.** Even allow up to H^.70 arbitrary
errors in the middle coefficients of (9), in addition to d. Each
affected cell contributes at most one to the rank and only when
both its masks contain the random cores. The probability of that
event is at most

    H^(-c_+ + o(1)),   c_+ = h2(1/3)-.51 h2(100/153) > 133/300

by the same ratio as in (7), this time using the largest possible
mask size. Thus the extra expected rank is at most
H^(.70-133/300+o(1)), still within (2). The algorithm does not
locate the errors. This statement concerns coefficients, not
errors on the truth table.

Alternatively, if h+d in (9) holds on the **whole table** up to
H^.365 erroneous point values, try all XOR offsets of the row
input, and translate back when printing. Translation preserves
both ranks in (9), since it permutes each half separately.
Under a uniform offset, for any fixed cores one point can affect
its tile only if the translated support outside each core has
size <=.51w-t. Indeed a point contributes to coefficients on
supersets only. It adds rank at most one even then. The outside
bits are uniform, so the binomial tail on the two halves bounds
the probability by

    H^(-c_* + o(1)),    c_* = (2/3)(1-h2(53/200)) > .11.

The extra mean rank is <=H^(.255+o(1)), so some tried offset
meets (2). This second argument does not allow an arbitrary
high-degree coefficient tail before translation: it could spill
into the selected band. All inequalities have strict slack.

More generally, at core density e in (0,1/2), middle half-width
delta in (0,1/2-e), (7) uses

    C = h2(e) - (.5-delta) h2(e/(.5-delta)).

The central cost for tr(h)<=H^r alone has exponent at most
(1+C)/2+r-e, while the tails have exponent
(1+h2(.5-delta))/2<1. Thus any

    r < 1/2 + e - (h2(e)-h2(2e)/2)/2

works by choosing sufficiently small *constant* delta and suitably
reducing the Q121 alpha and printing margin. At e=1/3 the limiting
threshold is 1-log2(3)/4 = .603759... . This is an open inequality,
not the exponent claimed in (9). Factoring one balanced matrix
using just the bound rank <= tr(h) would give a threshold of 1/2.

### A sufficient pre-aggregation representation

For example over K allow h to be a sum of terms

    sum_{z in {0,1}^m} product_{j=1}^d L_j(u,z),                 (10)

with affine K-valued L_j in binary coordinates, different m,d
per term and arbitrary coefficients. This may describe cancellation
among weighted records, not an expansion the printer receives.
In particular one can take m=n-k with z completing U to affine
coordinates on X. A sufficient bound is sum_terms 2^(d-m)<=H^.59.
Each product on k+m bits has translation rank <=2^d: translate
each factor by adding a constant, then expand in the fixed subset
products. Summing out m bits repeatedly halves rank as above.
Ranks add subadditively. Terms with d<m vanish. The same proof
allows a table of translation rank r_j in place of each product,
at charge r_j 2^(-m). One may change summations and coefficients
outside the middle band as in (9). This is **not** a count of the
4n formal filter factors as if all were affine in the input:
P(X) enters the factors, and even an affine P need not meet that
factor-count bound by direct substitution.

For an example without either ordinary small rank or small
translation rank of the whole table, take k=2w, w sufficiently large, and

    f(x,y) = x dot y + [x=y] + [x=1^w][y=1^w]      over F2.

The equality indicator is a product of w affine factors; the dot
product has ordinary rank <=w. The last monomial lies outside the
middle band. Thus (9) works. Yet the ordinary binary rank is at
least 2^w-w-1 by the identity matrix term, and the translation
rank is H since the total parity is one. This illustrates the
distinction for scalar tables only, not prevalence under Q121.

### Why not simply bound translation rank of f?

**Proved limitation on that shortcut.** Conditional on *every*
legal D,T and for *every* permutation, the Q121 bit law satisfies

    Pr_Z[tr(f) < H/2] <= 2^(-(k+1)) + R/q,                       (11)

where R,q are Q121's polynomial degree bound and field size.
In particular the unmodified global test alone cannot give the
required rho for large n, since R/q<=2^(-22)(rho/4)^4.

Let b_0=sum_u f(u), b_i=sum_u u_i f(u) for i=1,...,k, in F2.
For each nonzero binary vector a, the bit a dot b is
lambda(Z_0 P_a(Z_1,...,Z_p)), where P_a is the weighted sum of
records on rows passing the corresponding nonzero affine test.
This polynomial is nonzero: U is onto, and one can select a
single passing record by setting raw X permissions to its exact
bits and leaving all other tests free at a label point. Its
degree is <=R. The fraction of zeros is <=R/q by induction on
the variables: for leading degree j in the last variable the
leading coefficient fails on at most (R-j)/q, and otherwise
there are at most j roots in that variable. Off the zero set
the average sign over Z_0 vanishes. Summing these signs over
all a and dividing by 2^(k+1) gives Pr[b=0] bounded as in (11).

If b_0=1 then c_f([k])=1; if b_0=0 and some b_i=1 then
c_f([k] minus {i})=1. A maximum-degree monomial of degree d
gives at least 2^d independent translates in the span: restrict
to its d coordinates with other bits zero. The differences in
each subset of these coordinates have distinct leading monomials
given by the complementary subsets, with lower-degree remainders.
They lie in the restricted span of translates. This proves (11)
and the full-rank claim in the example. This argument concerns
parity identities on the public filter, not an assessment of
any security premise. It says nothing adverse about (2), which
never charges the high-degree tail to tile ranks.

## 6. Rare useful cores and a partial field answer

The following is another **proved sufficient condition**, not
requiring (2). Keep Section 1 parameters. At fixed D,T,Z_1,...,Z_p
work on G without Z_0. Only use the **lower** band on each side:

    .49 w <= |S| <= floor(w/2).

Use the same cores and let R(A,B) now be the K-rank on these
bands. Let p_L,p_R be the respective p values in Section 4.
Here is one finite test. Call a left core A useful if, for **each**
right mask V in its band,

    Pr_B[B subset V and R(A,B) <= H^.24] >= p_R H^(-.01).

Require for **each** left mask S in its band

    Pr_A[A subset S and A useful] >= p_L H^(-.01).               (12)

All probabilities are for uniform cores of their specified sizes.
No requirement on the ranks of other pairs, nor any need for
the same right choices to work for different left cores. In
particular this is not a bound on unconditional mean rank.

Cover the left by useful cores, assigning each mask once. There
is a cover with <=ceil((w_L+1) H^.01/p_L) members by the same
union bound as Section 4, skipping all unsuccessful draws. For
each selected left group separately use the right cover with the
analogous bound and only rank <=H^.24 pairs. With L',R' the two
count bounds, the total charge is at most

    H^.24 (R' |X0| + L' |Y0|) <= H^(.99+o(1)).

Indeed summing |X| over the right pieces for each left group
costs at most R'|X|, and summing |Y| costs |Y0|. Section 3 finds
prices at most poly(k) times this. Equivalently find these covers
directly by choosing a core hitting at least the average guaranteed
fraction of the remaining masks at each step. An empty band needs
no search.

Print all coefficients with both half-weights at most floor(w/2)
and one below its lower band directly, at price (4). Print the
lower-band product by (5); set **all other coefficients to zero**.
Call the resulting field calculation G'. It is exact wherever
both half-weights of the live row are at most their respective
floor(w/2), since only subsets of the live support contribute.
This event has probability >=1/4 on uniform rows by independence
and binomial symmetry. The algorithm generating G' never uses Z_0.
For each fixed row,

    E_{Z_0} (-1)^lambda(Z_0 (G(u)+G'(u))) = [G(u)=G'(u)].        (13)

Indeed a nonzero difference maps a uniform scalar bijectively
onto K. Apply the fixed projected formula of Section 2; enforce
the size cap uniformly for all scales (use blank for the whole
base question on a price failure). Average absolute signed
correlation is at least the average signed correlation. With
blank outside successful base questions and fixed ties, the
score is therefore at least Pr[(12) on some tried split]/4.
The best-of-bank rule only improves this. A fraction >=4 rho in
each orientation suffices, with no price paid for coefficients
above either middle layer. One could also gate a **binary**
calculation by the known live-support condition and try the
two constant defaults on its complement. No independent-error
heuristic is involved.

## 7. Checks and first gap

**Finite checks, not a coverage argument.** From the repository
root at base 146675c with the role files, Python 3.14.4, standard
library only, deterministic enumeration (no random seed):

    python3 -B experiments/20261219-xio-direct/discovery-resume/check.py

[Script](check.py), [raw output](results.json). All 65,536 four-bit
tables with cores 0,1,5,7,15 (bit masks) gave 327,680 rank checks
and 2,031,616 coefficient comparisons. The first-moment check
applied on 63,488 tables. For every binary 3-by-3 matrix indexed
by the two-subsets of three coordinates per side, the two greedy
passes fit the double harmonic bound against the best independent
assignments; all 32,768 evaluations of the factored formulas
agreed. This comparison checks a finite special case, not
optimality against adaptive solutions. Equation (13) was also
checked on the 16 field pairs over GF(4). Three exact integer
inequalities verify the entropy comparisons (7), c_+ and c_*.
The zero function has
no summands, empty cores give the original table, and summing
every coordinate leaves its single parity. These are checks on
the discovery step, not a change to the routing sampler.

**First remaining gap, unresolved.** For any fixed polynomial
s(n), show for some fixed c>=1 and every sufficiently large n
that in both orientations of every such source, at least
4(n+1)^(-c) of the actual Q121 base questions (with this c)
meet (12) in a tried split, or obtain the requisite score by
another argument. A distinct sufficient route is Section 1's
probability bound for (2). Both are sufficient, not necessary.
The parity scan and the rank bounds are unconditional; a short
spelling gives neither a demonstrated cover of small rank nor
the hidden representation in (9)-(10). No claim that these
conditions hold on the full source class, or that failure of
these tests obstructs comparison B, is made.
