# Two missing vertices for a whole private batch

20 December 2026. Role 2, base 146675c (direct checkpoint 14fc7f8).
[Plan](../plan.md), [checkpoint](checkpoint.md). Author argument,
not independently audited. **Unrestricted B: unresolved.** No new
assumption or candidate security claim.

**Conditional reduction.** I give a compiler transformation and its
comparison bound. Its input is *code* for two short leaf algorithms;
I have not constructed that code with the required estimates. In
particular, the estimates below are not proposed as black boxes.
The only cryptographic comparison in the transformation itself is
an ordinary independent Boolean generator. The final array and word
handoff is separate.

The [four-stream addendum](four-stream.md) gives a second sufficient
read: one product and two pads, with no universal formula in the
leaf key. It uses independent diagonal sharing on the product track.

[Q76](../independent-batches.md) allows a general private batch but
asks for negligible simulation error. [The signed route](../binary-route/paired-audit.md)
gets a constant for one-key publication with an input-independent
public setup. Here the **entire bank can depend jointly on all keys**
and the input comparison costs a **constant**, even averaged over
the target slot and iid batch. There is no prescribed marginal,
programmable public column or auxiliary disclosure of setup coins.
I change the function and ask for better utility than just positive
correlation; these are not implications between the leaf problems.
This uses neither the freeze-v2 D12 step nor an imported issuance
theorem.

Two devices make this work:

* Use three dummy-parent simulations, weighted +1,+1,-1. Two
  nonadjacent possible locations of a missing table suffice. Every
  term left after cancellation has two independent *batch* challenges.
  A second estimate controls the effect of signed simulations even
  on arbitrary, inconsistent tables.
* Grow the number of summands upwards while keeping a fixed cycle
  and just three summands at a leaf. Stop squaring at a fixed
  inverse power of N. A final complete graph now has enough ports
  for the one-accumulator argument without asking for more at a leaf.

## 1. Parameters and tables

Target: comparison B for every fixed polynomial source bound s(n),
N=2^n, exact on every bounded fair tape. Positive NOT, CNOT and
Toffoli, distinct wires, unordered controls, rightmost acts first.
Both equivalent inputs (possibly of different lengths), the whole
words and all public information are given to nonuniform poly(N)
tests with poly(N) fresh calls. Gap negligible in N uniformly in
the pair. No uniform distribution on words is intended.

First implement the scalar part: one fixed public fan-in-two
depth bound o(n) as in [the array handoff](../binary-route/array.md)
Section 1, n/4 <= h <= n-3. Use

    a=floor(h/2), b=h-a, I=2^a, J=2^b, r=2^floor(b/4),
    w=2^floor(b/2), E=2^e, e=o(n), M=JE.

The first a input bits select a row. Eventually r divides I; put
consecutive r rows in one batch. Addition of bits or tables is XOR.

Use the independent Boolean NC0 generator of [Jain, Lin and Sahai,
Definition 3.3, PDF p. 14](https://opencryptology.org/2021/1334/versions/20240114T061328Z.pdf#page=14):
uniformly constructible, fixed stretch at least k^(1+tau), tau>0,
negligible gap in k against every nonuniform polynomial size.
No other primitive from that paper is used. As in [Q9](../common-affine.md)
Section 2, a constant l with (1+tau)^l>5 suffices to expand w bits
to M bits by composition and truncation (one can truncate to a
fixed lower stretch at each step). Call this R. All used lengths
are N^Omega(1) to N^O(1). The ordinary hybrids replace the first
expansion of a fresh uniform string, then the next, computing the
remaining maps. Write eta for the maximal resulting absolute gap
on [-1,1] tests at the enlarged sizes. R has constant locality t.

Take exactly the fixed universal formula encoding in Q9 Sections
2-3, **before** its common dictionary. The universal tree has
private bits z (including row and circuit description) of length
2^o(n), and public column bits. Fix E publicly as a power of two
covering the coin and record lengths per column, padding with
unused coins and zero records. Denote the M-bit row encoding by
F(z,x), using R(x), |x|=w, for its coin array. For clarity, the
properties needed are:

1. All coin strings decode, by a fixed depth-o(n) formula per
   column. With independent fair coins the joint encoding law
   depends only on the J answers.
2. Every encoded bit has a public list of at most 7 max(1,t)
   arguments in (z,x). There is no private indexing into that list.

Indeed at depth i use masked wire bits and two strings of length
2^(i+1)-2. Reveal active leaf labels and the root mask. Each of the
four entries of an internal gate gives the masked output label
for those masked inputs, XOR the corresponding halves of the two
child strings. The halves have exactly the label length. The
fixed gate truth table, three masks, two possible payload bits
and two pads give the stated locality (leaf selections also fit).
The active entry decodes for every tape. With fair coins, choose
all masked bits and active labels' strings uniformly, and determine
the root mask from the answer. Each inactive entry has a distinct
unused half; integrate inactive entries from leaves upwards so no
selected half is still needed as a lower inactive payload. This
gives independent uniform inactive entries. Columns use disjoint
coins. Repeated variables are separate occurrences.

Use the **one** public map

    Z(v) = F(z,x) + R(u),     v=(z,x,u),    |u|=w,
    H_k(v_1,...,v_k) = sum_i Z(v_i).

Use all bit strings as inputs, not just genuine formula descriptions.
Take d=8 max(1,t); each coordinate of Z has binary multilinear
degree <=d. Z of a fresh uniform v is pseudorandom by its last
summand, as is H_k of a fresh uniform list, at cost eta. This is
used only where the corresponding fresh seed is not otherwise
read. The final desired row is Z(z,x,0^w) with independent uniform x
and a public correction R(0^w).

## 2. First missing algorithm, and how little accuracy is used

Set B=2^(2d+1)-1, P=5B, C=2^(10P+30). Fix the following interface
for **one** leaf. The quantities below measure actual proposed
algorithms; to finish one must derive their bounds, not assume a
sampler-specific comparison.

* Real gets r triples of Z inputs and emits a bank, r programs
  and any other public fields jointly. Sim gets a target slot t*,
  all the other triples and one M-bit string Y. It must be total
  even for arbitrary Y, with the same output format. Both are
  bounded poly(N) fair-bit algorithms. No target is given to Real.
* On iid fair triples V and independent uniform t*, compare complete
  Real(V) and Sim(t*,V_-t*,H_3(V_t*)) **given V and t***. Let beta
  be the maximum Boolean gap at the sizes used below. Let p be
  the probability that the real slot has more than floor(M^(7/8))
  wrong answers, over the same draws and issuance. Sufficient:
  beta,p <= 1/(16C) eventually at every enlarged poly(N) size.
  Nothing is required of Sim's answers.
* Programs have a public schedule of A5 instructions on address
  m in [M], selecting a control table at each position and one
  permutation per branch, with a fixed binary test of the product.
  Count **all** alternatives summed over positions, including
  constants. Allow <= M^(7/8) 2^o(n) global options independent
  of all batches and keys, and <= M^(1/8) 2^o(n) batch options
  per bank, allowed to depend on the entire batch. Global tables
  are fixed by public bounds. A batch option can be used in any
  of its r programs. The format, including legal total parsing,
  is required on every tape. Tables and every public field are
  included; their generation and representation take poly(N).
  These are physical menu prices, not a simultaneous limit of
  M^(1/8) bits on a publisher's working memory.

Normalize every slot to an exact channel. Check all M positions
and XOR a padded list of at most floor(M^(7/8)) equality corrections.
On overflow instead enable a clear program using the actual triple.
This fits: for each of O_d(1) argument roles scan all input bits
with a public address test for which index occurs and a per-slot
bit. Exactly one index per role is active (use dummy bits); include
the fixed local truth-table bits as public columns. Constant-depth
Boolean composition and the fixed product test use constant copies
as in [plain](../binary-route/plain.md) Section 4. Equality against
a privately selected index costs poly(n) global options by balanced
conjunction of bit comparisons. For a list of disjoint corrections
concatenate conditional copies of a common cycle, disabling
unused entries. Total extra global price poly(n)(M^(7/8)+w+|z|).
Use fixed positions even when disabled. Clear inputs only appear
in an enabled fallback; disabled fields use fixed fillers.

For Sim do exactly this on the companions and use Y to repair
the target, with an inert dummy fallback at its overflow. In the
comparison first make just this change to Real's target fallback,
cost p, then the rest is common postprocessing given the challenge.
Do not require all r slots to succeed together. Finally wrap
each call in an independent fair cyclic shift of slot labels, undo
the shift on the readings and publish it. For **each fixed logical**
target the physical one is uniform and independent of the iid
ordered physical inputs. Thus for [-1,1] tests including the
inputs the bottom gap is at most 2(beta+p) <= 1/(4C). The honest
channel is exact everywhere. No verification event is conditioned on.

## 3. Honest widening on a fixed cycle

Set

    t0=ceil(log2(log2(n+4))),   K=2^(d t0+1)-1,
    m0=ceil(log2(12n)),   k_0=3,
    k_(j+1) = min(K, 5(k_j-2)),   0 <= j < m0.

All arities k_j are odd. Before truncation k_j=(5+5^j)/2;
since K=polylog(n), k_m0=K eventually. Here t0 tends to
infinity but P is a constant independent of n, K and the
comparison accuracy.

At a node implementing H_k' from children implementing H_k, do
the following separately for every row of the r-row batch.
Make P vertices on a simple cycle. Give each edge an independent
uniform Z input, in one slot at each end. This uses two slots
per vertex. Divide the ordered vertices into five intervals of
B. Each interval in each of the k-2 remaining tracks can share
one Z input. Fill these 5(k-2) places with the k' parent inputs
once each, filling any remaining (even number of) places with
pairs of the first parent input.

In each place independently choose a degree <=2 multilinear
polynomial on 2d+1 binary variables with vector constant the
assigned input and fresh uniform nonconstant coefficients.
Use its evaluations on all nonzero points in the interval.
The XOR of the children's tables is the parent's: each composed
coordinate has degree at most 2d, so its sum over the full cube
vanishes; the missing point gives the constant-input value.
Pairs cancel, as does each edge contribution. Issue the P child
batches independently conditional on their keys; output the whole
tuple, reading by XOR. No polynomial coefficients, parent inputs
or intermediate keys are public unless actually published by a
child. This recursion is the honest algorithm; no signed choice
ever occurs in it.

For fixed arbitrary parents the batches at any two **nonadjacent**
vertices are iid uniform, including all r slots. At adjacent
vertices the only aliases are the common edge seeds. Indeed
two distinct nonzero binary points are linearly independent,
so already the random linear coefficients make the evaluations
independent. Given one or two such batches, fill the remaining
variables with the exact conditional law by drawing the quadratic
coefficients, choosing free linear coefficients and solving for
the pivots separately in each place and row. Fix incident edges
and draw unused edges independently. Repetition of a parent
constant does not repeat any random coefficients. These facts
also hold with an arbitrary dummy parent in one row.

## 4. Signed tests and their size

An ordinary algorithm is a probability kernel. A signed kernel
below is a sum of W ordinary algorithms with signs, with total
mass one, not necessarily positive. Its difference from an
ordinary channel has absolute list length <=1+W. A **test bound**
L means the absolute expectation on each [-1,1] efficient test
is <=L. This is different from list length. We use dyadic tests;
a Boolean gap costs at most twice as much by a random threshold,
or convex combination of hardwired thresholds.

Here are details of the product estimate used below. Suppose a
constant number f of independent signed factors have list lengths
<=U and test bounds a_i <=3. At enlarged sizes their product
on a joint test has bound

    product_i a_i + sigma

for any chosen dyadic 0<sigma<1. The input of an averaged factor
is part of that factor's output. A common efficient randomized
completion conditional on these outputs can be put in the test.
For pointwise bounds one may also fix all outside keys first.

To prove this, fix a prefix and integrate the remaining factors.
The induction bound holds for every hardwired prefix. Estimate
that signed suffix value on the current input by summing the
<=U^f signed branches, each averaged over independent tapes.
For mean absolute error <=tau it suffices to take
ceil((2 U^f/tau)^2) samples per branch by the variance bound,
with dyadic rounding error <=tau/2. Clip to the induction
interval, which contains the true mean, then normalize to
[-1,1] and apply the current comparison. Equivalently use
thresholds on the clipped value, so division by a tiny bound
does not cost a large sample size. Rounding interval ends
outwards by <=tau is harmless. Integration error costs at most
U tau against the current list. Iterating with, for example,
tau <= sigma/(100^f (U+1)) suffices, using outward dyadic bounds.
One can fix the estimator's coins after averaging the test
bound. This proves the estimate also for differences of joint
input/output laws.

For constant f the required test size is at most

    poly_f(U,1/sigma) (S+A),

where S is the starting test size and A bounds one ordinary
sampler, completion and input handling. Use addition and
thresholds on samples of Boolean tests (randomize a bounded
test first); no polynomial power of S or A is needed. The
suffix bound for fixed prefixes uses smaller tests; the
normalized test at each step is built by sampling the original
suffix, not by inserting estimators inside estimators. Even
constant many such enlargements obey the display. Ordinary
PRG switches, in contrast, can simply pay full list length
times eta.

## 5. Two holes and three terms

Fix a logical row t* throughout. Write O for the honest channel
at one height, S(Y) for its proof-only signed kernel, with the
*entire remaining batch of keys* implicit in S. Let

    Delta(V) = O(V) - S(H_k(V_t*)).

At height zero use Section 2; S is positive for every Y.
Let b_j bound Delta at height j: averaged with the input
included for j=0, **pointwise for every fixed V** for j>=1.
Also let L_j bound S(Y) pointwise on every Y and every list
of companions. Initially L_0=W_0=1.

For the next S on arbitrary Y, keep the parent companions,
put an all-zero list D in the target row, share as in Section 3
and put e'=Y+H_k'(D). Number vertices from zero and take
i=0, l=2. For A a subset of {i,l} and a in A, let Q(A,a)
use the child S at each vertex in A with its genuine dummy-side
target table, except that a adds e' to its argument. Use honest
O elsewhere. S at a vertex always gets its actual child companions.
Keep exactly the same output layout, without annotations. Set

    S_new(Y) = Q({i},i) + Q({l},l) - Q({i,l},i).

Its mass is one and W_new <= 2 W + W^2 <= 3 W^2. In particular
W_j <= 3^(2^j-1) and W_m0 <= N^40. Each ordinary branch can
be run in bounded poly(N) time: it traverses a subtree of the
honest P-ary tree with the indicated substitutions. Branch
lists can be enumerated in polynomial time up to this height.

**Arbitrary tables.** The middle term has bound L by fixing
all sharing and outside tapes. The difference of the first and
last has just one shifted S at i beside one genuine Delta at l.
For j>=1 fix all sharing and apply Section 4 with bounds L,b.
At j=0 the shifted S is positive; given the challenge batch
at l, draw all other shares conditionally and run it inside the
test. Thus at slack sigma,

    L_new <= L(1+b) + sigma.                         (1)

The table shift can be completely arbitrary. This estimate
keeps powers of the list length off the squared gap in (2).

**Genuine tables.** To compare O_new to S_new on the actual
answer Y, expand O=S+Delta at non-hole vertices in vertex
order, separately in the real and three dummy expressions.
Stop a branch on its first two nonadjacent differences, leaving
the suffix unchanged. A completed branch has difference set A'
empty, a singleton, or an adjacent pair; there are at most
1+2P such sets. On the dummy side its combined coefficient is

    1[i not in A'] + 1[l not in A'] - 1[i,l both not in A'] = 1,

since i,l cannot both belong to A'. We need equality of the
corresponding laws up to ordinary generator switches, not just
this coefficient identity.

Fix the companion shares, whose entire distribution is unchanged.
Retain the target keys at A', including their edge aliases.
Their law is independent of the target parent by Section 3.
They are the only target keys needed by differences. Elsewhere
only S occurs, reading the target through its table. The cycle
minus A' is connected. Replace the target Z streams on a
spanning tree there by uniform M-bit strings, consistently at
both ends. Each seed is fresh and used nowhere else, even in
the published bank of a simulated vertex, by its **input**
interface. The correction e' depends only on the parent answer
and dummy constant. Uniform tree edges give exactly a uniform
vector of surviving table arguments subject to the one constraint

    XOR of surviving arguments = Y + sum_(v in A') H_k(V_(v,t*)).

For example, solve for tree edges from leaves to root to see
bijectivity at fixed remaining data. All hole locations therefore
give the same signed term after the switches, including the
companions' publications. This costs at most P(1+W)^P eta per
completed term by expanding signed lists. We never replace an
edge incident to an exposed vertex.

A stopped branch contains the selected two differences and at
most one additional difference. At height zero the selected
two input batches are independent iid, with exact conditional
completion as above. Put that completion and all other channels
inside the joint test, splitting the possible third difference
into two signed branches. Section 4 costs <=2(b^2+sigma).
At higher heights fix the sharing: each selected difference
costs b, every S including a shifted one costs L, every O costs
one and an extra difference costs <=1+L. Section 4 costs at
most 3^P b^2 + sigma when L<=2. No challenge inputs are
conditioned on the other outputs. The number of stops per
expression is <=P(1+2P), by counting the low sets just before
the stopping step. Counting all four expressions gives the
loose bound

    b_new <= C (b^2 + sigma + (1+W)^P eta).          (2)

**Budgets.** Use a_j=2^(-2^j)/(2C). We have b_0<=a_0.
At step j choose dyadic sigma <= a_(j+1)/(4C) within a factor
two of that upper bound. The last term inside (2) is also
<=a_(j+1)/(4C) eventually: W<=N^40, P fixed, 2^m0<24n,
and eta is negligible at the enlarged polynomial sizes.
Since C a_j^2=a_(j+1)/2, induction gives b_j<=a_j.
Equation (1) gives L_j<=exp(sum_i (a_i+sigma_i))<2.
For sizes, take a **single** polynomial A(N) covering all
ordinary branch and wiring work at every height. Going down
one step multiplies S+A by at most 2^O_P(2^j) by Section 4;
the sum of the exponents through m0 is O_P(n), not O(n log n).
Thus the required bottom and generator sizes really are
polynomial for any fixed polynomial starting size. We have
an honest exact channel O* for arbitrary batches of K-tuples
and a proof kernel S* with pointwise gap <=N^(-12) and
absolute list length <=N^40. This is not yet negligible.

## 6. Negligible gap for an unrestricted row

Use the single-accumulator method of [paired-audit](../binary-route/paired-audit.md)
Section 5, instantiated as follows. In each row independently
share the **single** desired input v=(z,x,0^w) by a random
degree <=t0 binary polynomial on d t0+1 variables with this
vector constant. At the K nonzero points put its evaluations
in the first slot. Use a complete graph, one fresh uniform Z
input per edge filling K-1 further slots at each end. Process
each vertex by an independent O* **on its entire batch**, then
XOR. In the target row write U_j=H_K(V_(j,t*)), T=Z(v).
The full-cube degree bound gives sum_j U_j=T on every tape.

Any <=t0 evaluations are uniform independent of the constant.
To isolate one selected point from zero and all others, multiply
one affine separator for each other point including zero.
The result has degree <=t0 and constant zero. These functions
give full evaluation rank on the nonconstant coefficients.
Edge variables are independent except for their prescribed
aliases. In comparing a target row, fix all top companion data
from all other rows in its batch. They are independent of this
row's top choices. Do **not** fix the resulting bank or any
outputs of O*.

For any desired fixed c>0 take a fixed integer q with
12q>c+50. This cutoff is not in the algorithm. Use the signed
expansion below, writing Delta_j=O*_j-S*_j(U_j), where the
subscript keeps the old **companion inputs** at that vertex.

1. Expand in order until the first S*, recording each earlier
   Delta as an old exposure. At the first S* (root a) retain
   S*_a(X) with X=U_a.
2. At j after the root, expand O*_j. The Delta branch is an old
   exposure. In the S*_j(U_j) branch replace the fresh target
   edge (a,j) by a uniform stream. Its only appearances are
   in X and U_j, once each, even after earlier absorptions:
   neither endpoint reads its old target key and no third
   vertex has this edge. At fixed other data this is a uniform
   split of X+U_j. Next use a fresh independent uniform K-list
   w_j for the new j part, translating the root accordingly:

       X <- X + U_j + H_K(w_j).

   The right side uses the old arguments. This second change
   is an ordinary H_K switch: before changing the channel
   neither factor needs the new seed, only its output.
3. At j write S*_j(H_K(w_j))=O*_j(w_j)-Delta_j(w_j). Keep
   the first branch as a real channel and the second as a
   fresh difference with a minus sign. Both use the original
   companions. Neither exposes the old target key. Stop at q
   differences of either kind, leaving the suffix real.

There are K^O(q) terms, since each step apart from the first
root choice has only one continuing choice without a difference.
Every ordinary switch costs <=(1+N^40)^(q+2) eta, including
the accumulator. This is polynomial loss for fixed c. In a
stopped term, fix sampled data, including all arguments and
external keys. The q channels have independent private tapes
even with these keys fixed. Apply Section 4 with slack
N^(-12q-2) to their product, for bound <=2 N^(-12q).
The one possible accumulator costs at most N^40 by its list.
Thus all stops together cost o(N^(-c)), with only polynomial
test enlargement for each c. The scalar recursion of Section 5
is run in the proof with this enlarged starting size.

Eventually q<t0. In every completed term there is a root.
The old exposed set A has size <q; its evaluations and incident
edge seeds have a parent-independent joint law. For the set D'
of absorbed vertices the final root argument is

    X = T + sum_(j in A) U_j + sum_(j in D') H_K(w_j).

Consequently the whole completed term uses the target parent
only via T. Sample the old exposed data with the required aliases
and the fresh w_j independently. This is an efficient signed
list per term, *not* an assertion that the sum is a sampler.
All other programs and all public fields in its batches remain
in the term. In particular there is no conditional sampling
given the companion outputs.

Now average over the target row's private x. Only T still uses
it. Replace R(x) in its F by independent fair coins, paying
at most K^O(q)(1+N^40)^(q+1) eta. This is legitimate **after**
the term reduction, not for publications given x. By Section 1
the resulting distribution of T is identical for any two private
formulas with the same row of answers. Undo the steps for the
other formula. Both descriptions can be fixed in the tests.
The bound holds for every c with the same honest algorithm.
Change one row at a time (at most I); other batches can be
regenerated. This proves negligible full scalar comparison
conditional on the leaf estimates and the ordinary generator.

## 7. Physical count and outer contract

Here one can use literal A5 lists, without a change of column
coordinates. For each of E offsets in turn, restrict every
control table to that offset and the J possible columns. In
each instruction position, each alternative, branch and A5
permutation defines a row flag (selects that alternative and
permutation) and a column flag (takes that branch). For a global
option use at most I row points; for a batch option include only
rows of that batch, at most r points, with the *full* row index.
The column flag uses at most J points. A set of points costs
poly(n) times its cardinality plus a constant: use balanced
AND for equality and concatenate conditional cycles on mutually
exclusive points. Conjoin the two flags by the constant-copy
group rule and emit the specified permutation on success.
Exactly one alternative acts. These operations are on the
existing joint output, not fresh calls per flag.

For specificity, the A5 Boolean rules can use a commutator
of two noncommuting cycles for AND, since normal generation
by any nonidentity element gives any desired constant output
by a bounded product of conjugates and inverses. NOT uses an
inverse and a constant. For an arbitrary product g the fixed
binary test also costs constant copies: isolate g=g0 by starting
with a constant nonidentity word and for each g1 != g0 taking
a commutator with a conjugate of g g1^(-1) noncommuting at g0.
Such a conjugate exists by simplicity and trivial center. This
kills g1 and preserves earlier zeros. Convert and concatenate
the disjoint successful cases. All cost constants are independent
of n. This explains the whole-product use of [plain](../binary-route/plain.md)
Section 4 and [public](../binary-route/public.md) Section 6.

The number K P^m0 of honest leaf calls per batch is poly(n).
Use balanced XOR of the normalized products, remove the public
R(0^w) and decode the E-bit record for each column. The XOR
cost is polynomial in the number of leaves; the universal
decoder at depth o(n) incurs a 2^o(n) factor. Thus including
all options, fixed offsets and copies the scalar length is at
most

    2^o(n) [ (I+J) M^(7/8) + (I/r)(r+J) M^(1/8) ]
        <= 2^(h-b/8+o(n)).

In particular take final xi=1/32. All compiled instructions
are constants or one-bit choices on A5. They implement identity
or a specified 5-cycle on all five states. Pins substitute in
the same lists. Pad to a public bound by identities. Exhaustive
verification on all addresses and states takes poly(N); a
uniform full-formula expansion of depth o(n) fits as an exact
fallback for sufficiently large n. No security loss is needed
for this fallback since the stated honest construction is
exact. On bounded exceptional dimensions use canonical truth
tables. All sampler calls, shifts, scans and private polynomial
sharing take bounded polynomial time, space and fair bits.
The security comparison covered even the unpacked complete
scalar transcript. Auxiliary tables are internal to compilation;
there is no setup or auxiliary input required to execute a word.

**Separate conditional handoff.** For the rest I use the direct
checkpoint's [array argument](../binary-route/array.md) Sections
2-4,8 and [outer accounting](../review-q9-q11/outer.md), including
its routing and shuffle dependencies, not a new verification of
all of those lemmas. The additional cryptographic term there is
ordinary decision LWE: dimension D=n^C0 for a sufficiently large
fixed integer C0>=3, ell=2 ceil(n^4/2), modulus 2^ell,
R0=(D+1)ell+4n^2 columns, uniform matrix and secret, independent
integer errors proportional to exp(-pi x^2/D^2) reduced modulo
the modulus, compared with independent uniform output. The
handoff needs negligible-in-N gap at every enlarged poly(N)
size for the stated parameterization. This is separate from
the small leaf comparison and supplies no issuer here.

The shuffle input in the outer accounting is the statement of
[Signed tensor densities and diagram budgets for the Thorp shuffle,
Corollary 1.2, pp. 1-2](https://www.emergentmind.com/openai-math-explorer/papers/475.pdf?v=adc7f12#page=2).
With its dimension equal to the outer leaf width, one sweep uses
the successive coordinate matchings with independent fair switches.
The corollary gives vanishing squared centered density norm against
uniform on the full symmetric group after a fixed number of sweeps.
Thus the norm is eventually <=1, also after further sweeps by
contraction and under reversing composition by inversion. This
checks the cited statement's interface, not its external proof.

With chi=xi/4, eps=xi/[144(8+xi)], the cited strict slack
allows L=2^floor((1-eps)n) positive symbols on the same n wires.
A literal label costs g=2+3 ceil(log2(n+1)) bits: gL bits for
gate-count length, or choose floor(L/g) symbols for Theta(L)
serialized bits. Use the actual surplus, eventually >=6, with
doubled NOTs and for odd surplus first the identity
X_a CX_ab X_a CX_ab X_b (control a). Fixed schedules use the
common s(n), not either actual spelling length. The outer
comparison includes all dependent copies, inverses, corrections
and pads. Intermediate private tapes are not released. Apply
postprocessing to whole publications, never just one evaluated
answer; for Q fresh calls telescope Q times with the other
calls generated from the supplied descriptions. All polynomial
losses preserve negligible gap. Generation is poly(N,s).
For finite exceptional n>=2 select the length-lex shortest
equivalent word and pad to s(n)+6; for n=0 use empty, for n=1
use empty or NOT by endpoint. One length across both one-wire
endpoints is impossible by parity, as noted in the plan's
outer references.

## 8. Checks and verdict

* At the smallest track count k=3 the parent can take five
  summands, with no free edge port left. At the cap any spare
  places come in pairs. Identical constants must use independent
  polynomials; otherwise nonadjacent independence need not follow.
* A singleton exposure at i leaves only the +1 hole at l.
  Adjacent endpoints may share a seed, so are deliberately
  retained, not used as two challenges. A deleted adjacent
  pair leaves a path. Empty exposure needs a spanning tree,
  not independence of all cycle edges after taking parities.
* No independence is required inside one arbitrarily correlated
  bank. Only distinct honest calls have fresh tapes. In particular
  a public bank that depends on the target is **not** treated
  as fixed advice when applying the leaf comparison.
* Raw accuracy on every address is unnecessary, but a large
  probability of overflowing the target's correction capacity
  is not covered. The alphabet and length count are for the
  full compiled word; a short description of a long evaluation
  procedure would not meet the bound.

**First remaining lemma (unproved).** Construct the two bounded
algorithms of Section 2 for the explicit triple of Z tables of
Section 1, with the simultaneous menu, overflow and comparison
bounds, by unconditional means or reductions to eligible independent
primitives. The clear input scan gives the read and fits the global
price; it is not a construction of the simulated joint publication.
The two-hole argument supplies no such initial comparison. Thus
the result is a sufficient bridge, not an unrestricted solution,
an endorsement of a candidate, or an added premise.
