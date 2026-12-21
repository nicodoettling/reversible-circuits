# Q205: unlabeled linear closure and literal balancing by a chart

Role 2 on 146675c with direct drafts. [Q205](../unlabeled-pairs.md),
[audit](unlabeled-checkpoint.md), [orientation idea](common-exclusion.md),
[Q134](../component-probes.md), [contract](../plan.md).
**Constructive panel algorithm with a coverage gap. No new
premise.** No labels or auxiliary examples are used. The result
is a literal positive word on success, not a classifier with
an assumed clean bit or a weighted predictor.

## 1. Parameters and result

Use n wires, N=2^n, K=2^16, d=floor(n/K) or ceil(n/K),
b=floor(d/8), J=2^b, L=floor(J/(n+1)^2). All asymptotics
are eventual. Use positive NOT/CNOT/Toffoli with distinct wires,
unordered controls, rightmost gate first. On a given panel of J
pairs with 2J distinct endpoints, let D(G) be (205.1), also
defined for any sign G not necessarily balanced globally. Here
"panel" always means all the given pairs; no ordering or labels
are needed. Use a fixed public ordering only for ties.

The following steps are deterministic in poly(N) work.

* Given an unbalanced sign G, available in the form in Section 3,
  one can produce a literal sign H with

      D(H) >= D(G)/4 - 20/N - 1/(2J)                              (U1)

  eventually. This also handles G chosen using the entire panel.
* For a public dictionary of binary features with affordable
  panel rank, close the constraints of the matching as in
  Section 4. If no single class of the closure contains more
  than 2/3 of the panel then the algorithm returns a length
  <=L sign with D>=1/8. In particular this works if any
  balanced panel witness is in the feature span, even without
  knowing its combination. No balancing off the panel is required.
* A dictionary may include all final bits in a finite-state
  family of gate sequences. Build a basis by dynamic programming
  without listing all sequences. Pricing uses only retained
  features, not the number of sequences.

This does not assert an affordable rank for the unrestricted
word family. Section 5 gives the precise alternative, including
a sparse version and what is missing on promised panels.

## 2. Balancing on the ambient space for a quadratic score

A chart A permutes **all n bits**. In chart coordinates the
last bit a pairs adjacent points. For x with A(x)=(c,j,a),
j two bits, set

    H_A(x) = (-1)^a G(A^(-1)(c,j,0)).

Each adjacent pair has opposite predicted signs. Unlike an
average of linear predictions, a bound on D needs a two-point
calculation; the partners of different points must not be
taken to be independent under an arbitrary linear chart.

First consider a uniform permutation. For distinct x,y,
with probability 1/(N-1) they are partners. Otherwise their
partners u,v are uniformly distinct outside {x,y}, and their
orientations are independent fair bits. These laws follow by
counting permutations or swapping the labels of each pair.
Conditional on these two partners, the expected product is

    (G(x)-G(u))(G(y)-G(v))/4.

Replacing u,v by two iid uniform points changes this expectation
by <=5/N: condition away at most five coincidences, each of
probability 1/N. The integrand is zero or the **fixed** sign
G(x)G(y), so the probability of the excluded event suffices. Charge
also <=2/(N-1) for the actual partner case. Thus, writing
m=E_uniform G, the off-diagonal second moments differ from

    (G(x)-m)(G(y)-m)/4

by <=5/N+2/(N-1).

For the implemented chart take sixteen independent triples
of binary shears as in Q204, **on n rather than d bits**,
degree <=3. The four-image law on any ordered distinct inputs
is within O(N^-8) of uniform distinct outputs. Indeed point
indicators on <=4 half-arguments have degree <=3. The two
half-collision bounds and iid duplicate cost give row distance
O(N^(-1/2)) in one triple, the uniform tuple law is stationary,
and its row diameter contracts sixteen times. The estimate
also applies to smaller tuples. Degree-three monomials use a
borrowed wire outside controls and target, not a wire outside
the n-bit chart. All charts cost poly(n).

For fixed x,y expand according to A(x)=P, A(y)=Q and partners
u,v with A(u)=P+e, A(v)=Q+e, where e toggles the last bit.
Reject inconsistent assignments and coalesce repeated points.
There are at most N^4 terms, with product value known from
P,Q,G and the four points. **Both** partner preimages are
charged in this sum. The absolute extra error is O(N^-4);
pointwise forward tuple TV cannot simply be asserted for this
adaptive query. Hence off the diagonal the total error is
<=10/N eventually. The empirical product
term and the off-diagonal part of the empirical squared mean
each use coefficients of total mass at most one. For x=y
the deviation from the centered model is at most one and
its total coefficient is 1/(2J). Finally subtracting a
constant from G does not change the quadratic expression D
because the pair endpoints are counted uniformly in its
mean. This proves (U1) in expectation.

Choose the chart by fixing its O(n^4) coefficient bits to
maximize each conditional expected D. For each of O(J^2)
endpoint comparisons use the above <=N^4 expansion and a
forward transfer on at most four distinct points. Test the
unchanged halves and count the affine binary constraints on
the as-yet unfixed coefficients of each shear by elimination.
The path probability is charged once, not once per point.
Use the known diagonal terms directly. For example
O(poly(n) J^2 N^12) operations suffice for this deliberately
loose implementation. A common denominator divides
(2J)^2 times two to the number of chart bits. Thus no
enumeration of all coefficient assignments, sampling, or
asymptotic real arithmetic is needed.

## 3. Paying for the sign

Let G(x)=(-1)^g(x) where g is an XOR of r binary features.
Assume each is a selected bit of a supplied length <=h word
or a Boolean formula of depth O(log n) over such bits.
Words here are built from the public panel and the search
parameters; these are **not** any private generating words.
Take h polynomial in n. More generally, count the total
printed cost as below and check the actual length.

Print A first. At each context c we need four bits from
g(A^(-1)(c,j,0)). For each constituent feature probe the
corresponding word after the actual A^(-1) on this fixed
injection. This is the deterministic Q134 lemma: the input
prefix is part of the word being probed. A conditional triple
costs (h+poly(n)+1) 2^O(sqrt(n) log(n+2)), and Boolean
formula overhead is polynomial in n by commutators as in
[the four-anchor construction](common-exclusion.md).
For polynomial overhead it is important here that the
formula depth is **O(log n)**.

For each j take the XOR at linear cost. Convert each triple
to a conditional common double swap using a constant product
of triples, and concatenate. To obtain a conditional triple
again, commute the resulting double swap with a fixed triple
meeting its support in just one point. Conjugation moves
only that point of the fixed triple, so the commutator is
a triple when on and identity otherwise. These uses are
on the same three local wires and restore the context.
For the 16 four-bit patterns use the conditional even
permutation in common-exclusion Section 1. It assigns the
designated bit exactly as H_A requires; individual odd
pair flips are not assumed implementable. All inverses are
printed in reverse order with the same positive symbols.

With r>=1 the price is at most

    poly(n) (r+1) (h+poly(n)+1) 2^O(sqrt(n) log(n+2)).           (U2)

A convenient cap is r<=floor(J/2^ceil(n^(3/4))) eventually;
use the least integer fourth root rounded up of n^3 for
the exponent. Then (U2) is <L eventually at every fixed
polynomial h. This is a gate count, not a count of the
abstract features. If the features are simple monomials or
direct truth table cells on at most n-2 wires, the A^(-1)
in their address still has to be handled. Rather than
charge a Q134 call per feature in that case, the coordinates
of A^(-1) are Boolean circuits of depth O(log n) by the
**constant** 48 degree-three layers. Products, equalities,
and affine tests on them preserve this depth. Thus any
bank of depth-O(log n) features on x itself needs just
poly(n)(r+1) gates, and can instead take r<=J/n^C with
a sufficiently large fixed C. None of these implementations
requires a panel membership test.

## 4. Finding G from unlabeled equality constraints

Use binary operations here. For a dictionary write phi(x) for
the vector of its values at x. Form the span E of the J
differences phi(x)+phi(y) on the paired endpoints. For a
basis theta_j of the annihilator of E, label each endpoint by

    s(x) = (theta_j . phi(x))_j.

These **derived** signatures agree within each pair. A pair
of endpoints has the same signature exactly when every
pair-constant linear combination of features agrees there.
A constant feature can be included. Measure class fractions
p_i under the uniform law on the 2J endpoints, equivalently
on J pairs. The procedure can first prune to r columns forming
a basis of the evaluation matrix on the endpoints only. These
are actual features; all conclusions about pair equalities and
class sizes depend only on the restricted span. The chosen G
is defined on the whole space by its actual extension, not by
assuming the panel representative works elsewhere.

If p_1=max p_i<=2/3, order the classes with the two heaviest
first. Pick a binary linear form on signatures conditioned to
separate these two. For a uniform such form the expected
square of the mean sign on the panel is at most

    sum_i p_i^2 - 2 p_1 p_2
       <= p_1^2 + (1-3 p_1) p_2 <= 4/9.                        (U3)

Indeed products from different signatures average zero unless
the difference equals that of the prescribed two, when the
product is -1. In the last inequality, for p_1>=1/3 drop the
nonpositive second term; otherwise use p_2<=p_1, obtaining
p_1-2p_1^2<=1/8. Choose a form by fixing its bits to minimize
the conditional mean square, computed by counting solutions
of binary linear systems for each class pair and prefix.
The result is a single XOR in the original basis. Its products
on matching edges are all +1. Thus D(G)>=5/9, and (U1)
gives D(H)>=5/36-o(1)>1/8 without any assumption about
unseen values. There is no need to identify the witness.
In particular a balanced witness on the panel in the restricted
span forces p_1<=1/2.

If a class exceeds 2/3, every pair-constant feature combination
is constant on that entire class. The latter is a certificate
about this particular span, not about all short words. Even
within this span one can try (U3) with the actual collision
sums, or allow some unequal pairs. For example, form E using
only a selected submatching omitting at most J/100 pairs.
Use classes and the squared mean on **all endpoints**, not
only the training pairs. The first term in D is still at least
1-2/100, so p_1<=2/3 still suffices since
(5/9-2/100)/4>1/8. Any polynomial menu of such submatchings
is allowed; this does not enumerate all possible omitted sets.

### Using the allowed small success probability

There is a more flexible search than guessing a short list
of omitted sets. Fix an affordable rank r>=1 after pruning
on the full panel, and set m0=256(r+n). Sample m0 edges
independently **with replacement**. This is exact using b
bits per draw. Use just the sampled equations in E, even
when many of the J edges were not sampled. Still compute
class proportions using the full panel. Apply (U3), (U1)
and verify the actual word. A sufficient condition for
success probability >=N^(-4) eventually is existence in the
span of a binary feature combination whose sign G0 satisfies

    |mean_panel G0| <= 1/3,
    fraction of pairs on which G0 disagrees <= n/m0.             (U5)

The public calculation does not use this G0 or its errors.
With probability >=exp(-2n), it satisfies all sampled
equations, by ln(1-t)>=-2t at t<=1/2. Then each full-panel
signature class has proportion <=2/3: it cannot mix opposite
G0 values. Independently of which combination is returned
(and **without** conditioning the following estimate), the
chance any panel combination with >1/100 disagreements fits
every sampled edge is at most

    2^r exp(-m0/100) <= exp(-2.56 n).

Subtract this from exp(-2n). On the remaining event (U3)
therefore gives D(G)>=5/9-2/100, as needed above. This
argument pays for the **number of restrictions to the panel**,
not the number of programs that realize them. Repetition
costing a polynomial in N is allowed, but unnecessary for
the requested small success floor. For a polynomial list
of banks, arrange to try all with their respective caps
and return the first verified hit. No simultaneous lucky
draw is needed. Fix each bank before its own fresh sample.

## 5. Two ways to implement large dictionaries

### A whole language at small panel rank

Use a polynomial-size layered machine specifying allowed
chronological gate words, with at most h=poly(n) letters,
including internal blanks. Terminal states can specify allowed
readout bits. In reverse layer order store, per state, a
basis of binary truth tables on **all N points** for allowed
suffix readouts, with one realizing suffix per basis member.
At the end start with the allowed coordinate functions.
For each outgoing edge of a state precompose each basis member
at its successor with the edge gate. Keep a maximal independent
subset over all such edges. This spans by linearity of
precomposition; retained columns are actual readouts, not
programs implementing large linear combinations. At most N
members per state suffice. Restrict at the initial state to
the panel and take an independent subset again. Restricting
too early could discard values needed after a precomposition.
All work is polynomial in N at fixed caps.

For example, one can try public linear charts and alphabets,
gate windows with free order inside, or products of such
banks at a fixed number of positions by the same basis
procedure (multiply bits over F2 and retain actual products).
Use (U2) for the actual retained readouts; a fixed number of
factors costs constant formula overhead. A fixed-size product
of several hidden choices need not be enumerated as a joint
gate sequence. This procedure also permits the full
length-h language. The bound r<=2J for its panel rank
**does not fit** (U2); use the actual rank and gate check.

### A sparse option even when the evaluation rank is large

For any explicit polynomial dictionary (before pruning) take
rho pivot **columns** of its pair-difference matrix. For
each feature make a corrected feature by XORing the subset
of pivot features expressing its difference column. This
makes it constant on each retained pair. A pair-constant
sum of k original features equals the sum of their k
corrections as functions: the pivot coefficients cancel
by independence. The pivot features themselves have zero
correction. The corrections are a generation calculation
only at this stage.

Greedily choose corrected features to refine classes until
the largest is <=2/3. Initially all endpoints are one class.
Choose the feature giving the largest decrease in the sum of
squared class fractions. Use the actual 2J endpoints, so
this decrease counts separated ordered endpoint pairs.
Stop after 9k choices or when there is no further decrease.

If any k corrected features together have largest class <=1/2,
the rule succeeds: whenever a current class has mass p>2/3,
the k features separate ordered pairs of mass at least

    p^2 - (1/2) p > 1/9

inside that class. This follows by partitioning it by their
joint signatures. At least one of the k features alone
therefore gives a decrease >1/(9k). The initial sum of
squares is one. In particular this covers a balanced
panel witness which is a sum of <=k original features.
It also covers several distinct predicates that separate
enough pairs jointly without a specified balanced sum.

Use the chosen corrected features as signatures in (U3).
After choosing the final XOR, combine **all** pivot terms
modulo two before printing. The number of original features
paid in (U2) is at most

    rho + 9k,    not (rho+1) 9k.                                 (U4)

This version needs a list on which to perform the greedy
maximization. Merely computing a basis of a language does
not preserve arbitrary sparse representations. The small
pair-difference rank condition and the small evaluation rank
condition are different; neither is assumed free. Pivots may
also be formed on a selected submatching as above.

## 6. Concrete scope and first gap

There is a direct word-cut example without a degree bound.
Enumerate every chronological initial word of length at most
floor(C n/ceil(log2(n+2))) for fixed C, and every subset
I of <=b-ceil(n^(3/4)) of the n wires. For that word U use
all indicator bits [U(x)_I=z] as one bank. They are ANDs
of word bits, so (U2) applies with r<=2^|I|. The number of
trials is <=2^n (2+n+n^2+n^3)^(1+floor(C n/ceil(log2(n+2)))),
polynomial in N. Thus it suffices that a promised spelling
have a cut this early where on the panel its answer depends
only on the corresponding subset of the intermediate wires.
For example a backwards dependency set of that size suffices
with no gate count restriction on how many later operations
act inside that set. There is no guess of the truth table
on I or of any suffix gates. On a given U,I this is simply
joining two I-values whenever their endpoints are paired;
there may be considerable slack since connected components
of mass up to 2/3 are allowed. The sampling variant also
works with (U5) in place of exact dependence.

For an example not requiring a supplied feature choice, take
m=floor(b/64), and all squarefree monomials through degree m
in the input bits. There are <2^(b/2) eventually: for
n/b -> 8K=2^19 use

    sum_(i<=m) binom(n,i) <= (m+1)(e n/m)^m,

whose base-two log divided by b tends in the upper bound to
(25+log2 e)/64 < 1/2. These are cheap features. The algorithm
works whenever a balanced pair sign on the panel has a bit
of degree <=m there. In particular any Boolean function
of m **unknown affine combinations** of the input is covered
by expansion, regardless of the ordering or grouping of its
arguments. The same holds for any XOR of such functions,
even with different combinations. No affine chart guesses
are needed for this example. The guarantee uses only existence
of such an extension of the observed values. This is a
restricted example, not a degree bound on a polynomial word.

Everything from (U1) to (U5) uses only the matching and fixed
search parameters. Check the final integer score and actual
length, and report blank on failure. No acceptance on an
unverified score is used. Were such hits guaranteed on the
needed panels, Q205's *outer* sampling and full-table check
would still be required for B as in the audit. Here the
first remaining gap is to get enough separation within the
gate budget on every required panel. The balanced spelling
promise supplies a separating feature in the full language,
but gives neither the rank estimate for paying its basis
nor a small common pivot dictionary preserving separation.
No coverage claim is made in that case.
