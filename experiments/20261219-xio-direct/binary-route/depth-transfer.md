# Depth reduction with shared intermediate answers

20 December 2026. **Keep, proved here at restricted author scope.**
[December B](../plan.md), [checkpoint](depth-checkpoint.md). No
cryptographic premise. I get a transfer for superlinear formulas and
shared Boolean circuits, not all polynomial-size words.

The main step is Section 2: reduce an adaptive composition to a real
polynomial at cost proportional to the **sum along one path** of the
constant-error degrees of its tests. There is no factor log(number of
tests) for reliable intermediate bits, and no multiplicative charge for
the number of times a bit is used later. The reduced polynomial itself
need not be canonical. We replace it by votes chosen only from the actual
table. Their deterministic choice gives exact comparison.

## 1. Concrete consequences

Use N=2^n and any fixed polynomial bound s(n) on positive n-wire NOT,
CNOT and Toffoli lists, distinct wires, rightmost acts first. For each
orientation of the permutation take any basis of binary masks of its
outputs. Witnesses below are separate for each scalar bit. Work at
sufficiently large n with fixed constants.

* **Shared AND/OR computation.** Ask successive Boolean questions.
  At a question one may use an AND/OR/NOT formula with L nonconstant
  leaf occurrences. The leaves can be arbitrary binary polynomials of
  fixed degree K>=1 on the original inputs, e.g. dense parities.
  Later questions and the answer may depend arbitrarily on *all*
  earlier answers. There is no charge for using those answers again.
  Only require, on every executed path,

      sum sqrt(L) = o(n/log(n+2)).                                (1)

  If there are O(n) distinct leaf functions per path, o(n) suffices,
  even a sufficiently small fixed multiple of n. Constants and
  questions determined by past answers can be contracted away.
  Thus single ordinary De Morgan formulas of size o(n^2) work,
  including arbitrary unbalance and repetitions. So do sizes up to
  c n^2 for a fixed sufficiently small c>0. This last assertion is
  for O(n) distinct leaves, in particular raw literals.
* For a DAG, expose t shared answers including the final bit. After
  fixing earlier answers, suppose the t definitions are formulas
  of the above kind with total leaf charge S. It suffices that
  t S=o(n^2/log^2(n+2)), or t S=o(n^2) for O(n) distinct leaves,
  by Cauchy-Schwarz. For instance t=O(n^(1/4)), S=O(n^(3/2))
  fit, even with arbitrary polynomial processing of previous answers
  selecting later definitions. A chain whose next stage uses the
  previous stage many times need not be unfolded. In the usual gate
  DAG one can mark every reused internal output and the root; after
  replacing earlier marked outputs by constants, each remaining
  formula tree is charged only its own leaves. More generally use
  any decomposition satisfying (1). Section 3 gives mixed XOR costs
  and also tests not specified as formulas.
* **Large bottom modules.** Instead allow a polynomial-size alphabet
  of arbitrary signals on <=b inputs each, with different and
  overlapping supports. The signals themselves can use arbitrary
  circuits. For b=o(n) it suffices to have (1) and
  b sum sqrt(L)=O(n). For example take b=floor(n^(1/3)) and a
  top De Morgan formula of O(n^(4/3)) leaves. Even counting just
  formal leaf inputs, the expanded charge can be of order n^(5/3).
  There need not be a constant grouping of *all* bottom signals by
  omitted input sets. Only the signals selected in one reduced
  monomial have to be grouped.

In all these cases one gets a deterministic bounded poly(N,s)
compiler on the same wires with the identical complete word on
qualifying equivalent spellings, including unequal source lengths
and arbitrary repeated use. The eventual public length is
2^floor((1-gamma/64)n) for the fixed gamma in Section 4. Correctness
is exact on every input and tape; outside the class retain Q32's
verified fallback without asserting comparison. Use Q32's finite
conventions, including n=0 empty and the n=1 parity exception to
a common length. This is not a fixed-length uniform sampling claim.

## 2. Joint truncation on an adaptive tree

Unroll the computation on its *answers*, not on copies of the formulas
that supplied them. At node v let y be a vector of Boolean signals,
and assume a real polynomial p_v(y) of integer degree bound q_v>=1,
valued in [0,1] with error <=1/4 for a total Boolean question on
the entire formal cube. The question must agree with the intended
one on genuine visits. Let D bound the sum of q_v on every true path.
Prune before a query would exceed D, returning any answer at such a
leaf. This preserves the genuine computation. We now have a finite
binary tree of depth <=D even on impossible transcripts. Take D>=1;
empty paths need no reductions.

**Lemma.** There is a polynomial for the output sign with absolute
error <1/16 on genuine inputs, degree <=416D, and absolute value
<=17/16 even on arbitrary formal input bits. Its individual path
summands are bounded by 17/16 on their respective formal cubes too.

Proof. At level l>=0 of precision, take the probability of a majority
of 8(l+2) independent trials of probability p_v, ties fixed. This is a
polynomial of degree <=8(l+2)q_v. Where the error promise holds the
new error is <=(3/4)^(4(l+2)) <= 2^(-l-2): for each wrong trial
indicator X, E 3^X<=3/2 and apply Markov at half the trials.
Write the resulting two-component answer distribution as a telescoping
sum of increments H_(v,l), taking level zero as its own increment.
At infinity the sum is the exact point mass. The absolute sums across
the two answers at a node satisfy

    h_0=1,     h_l=(3/2) 2^(-l) for l>=1                         (2)

as upper bounds, by adding the errors of consecutive levels.

Bin the nodes by D/2^(j+1) < q_v <= D/2^j, j>=0. For a path pi
let m_j be its number of visits to bin j. For each bin expand the
product of its exact answer indicators along pi in the H increments,
keeping terms with

    sum of levels in that bin <= 8(m_j+j+1).

Multiply the truncated bin products, then sum over paths with the
output signs. All sums defining this polynomial are finite. On one
path its degree is bounded by

    8 sum_j (D/2^j) (10 m_j + 8(j+1))
       <= 8(20+32) D = 416 D.                                    (3)

Here sum_j m_j D/2^j <=2D. Formula (3) does not charge a separate
worst-case number of visits to each bin.

For clarity, the following bound is on the **sum of absolute path
errors**, not just the error of one path. Write each retained bin as
exact minus its tail and expand the difference from the exact product
over nonempty sets J of tail bins. Fix J, positive visit counts m_j
and ordered levels for those visits for j in J. Sum the absolute
products over all matching paths. This costs at most the product
of (2) over the specified visits. Indeed assign increments in visit
order in each bin, normalizing by h_l. At other nodes use exact point
masses. The absolute outgoing weights sum to <=1 at every node, and
discarding paths with the wrong counts can only decrease that total.
This proof permits arbitrary interleaving and adaptive changes of
questions after each answer.

Since sum_l h_l 2^(l/2) = 1+1.5/(sqrt(2)-1) < 5, one tail bin
including the choice of its positive count costs at most

    sum_(m>=1) 5^m 2^(-4(m+j+1)) = (5/11) 2^(-4(j+1)).

Summing products over nonempty J gives <=exp(1/33)-1 < 1/16.
This proves the claim under the full promise, including the
individual path bound. The argument only needs absolute convergence
of the expansions, already supplied by (2).

**Promise detail.** The total extension ensures (2) even off the
executed path. Boundedness in [0,1] alone would not give (2) for
such nodes. No promise on the raw inputs is used.

## 3. Obtaining the question polynomials

Here is a self-contained real linear construction. Take a nonzero
target vector u, a real matrix A with columns enabled by single
formal literals or constants, and the coordinate projection P to
enabled columns. Require, on every formal assignment, either

    yes: Aw=u, Pw=w, ||w||^2<=a,
    no:  <v,u>=1, P A^T v=0, ||A^T v||^2<=b,

for a>0, b>=0. These cases are disjoint by pairing. Put

    B=[u/sqrt(a) | A],       H=projection to ker B,
    R=diag(1,P),             U=(2R-I)(2H-I),
    T=ceil(4 sqrt(1+ab)),    p=||sum_(i=0..T-1) U^i e_0 / T||^2.

The matrices U are real orthogonal, so 0<=p<=1. Entries of U and
its transpose have degree <=1. In the squared norm each cross term
reduces to a matrix entry of U^(i-j), using transpose for negative
powers, so the degree is <=T-1. On yes, (1,-w/sqrt(a)) is fixed
by both reflections and has squared norm <=2. The average has inner
product one with this vector, whence p>=1/2. On no, put
z=sqrt(a) B^T v. Then Hz=0, Rz=e_0, ||z||^2<=1+ab. Consequently
Uz=z-2e_0 and the sum telescopes to (z-U^T z)/2, where the exponent
here denotes T iterations. Thus p<=(1+ab)/T^2<=1/16.
Use 1-(1-p)^2 as the question polynomial; it has error <=1/4
and q=2T suffices. No numerical evaluation of projections is needed.

For example, take any undirected multigraph of guarded edges with
terminals s,t. Give each edge e resistance r_e>0, put its column
equal to an oriented incidence difference divided by sqrt(r_e), and
take u=e_s-e_t. A yes path of resistance <=a gives w by sending unit
flow along the path. On no use the indicator v of an s-side with no
enabled crossing edge and sum of 1/r_e over all crossing edges <=b.
This applies beyond trees of subformulas. It is an undirected
construction, not a conversion of arbitrary directed reachability.

For a Boolean formula and also for its complement build networks
with both bounds <=Q. A literal has Q=1. Fold away constants and
move negations by switching the requested output. For AND let
Q=sqrt(Q_1^2+Q_2^2). Put the two yes networks in series scaling
their resistances by Q_i/Q. A yes path costs at most Q and one
false child supplies a cut costing at most Q. For OR use parallel
networks, scaling by Q/Q_i. A true child now supplies the path;
the false cuts together cost at most Q. Compute complements by
De Morgan. For XOR or XNOR take Q=Q_1+Q_2: put in parallel the
two series alternatives for the two satisfying input pairs, using
disjoint child copies with no rescaling. On rejection exactly one
literal in each alternative fails and these failures concern
different children, so the cuts together cost at most Q. A true
alternative has the required path. Networks share only their
designated terminals under these operations. This covers any
binary truth table by complementing inputs or output, including
unary and constant degeneracies after simplification.

Thus q<=14Q for Q>=1. In particular Q=sqrt(L) without XOR.
Repeated leaves can be the *same* formal variable, even negated
in different places. Large networks above are existence arguments
only. They are never printed or enumerated by the compiler.

## 4. From a reduced description to a common word

Use the [cylinder result](../review-q9-q11/cylinders.md), Sections
1-5, condition 2, and [Q32](../fixed-subcubes.md), Section 1. These
are internal proved inputs, including the same-wire combinatorics
of P7 used there (uncommitted campaign/xio-pairing-free-20261219,
base 1172f72); no private publisher is invoked. For fixed k>=1
and rational 0<delta<=1 put

    gamma=delta/(k 2^(k+24)),    g=floor(gamma n),    d=416D,
    M(m,d)=sum_(i=0..min(d,m)) binom(m,i).

Let m bound the number of distinct signal functions on a **single**
path. For every path require each parity sign of <=d of those signals
to be a linear combination of products of k signs, each factor
omitting >=delta n raw inputs. Let A0>=1 bound its absolute coefficient
mass. Neither the combinations nor a choice of witnesses need be
found. A sufficient condition is

    4 A0 sqrt(2^D M(m,d)) <= 2^g.                                 (4)

More precisely replace 2^D M(m,d) by the size of the **union** of
the families of subsets of <=d signals on one path. For a common
alphabet of m signals this drops the 2^D entirely. The criterion
works as well with <=N 2^(-8g) genuine input exceptions per scalar
bit on which the witness tree gives the wrong sign.

Indeed take one formal variable per distinct signal function anywhere
in the tree. Duplicate occurrences may use this same variable because
each node has a total extension; no independence among actual signals
is assumed. Replace each formal bit by (1-sign)/2 and multilinearize.
Combine equal monomials across paths. No new monomial support is
created: each remaining subset occurred on some one path. Thus the
support has size <=2^D M(m,d) by the path count. On the formal uniform
cube the products of distinct signs are orthonormal by independence
and zero means. Since the *whole sum* is bounded by 17/16 there, its
coefficient square sum is <=(17/16)^2. Cauchy-Schwarz bounds the
absolute sum by (17/16) times the square root of the support size.
Substitute the signals and expand their parities. Multiplying by two
gives signed margin >=2(1-1/16)>1 on all correct points and mass at
most the left side of (4).

This is the promised depth reduction: the witnesses are now one real
threshold over products of a constant number of smaller tables. The
compiler sees only the true endpoint. In the cited cylinder proof a
common live set of floor(n/3) bits per direction is selected by trying
all sets. On the good restrictions it replaces unknown products by
votes via disjoint omitted blocks and anchored table evaluations;
capped reweighting, majority and point corrections are deterministic.
The proved price *including physical copies* and bad-coset lookups
is poly(n) 2^(n-g) per direction. The search over output masks and
selection of a minimum-cost basis, with fixed ties, is table-only.
This gives (32.1) with eta=gamma. Q32 supplies exact routing, padding
and verification. Neither the formal cube of m bits nor a real
coefficient list must be generated in poly(N,s) time.

For the first two applications any parity of degree-K binary signals
is still degree <=K over F2. Partition the n coordinates into K+1
nearly equal blocks. Assign each binary monomial to a block it avoids,
including constants. The sign of the sum is a product of K+1 signs
omitting their respective blocks: A0=1, k=K+1, delta=1/(2k).
If m is polynomial, log2 M(m,d)<=d log2(m+1). For m<=C n with
C>=1, d<=C n/2, one has log2 M(m,d)<=d log2(e ceil(C n)/d)
by the binomial bound applied after padding. This is o(n) at d=o(n).
Explicitly one may choose D<=c0 n for any sufficiently small c0>0
with 416 c0<C/2 and

    c0/2 + 208 c0 log2(2 e C/(416 c0)) < gamma.

For a single De Morgan formula take c=(c0/14)^2 in Section 1.

For the last application, d selected signals together cost at most
db<=C' n raw positions with multiplicity for a fixed C'. Group
consecutively until reaching n/4 total charge, then start again.
Each group uses at most n/2 inputs eventually as b<=n/4, so
A0=1, delta=1/2, k=ceil(4C')+1 suffice (pad by constants).
Products of both kinds of parities can use the combined factor
count and smaller omission. Empty selections have sign one.

One can also take b to count leaves of full binary-basis formulas,
without requiring b=o(n), if db<=C' n. A selected parity is itself
a formula of <=C' n occurrences after joining with XORs. The formula
cut in the cylinder note, Section 6, gives k=ceil(4C')+2,
delta=1/2, A0=2^ceil(4C'). This recovers the earlier arbitrary
linear-size formula case by taking a single signal and the exact
literal query. A constant can always be used directly.

## 5. Scope for actual words

Every given NCT source supplies a Boolean DAG: keep each state wire
affine in the raw bits and earlier recorded products. For a Toffoli
record the product of its two current control forms and XOR that
answer into its target. Reverse the word for the other orientation.
This representation charges a product only once regardless of later
fan-out. After conditioning on prior answers its controls are affine
in raw inputs. Include one final affine query for the requested
output mask. Thus the individual-product tree is legitimate here;
it does **not** by itself meet (4) for arbitrary length. A larger
region can instead be evaluated as one question using Section 3,
with no charge for internal values not needed beyond that region.
For example, earlier recorded products may select every polarity and
every affine leaf of every subsequent formula. The selected formulas
must obey the path cost but their selectors need not be simple.

The improvement over counting raw occurrences is quantitative, not a
separation from all alternative witnesses in the earlier results.
Conversely a long XOR chain has linear rather than square-root Q by
the formula rule; for a raw affine chain use a single affine signal.
Repeating a costly nonlinear answer arbitrarily later is free, but
exposing many *different* such answers is not. The first open step
for this approach is an unconditional decomposition of arbitrary
polynomial NCT endpoints, in both directions, with the path and parity
budgets of (4), or another reduction supplying the same margin and
mass. This note does not prove that step. No finite or security tests.
