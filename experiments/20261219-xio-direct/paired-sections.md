# Q214. Find a description by eliminating competing graph edges

21 December, 146675c with direct drafts. [Contract](plan.md),
[Q110 sorting](sorted-mixture.md), [earlier lists](list-reduction.md),
[one pool](discovery-resume/pooled-search.md).
**Constructive transfer and search alternative. No general
production theorem yet.** Only positive compilation; no new
cryptographic premise. In particular no advice from a preferred
spelling is used by the search.

The goal is not to identify any original gate setting. One can
work entirely on pairs of records. A check need not identify
either answer. It is enough to rule out one of three alternatives
when two answers are simultaneously contested. The check can
even accept all three frequently. What counts is the *excess*
over its own loss on the true pair. We will not ask the
implementation to test whether a candidate answer is correct.

## 1. One sufficient search problem

Use n-wire positive NOT/CNOT/Toffoli words (distinct wires,
rightmost first), N=2^n, any fixed polynomial bound s on the
source, and only its permutation table P. Fix rational
0<alpha<=1/4. The following specifications are eventual. Put

    B=2^floor((1-alpha/50)n),   L=floor(N^(1-alpha)),
    m=2^floor(alpha n/100000).

For any rational distribution w on rivals (x,y), y!=P(x), with
**each pair** having weight <=1/B, let

    T=(x,P(x)),   D=(x,y)    for (x,y) drawn from w.
    (T',D') is an independent copy of (T,D).

There is no cap on a whole row x. A row with many rivals
can have significant mass. A public construction can use all of
P and w, but not a spelling. The tests below are on these real
tables and weights at generation, not on independent future
examples. We need success only for the polynomially many reached
weights of Section 3.

Seek a Boolean relation R on ordered pairs of records.
After fixing either one record to a constant, require the
remaining section h(x,y) to have the following implementation:

* At most m literal n-wire words of length <=L. Report h by
  a circuit on x,y and their word **outputs on x**, with
  two-input AND and unary NOT, depth <=alpha n/256. Allow
  additional report words within the same m. All data have
  polynomial size and generation work in N. Different fixed
  records can have unrelated implementations.
* If h(x,P(x))=1 then at least one of these words sends x to
  P(x). This can be checked at generation on the table.
  The stronger requirement of reporting every accepted y is
  sufficient but not necessary. There is no need to identify
  the correct word here. A separate public covering menu of
  size <=m and the same length can also be added, as discussed
  below.

Write tau=E R(T,T') and let c denote the probability of a full
rectangle: all four values on (T,T'), (D,T'), (T,D'), (D,D')
are one. For an inverse-polynomial-in-n rational gamma>0,
gamma<=1/4, one sufficient target is

    1 - c - 4 (1-tau) >= 4 gamma.                              (214.1)

A distribution or explicit average of tables may be used, with
both c and tau averaged over the *same* table on all four
corners. Sections are needed only from the chosen table.
We give a deterministic version for a polynomial list of
relations; only a good one need be included. Section 5 gives
a randomized alternative. Directly seeking one winning section
is also allowed. This is an algorithmic target, not a premise
on a security experiment.

## 2. Positive votes only

Use t,u,v,z for the four expectations, in the order displayed
above, t=tau. The sum of the four indicators is at most three
plus the indicator of a full rectangle, even on a missed true
pair. Thus

    4 gamma <= 4t-3-c <= 3t-u-v-z
                       = 2(t-u) + (t-v) + (u-z).               (214.2)

Each difference at the right is an average of advantages

    E_w [ h(x,P(x)) - h(x,y) ].                                 (214.3)

The first fixes the second record to T', the second fixes the
first to T, the last fixes the first to D. These are averages
over an independent anchor; (T,D) themselves have the same x.
Some ordinary, **uncomplemented** section has advantage at
least gamma. Scan the O(N^2) anchors in each direction and
verify the two implementation requirements and (214.3).
Only one such section is kept. Even the anchor can be a
rival; it is just a constant pair of n-bit strings.

This is why mere agreement on a few paired examples is not
enough. If all usable sections have advantage <gamma then
either some section is not implementable or the current
distribution gives

    c > 1 - 4 (1-tau) - 4 gamma.

In particular, for true coverage one, failure on implementable
sections forces near-complete rectangles on these *particular*
rivals. The test involves at most N^4 pairs of pairs, and works
also for repeated rows. No assertion about a product of four
independent hits or about the number of rectangles on unrelated
answers will do. Formula (214.2) allows many more than two
possible answers per record and does not require the true
answer to have the highest frequency in the original proposal.

## 3. Do not have the same scarce voters pay every round

Start with uniform w on M=N(N-1) rivals. Put a=gamma/2.
At each step find a section of advantage >=gamma and form
g(x,y)=h(x,P(x))-h(x,y) in {-1,0,1}. Reweight by
1-a g and normalize, obtaining p. Restore the cap by using

    w_new(i) = min(1/B, c0 p(i)),   sum_i w_new(i)=1.           (214.4)

This is deterministic: cap the largest entries as long as
they exceed 1/B after proportionally assigning all remaining
mass. Everything stays positive since B<M. Sort by fixed ties.
For any probability law v obeying the cap,

    KL(v || w_new) <= KL(v || p).

Indeed, log(w_new/p) equals log c0 at uncapped positions and
is no larger at capped ones, where v-w_new<=0. Its mean under
v is therefore at least its mean under w_new, which is the
nonnegative KL(w_new || p) by log u<=u-1. Natural logs here
are for the proof only.

As log(1-u)>=-u-u^2 for |u|<=1/2, normalizing the gain
step yields

    KL(v || w_new) <= KL(v || w) - a gamma + a E_v g + a^2.

Use J=ceil(16(n+1)/gamma^2) rounds. Initial divergence
is <=ln M<=2n. By summing, every such v therefore has

    E_v sum_(j<=J) g_j >= J (gamma-a) - 2n/a > 0.             (214.5)

Consequently **fewer than B rival pairs in all** can have
nonpositive total gain: otherwise use the uniform law on B
of them. This is stronger than paying one charge per possible
output. If a separate common covering menu is used and some
true labels are unreported, count those exceptional inputs
separately instead; at most B extra are harmless. For that
variant require the cover itself to miss <=B, and drop the
reporting condition on h. No further coverage is inferred.

There is no implicit real arithmetic. With w_i represented
by integer numerators on a common denominator and a=A/C,
multiply each numerator by C-A g_i. After deciding the h0
capped positions let V be the sum of the remaining products.
Give those remaining positions their products times B-h0
and the capped ones V, on denominator B V. Thus common
bit length increases by at most O(log B+log M+log C) per
round (use the actual common denominator, not a product of
all earlier denominators). In particular all reached entries
have poly(n) bits for gamma with that bit bound. All table
scans and comparisons take bounded polynomial time in N
for the declared polynomial costs.

## 4. Literal recovery

Use a single list of all section words and any additional
cover; pad to nonempty with identity if needed. For each x
take the first word maximizing, at its own candidate y,

    score(x,y)=sum_(j<=J) h_j(x,y).

Off the fewer than B exceptional rows the true y is the
unique maximizer **among all N labels** by (214.5).
Its score is strictly positive by nonnegativity and N>=2.
So some retained section reports it, or it is in the
separate cover off its own exceptional rows. Duplicate
correct labels do not change the answer. The selector is
one-hot even on a failed row.

The number q0 of list words is <=(J+1)m+1<=N^(alpha/1000)
eventually, and every length is <=N^(1-alpha). To read a
score, substitute the same proposed y from the original x
into all J Boolean sections in parallel. There is **no**
composition of unknown lookup oracles here. Counting J
bits by carry-save triples and a final binary addition has
depth O(log n) over AND and NOT: at most a constant times
log J rounds of three inputs into two, then even ripple
carry at O(log J) bits. Compare two totals and break ties
in O(log n) additional depth. In parallel compare every
candidate to every other, then AND the resulting win flags
per candidate. The total depth is at most

    alpha n/256 + O(log n) + ceil(log2 q0) <= alpha n/16

eventually. Unfolding or constructing these comparisons has
polynomial size. The number of erroneous x is <=2B and
eventually <=N^(1-alpha/100). This verifies Section 1 of
Q110, not just a score bound.

Use Q110 Sections 2-3, including the actual n-wire probe
and sorting costs there, for literal recovery; its assembly
dependency is Q24 Section 2 with the corrected D2.1 convention.
The result has the same n wires and common eventual length
2^floor((1-alpha/20000)n). Check all N images. As in Q212
use a public maximum with s+6 and finite startup padding,
identity lengths two and five, canonical bounded small cases
for n>=2 and the one-wire parity convention (there is no
common length across both one-wire actions). Verified
failure falls back to padded input, never to an incorrect
answer. A successful deterministic table-only generator
yields identical entire words for every pair of spellings,
including unequal lengths, given both spellings and any
polynomial number of calls.

## 5. Sampling variant

If each reached price has a table-only trial returning a
verifiable section with probability >=N^(-C0), C0 fixed,
try ceil(N^(C0+1)) fresh times there. Check (214.3), the
syntactic budgets and the true reports (or use the separate
cover). Only the winning section is needed, regardless of
the original distribution of proposals. Exhaustion over J
adaptive calls costs <=J exp(-N) by conditioning on each
past. A separate verified cover with the same lower bound
costs one additional such term. Couple trials on equal
tables: all-tape correctness holds by the check, and only
failure can change the entire output word. The union bound
for polynomially many fresh calls is negligible in N even
against unbounded tests. All attempts have hard time caps.
No uniformity on a fiber of circuits is asserted.

## 6. A construction using only ordinary permutations

This section changes the interface of the search, not its final
goal. We use role 1's [shifted loading and conditioning](
discovery-resume/menu-reset.md), Sections 2-4, but pack **two**
short strings, regardless of the growing list size. This gives
a different alternative to paying a density loss to the power
log q. No projection or omission of an unknown answer from a
supplied list is assumed. The residual is a joint test on
the actual outputs of a proposed list algorithm.

For this section assume a deterministic table-only generator
of unranked menus for ordinary n-wire permutations F of
polynomial length, including the enlarged length below.
A menu is q<=poly(n) positive n-wire words of length <=E,
E=N^(1-alpha), with F(x) among their values except on
<=E inputs. This is a task, **not available in general**.
An implementation can try a heuristic and check every use
instead. We use the same generator on every occurrence of
the same task, independent of which records are being tested.
The price w will now have the stronger *row* cap

    beta=alpha/10^6, p=2^(-floor(beta n)), B=pN,
    w_X(x)=sum_y w(x,y) <= 1/B.

Fix two public binary l by n matrices A,C, l=O(log n),
or a polynomial-in-N list of such pairs. Write each address
as (u,v) with r=floor(alpha n/8) low bits, J0=2^r, H=N/J0.
Use XOR for addition, including offsets. For every offset d
and first slot v, request a menu on an ordinary permutation
W_(d,v). Its ideal output on (u,0) contains

    ( A P(u,v), C P((u,v)+d) )                                 (214.6)

in 2l low bits. Ignore all other output bits. Let L(x,x')
be this list of q strings, with x=(u,v), d=x+x'. Define R
by accepting proposals (x,y),(x',y') if (A y,C y') is
in L(x,x'). This is an actual relation, not the desired
answer. A weighted rectangle can be tested using these
four strings directly. It costs polynomial work in N
to generate this entire test table. We will not print it.

Here are the source details. Apply [sparse triple F3](
binary-route/fold.md) Section 4 to each of the 2l bits,
on the **same u** and slot v. A nonzero output form
is made one coordinate by a linear basis change; skip
zero forms. The second input is translated by d before P.
For each form the construction uses a conjugated controlled
translation with its direction in the kernel of that form.
Among the six touched labels per row, moved contacts have
expectation <=(6H)^2/(N/2-1) for a uniform nonzero such
direction. Minimize by table scans. Deleting the contacted
triples only for analysis, the nested commutator F3 gives
the desired simultaneous conditional triple; reinstatement
costs O(N/J0^2) disagreements. All operations on actual
labels are specified by the table; their literal cost is
O(s+poly(n)) by the two source directions and fixed-label
operations. For each partial 2l-bit answer extend to the
next bit by relabeling this triple to send the current
zero-padded label to the updated one if enabled. Give each
pair a distinct third label outside the data labels, possible
since J0>2^(2l+1) eventually. Different pairs in a step
have disjoint ideal supports. Thus W has an ordinary short
spelling of length O(2^(2l)(s+poly(n))) per request.
The compiler computes its actual full table without the
spelling, also off the slice. The ideal and actual actions
differ on O(2^(2l) N/J0^2) points by the triangle inequality.
Using disjoint, independently varying addresses in a single
sparse probe would not justify this polynomial source bill.

For independent uniform x,x', d is uniform independent of
x. Conditional on d, sum over all J0 first slots; each
bad menu point costs at most one u. Hence the true pair
miss fraction is at most

    e0 = J0 E/N + O(2^(2l)/J0) <= N^(-alpha/10).

Under w_X times itself, 1-tau<=e0/p^2. The cap is the
reason no conditioning on how the prices were chosen is
needed. The power here is **two**, not 2l. In return,
the rectangle term is not automatically small.

## 7. Getting a printable vote without fixing a whole address

If (214.1) holds at this w with gamma inverse polynomial
in n, one of the three differences in (214.2) is >=gamma.
We can realize its edge times p, without a section evaluating
every possible d for every x in the printed circuit.
For clarity write x=(u,v) for the *live* position in either
orientation. Choose a uniform high offset b and uniform low
constant j. Take the other address to be

    x'=(u+b,j).

For fixed x this is uniform. At high block u accept with
probability p N w_X(x'), else abstain. On acceptance use
the true answer at x', or its rival drawn conditionally
from w at x', as specified by the selected difference.
Store only acceptance and the other projected answer per
high block. These choices do not depend on v. Conditional
on acceptance the other record has exactly the required
distribution, and acceptance probability is p. For each
fixed v, d=(b,v+j) is a constant and the first slot is v
or j according to the orientation. Thus we get expected
gain >=p gamma for this test (zero on abstention). There
is no ratio between conditional and unconditional menu laws
because the list for an ordered pair is fixed.

Deterministically try both orientations, both anchor types,
and all b,j. For each high block choose its best among
abstention and the available projected anchor labels, by
summing the actual gains over v and rivals there. Choices
at different blocks have disjoint support, so this is at
least the expectation. Keep the highest verified total.
Use the separate menu for P once throughout; it may miss E
addresses. This procedure never calls a list generator
with the correct answer itself as advice.

To run Section 3 with row caps, multiply as before and
scale **row masses** by (214.4), retaining the new conditional
law within each row. The displayed divergence proof works
unchanged by grouping capped terms by row. One needs a bit
bound for different conditional denominators. In each row
keep the unnormalized products of factors C0-A0 g_i
for a=A0/C0=p gamma/2, starting with one for each column.
Rowwise normalization gives the conditional laws exactly.
After t steps their row sums have O(n+t log(2C0)) bits.
For the mass update each old row mass is multiplied by
the ratio of successive such sums (the common C0 cancels).
Use the product of the old sums as a common denominator
multiplier, then cap and normalize as for (214.4). This adds
at most O(N(n+t log(2C0))) bits each step, polynomial
in N. After T0=ceil(16(n+1)/(p gamma)^2)<=N^(3 beta)
steps, (214.5) holds for every row-capped law. If B
different rows each had a nonpositive rival, their uniform
witnesses would contradict this. Thus <=B+E errors suffice.

## 8. Cost and the concrete stopping alternative

Use the Q110 sorting parameters at alpha'=beta, but replace
its comparison cost by the direct cost here. Each comparison
tests two original x values under the prescribed affine
injections. A packed menu bit is an XOR over the J0 possible
live low slots v. For each fixed v translate the high part
by b if needed, and XOR v into the **actual** low wires,
gating on equality to v outside the word. This gives
the required zero there on the contributing inputs and
is an injective substitution everywhere. Q134 costs
(E+1)2^o(n) per word bit. Use Q109's linear-cost XOR rule.
The anchor lookup is a separate table of H entries, charged
once per bit by XOR of high equalities, **not multiplied
by J0**. P-menu word bits also use Q134 on the original
injection. Thus each base bit costs

    (J0(E+1)+H) 2^o(n).

Linear projections, comparing keys of O(log n) bits with
q alternatives, and tests involving the fixed slots have
O(log n) Boolean depth. Count T0 votes per P-menu candidate
by reducing triples of numbers in parallel to sum and shifted
carry until two remain. A full adder needs <40 AND/NOT layers
by direct XOR and majority formulas; <=4 log2(T0+2) reduction
stages suffice. Even ripple addition at the end uses
O(log T0) layers. Compare pairs and choose the first maximum
in parallel as in Section 4. A loose bound is 1024 log2(T0+2)
+ O(log n) layers including the two selected-index comparison.
With at most four copies per layer, the whole price is

    2^o(n) (T0+2)^2048 (J0(E+1)+H) <= N^(1-alpha/10)

eventually, since 6144 beta < alpha/40. Consequently the
Q110 Section 2 insertion bill poly(n) 2^(5 beta n/16)
times this price fits N^(1-beta/3). The selected P-menu
has polynomially many original words, with <=B+E errors,
well below N^(1-beta/100). Its conjugations, sparse corrections
and Q24 assembly are as in Q110 Section 3, giving exponent
saving beta/20000. Section 4's verification, fallback,
padding and identical-word conclusion apply at this rate.
In particular these are actual printed gates; there is no
high-block memory available during evaluation.

If all lists are present but no such vote is found, the
algorithm has a single row-capped w for which **each tried
projection pair** has rectangle probability greater than

    1 - delta,             delta=4 gamma + 4 e0/p^2.

This follows contrapositively from (214.2) and the anchor
implementation. It localizes the missing statement. For
example fix any distribution on the tried keys. There is
even a set of >=B/40 distinct addresses with one specified
rival each for which uniform independent draws admit the
four corners with probability >=1-O(delta+1/B) averaged
over those keys. Here are details for obtaining it.

Let h=floor(B/16). Sample h independent records from w.
Count equal-address pairs among distinct indices as K, so
E K <= h/32. Let U be the average rectangle failure on all
ordered index pairs, including diagonals, averaged over
keys. E U <= delta+1/h. Fix draws by conditional expectation
of K/h+U/(8(delta+1/h)), initially <=5/32. These are one-
and two-record sums. Use any rational upper bound on delta
(or use actual mean failure in its place), with polynomial
bit cost. Removing duplicate addresses deletes at most K
records. More than h/2 remain, and the failure average on
them is <=4 U by nonnegativity. This proves the assertion
with an absolute constant; it is an average over keys, not
a simultaneous bound for all keys.

**First gaps.** Construct the ordinary menus for every short
source. Given such a method, ensure a winning vote for every
reached w, or make use of the resulting coherent alternatives
without assuming they can be independently discarded. A list
can include all four corners even when its size is only four.
The separate [many-position method](discovery-resume/menu-reset.md)
pays for more independent choices instead; it does not prove
constant saving for growing q. Nothing here proves that
arbitrary short words have the extra property.
