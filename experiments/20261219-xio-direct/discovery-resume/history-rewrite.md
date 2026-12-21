# Shrink a word diagram by certified rewrites, not power fitting

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](history-rewrite-checkpoint.md), [price](
signed-powers.md), [previous projection](description-projection.md),
[Q148](../witness-envelope.md). **Unconditional polynomial
search and explicit stopping alternative. No general success
bound yet.** Nothing here uses a private intermediate bit.

The object being stored need not approximate **any** power
of the score, not even on failed words. On a genuine history
we may move a partial computation to the opposite end of the
timeline or around an interval. A combination of these moves
may fit in the original diagram even when the individual
terms do not. Find the best such combination by linear algebra
on all words at once. Allow both positive and negative values
of the stored function.

## 1. Target and scale

Use the [December B](../plan.md) model with N=2^n, fixed
polynomial source bound s, T=max(1,s(n)) integer slots, l
positive NOT/CNOT/Toffoli choices including the internal blank,
distinct wires, sorted controls. Here l counts all choices:

    l=1+n+n(n-1)+n binom(n-1,2),    B=T ceil(log2 l).

Write w in execution order; function products act rightmost
first. Its endpoint matrix Q_w uses input rows and output
columns. The public data are the endpoint P and parameters,
not any preferred spelling. A genuine w has Q_w=P. There
is at least one, including when the source needs blanks.
Use unnormalized counting norms on all l^T words.

Take the single pool of signed powers Section 1 with
K=2^floor((1-3 eta)n/2), fixed rational 0<eta<=1/32.
For a round with b>0 take the normalized price matrix C,
mu its positive mass on P and the negative weights on wrong
edges of total magnitude nu=1-mu. Thus mu>1/(256r+1),
r the first power of two >=n+1. Define

    z(w)=sum_x C_(x,Q_w(x)) / mu,         theta=2/K.

Seek any actual word with |z|>=theta. In particular z=1
at every genuine word. At b<=0 the empty move still works.
At sufficiently large n, theta<=1/4. The per-round sign,
weight K and bounded update in signed powers are unchanged.

## 2. Sparse measurements with the wrong prices included

For a public input x put

    d_x=C_(x,P(x)) + max_(y!=P(x)) |C_xy|,       D0=sum_x d_x.

Then mu<=D0<=1 and pointwise on **every** word

    mu(1-z(w)) <= sum_x d_x [Q_w(x)!=P(x)].                  (R1)

The maximum, not the sum over wrong answers, suffices on
each input. Merely sampling proportionally to the positive
price need not account for a large negative price paid
elsewhere. Thus every word below threshold on the positive
side, z<theta, misses at least mu/2 under d/D0.

One can now work with a list of only

    m = ceil(128 (B+n^2+1)/mu)

public records x,P(x) with repetitions. Use independent
samples of the distribution d/D0 rounded by flooring its
cumulative endpoints to multiples of 2^(-3n), last endpoint
one. The TV loss is <=N 2^(-3n), eventually <mu/4.
Except with probability 2^(-n^2) the empirical miss
fraction e(w) has the following simultaneous property:

    z(w)<theta    implies    e(w)>=mu/8.                     (R2)

Indeed the mean miss on such a word is at least mu/4.
For X the number of sampled misses,
E 2^(-X)<=(1-mu/8)^m, so
Pr[X<m mu/8]<=exp(-(1-ln 2)m mu/8).
Union over at most 2^B words. The list is polynomial
even in n for each fixed source bound. It can be reused
through arbitrary data-dependent rewrites of this round.

This yields a time-ordered history task with no reference
to the sign of a negative label in the actual constraints.
One does **not** need to recover a consistent spelling:
fewer than m mu/8 missed records suffice. The algorithm
always checks the real price; (R2) is not used as an
all-tape guarantee. The deterministic full-record version
uses the d/D0 weighted miss in place of e everywhere.

## 3. Linear certificates of a legal rewrite

Use a rational matrix product on the T letters for the
current scalar A, bond dimensions <=D, where D is a
chosen polynomial in N,s. Start with A=1. Auxiliary
programs only used for certificates may have larger
fixed polynomial widths. All spaces below are given by
polynomially many explicit rational matrix products of
polynomial bit size. The following rules generate a
space I of changes vanishing at every genuine w.

* With U_t the first t gates and V_t the remaining
  gates, include the differences of the two bits
  [U_t(x)=a] and [V_t^(-1)(P(x))=a] for each sampled
  x, time t and n-bit a. This includes the actual
  miss indicators up to a sign. Compare full states,
  not just the final sign. Propagate the backward
  indicator in chronological order by testing that
  V_t sends a to P(x).
* For any interval with product G and outside prefix
  U and suffix V, include any entry of

      G - U^tr P V^tr                                         (R3)

  in row-matrix convention. Indeed U G V=P on genuine
  words. This also applies to a single gate. For the
  (a,b) entry of the second term sum over x the
  product [U(x)=a][V(b)=P(x)]. Computing one trajectory
  per side and retaining x uses polynomial width.
  This optional rule uses the full table. For a
  sampled-only rule multiply the (a,b) entry of G
  by [U(x)=a] and subtract
  [U(x)=a][V(b)=P(x)] for sampled x. These two terms
  are equal on a history satisfying that one record.
* Multiply each difference by any selected function
  h(w) of the letters. Always use A and the constant.
  One concrete larger menu uses the entire site bases
  below, and any one event on an arbitrary contiguous
  trajectory of one record. Also allow a product
  with **one event per disjoint time block**, at any
  prescribed polynomial list of block/endpoint choices:
  the automaton finishes a block before starting the
  next. This last option requires no synchronized
  trajectory count proportional to the number of blocks.
  Enlarge by further bounded public lists if desired.

Write S for a proposed **storage space**. For a block
of consecutive slots with l^(block length)<=poly(N,s),
fix all current tensors outside the block. The variables
inside are a separate matrix from the incoming bond to
the outgoing bond for each assignment of the block.
The elementary matrix choices give a basis list for S.
Its elements are actual functions on whole words:

    prefix-coordinate * [given block] * suffix-coordinate.

S contains A, even for an end block. Linear dependencies
are harmless. A one-letter update preserves the entire
width profile. For longer blocks one can permanently
group letters into superletters with product alphabet
of polynomial size. Use this same grouping throughout
the attempt, so the bond caps do not grow upon repeated
updates. Alternatively charge all internal ranks in a
longer block after factoring it, and reject a proposed
replacement that exceeds the cap. A fixed grouping can
be chosen before an attempt. Including the first and
last slots as neighbors via the cyclic closure (R3)
does not make the stored object a cyclic tensor.

**Spare directions matter.** Keeping only the minimal
current diagram can make S needlessly small. At a block
one may append any prefix and suffix channels within
the reserved bond caps, with zero incident block
coefficients. The current function is unchanged.
For instance keep the old prefix space and a direct
sum copy multiplied by all forward indicators from
one sample, analogously on the suffix with backward
indicators. Compute these by tensor products, charging
their actual widths. Use a proposed augmentation
only when it fits. Try polynomially many separately
augmented S's; they need not all fit together. An
initial augmentation can fit A e or A z exactly at
polynomial width. Repeating this naive augmentation
indefinitely is **not** justified.

## 4. A bounded search without a rank estimate for powers

Take rational 0<gamma<=1/4, inverse polynomial in N,s,

    J=ceil(4(B+2)/gamma),       delta=1/(16J).

Use the following steps for at most J iterations. Check all
the same conditions again after any earlier stop if needed.
Take I common to all tried storage spaces by including the
union of their menus. In particular include

    A(1-z) in I,               A e in I.

The former uses the full table and the linear identity
mu(1-z)=sum_x (C_(x,P(x))-C_(x,Q_w(x))). Each summand is
a linear combination of terminal record differences. The
latter uses just the sample. With a sparse-only I omit
the former; the strong angle estimate below uses the former.

**Exit.** Write M=sum_w A(w)^2. Check

    sum_w A(w)^2 z(w)^2 >= theta^2 M.                         (R4)

If so, condition on each letter maximizing the ratio of
the two restricted sums, ignoring zero denominators.
The parent ratio is a convex combination. This extracts
a word of the required absolute price, without rejection
sampling even when the contributing paths are rare.
Also minimize sum A^2 e/M by conditioning on each letter;
try the resulting word and check its actual price. Under
(R2) a failed exit implies E_(A^2/M) e >=mu/8. With
the deterministic distribution d/D0 the bound is mu/2.
In particular subtracting A e **without** a storage
constraint gives squared mass <=(1-mu/8) M on the
simultaneous event, since (1-e)^2<=1-e. This is a
sparse history filter. The full A(1-z) subtraction
gives squared mass <theta^2 M unconditionally on a miss.
The issue is how much of either move can be stored.

**Rewrite.** For every proposed S, first consider subtracting
the projection of A onto S intersect I. This preserves
the value at every genuine w and keeps the new function
in S. In fact one can do more. Pick any polynomial
collection of additional rational functions H_j with

    sum_j H_j(w)^2 <= 1      at every genuine w.               (R5)

For example, one can take the indicators of all states
of a sampled record at one time. These give disjoint
coordinates even on false words. More generally use
several such banks scaled by their number; the lists
can include events on both directions. A bank may
use a different function equal to an indicator on true
histories by (R3). The empty menu is legitimate. In
this norm a bounded table of residuals does not have
to pay for **every** failed path that shares a state.

Solve the following single least-squares problem:

    R(S)=min  ||A-g||^2/M
              + (||alpha||^2 + ||g-i-sum_j alpha_j H_j||^2)
                / delta^2,                                   (R6)
             g in S, i in I, alpha real.

All function norms are still unnormalized. A zero move
gives R(S)<=1. With alpha=0 and g=i, this includes
the exact intersection update. It can also use a
combination of corrections with a small leftover on
the certified indicator scale. Take the smallest R(S)
in the tried menu. If <=1-gamma replace A by A-g,
then round as below. Otherwise stop with the current
data. Every candidate before rounding is an actual
matrix product of the stated width. In particular
there is no step where the sum of changes from
**different** S's is silently treated as having the
old width.

For a selected update and every genuine w, (R5)-(R6)
imply |g(w)|<=2 delta by Cauchy-Schwarz, since i(w)=0
and an individual absolute value is bounded by the
unnormalized Euclidean norm. Meanwhile the new norm
is <=sqrt(1-gamma) times the old one. Round with
absolute norm error <=delta per step. Hence after
j<=J updates every genuine entry is >=1-3j delta,
in particular M stays positive, whereas

    ||A_j|| <= exp(-gamma j/2) 2^(B/2) + j delta.              (R7)

At j=J these are inconsistent. There is a genuine
entry by the polynomial source promise; it need not
be known, and no new one is chosen during the proof.
Thus there is an exit or an explicit failed optimization
in bounded time, with **no** event needed for (R7).

## 5. What a failed optimization says

In the full version, for **every** tried S set

    E=S intersect I,    U=A-projection_E A.

Then

    ||projection_E A||^2 < gamma M,
    ||U||^2 > (1-gamma) M,
    dist(U,I) < theta ||U||/sqrt(1-gamma).                    (R8)

The first follows by testing the exact projection in
(R6); the second follows by orthogonality. For the
third, translate by projection_E A and use A(1-z)
and the miss of (R4). Thus even after removing the
entire exact intersection there is a specific remaining
storage direction making a very small angle with the
correction space. This refers to the current measured
spaces and says nothing about a necessary rank of
the original endpoint.

There is a second, absolute test. For a direction g
in S write d(g)^2 for the minimum numerator of the
second term of (R6) over i and alpha. Testing every
multiple of that direction gives

    <A,g>^2 < gamma M (||g||^2 + M d(g)^2/delta^2)             (R9)

for g!=0 by minimizing the scalar quadratic. For g=A
this yields

    delta^2 (1-gamma)/gamma < d(A)^2 <= ||A z||^2
                                     < theta^2 M.

Consequently the attempted search cannot fail at
mass M<=delta^2 (1-gamma)/(gamma theta^2), even if
the exact angle is arbitrarily poor. This follows
by taking an actual fitted *multiple* of A, not by
rounding the relative error of A z to zero. This
bound by itself need not reach the initial mass
l^T. For the sparse-only version replace the RHS
||A z||^2 by ||A(1-e)||^2 and use Section 4's weaker
bound on the simultaneous event. No implication
from an empirical sample to a deterministic
intersection identity is required: that identity
always uses necessary conditions on genuine paths.

## 6. Recycle the record constraints through other records

There is a stronger way to generate I without taking
the product automaton of the m sampled trajectories.
This step actually **changes which identities can be
used at a fixed storage width**, before fitting (R6).
It also gives another way of selecting actual paths.

Fix a finite-dimensional dictionary F of functions on
whole words. Include 1, every proposed S, the explicit
correction lists from Section 3, A z in the full
variant, and any desired additional products of a
fixed number of the given matrix products. Include
A Q_w(x,y) for every x,y in the full variant and
A(Q_w(x,y)-P(x,y)) among its initial corrections.
Use a basis, with evaluations
denoted by the column f(w). All tests below use the
same coordinates, including when a block or trajectory
is moved to a different cut. Let I_0 be the correction
space already obtained, inside F. Maintain a space
E of columns containing f(w) for every genuine word,
initially the annihilator of I_0 in these coordinates.
The annihilator here pairs coefficient rows with
evaluation columns; it is **not** an orthogonal
complement in the counting inner product on words.

Choose a polynomial list of devices, each checking
necessary conditions on a genuine history. A basic
device for x starts at x, applies the letters in
order, ends at P(x), and has at most N live states per
layer. A device can also check a fixed number of
records simultaneously, splice inside/outside passes,
or run a sequence of checks by rereading the same
letters. In the last case one must not count full
accepting paths by treating reread letters as fresh.
Use arbitrary acyclic layered deterministic devices
of polynomial size. For an edge a in a device give
a necessary event B_a(w) with polynomial matrix-product
implementation on the **original** letters. For
example if the edge uses letter j at time t with
state u on the x pass, use

    [w_t=j] [U_(t-1)(x)=u] [V_t(j(u))=P(x)].

This tests the whole record, including the suffix.
It is a valid necessary event for a true word using
that edge, even in a longer multi-pass device.
One can add tests for a fixed number of other records.
For more general devices even the letter test alone
is necessary. Compute

    D_a = span { f(w): B_a(w)=1 }

exactly as the column space of sum_w B_a(w) f(w) f(w)^tr.
The equality follows from the real square identity
for its kernel. The matrix is computable by contractions
of the explicit functions, with no search over
consistent histories.

Perform both of the following reductions to stability.

1. For each device put a vector v_a in D_a intersect E
   on each edge. Impose conservation of **vectors** at
   every internal state, source outflow q and accepting
   inflow q. First delete all edges outside source-to-
   acceptance paths. Such edges never occur on true
   words; zero total at a rejecting terminal alone
   would allow cancellation of signed flows there.
   For every slot-letter test shared by several passes
   impose equality of its total vector across all such
   passes and devices reading that slot. For this last
   constraint a pass must inspect that slot exactly once
   on each path. The stronger equation below is available
   whenever the following functions are in F:

       sum_(a using that letter on the pass) v_a(g)
                      = q(g [that letter]),       g in F.

   Here q(g) means evaluation of g's coefficient row
   on q. One can impose it for every g whose product
   is in F by solving a linear system in the enlarged
   function space. Project the simultaneous solution
   space onto q in E. Replace E by that image.
2. With I the current annihilator of E, form

       I_new = F intersect span { i g: i in I, g in F }.       (R10)

   This intersection uses function equality on **all**
   words, not just equality on sampled points. Products are allowed to
   leave F and cancel each other before intersection.
   Take E to be the new annihilator. Since 1 is in F
   no old correction is lost.

For (1), any genuine word routes f(w) along its unique
path and zero elsewhere, with **the same vector** in
every device. Hence every displayed requirement holds.
By linearity they hold for the span of true evaluations.
For (2) all products vanish at genuine words. This
proves safety by induction even after cycling back to
the same device or passing through many different ones.
At stabilization take the final annihilator in F
as I for (R6). Thus, for example, a conservation
identity learned on one record may be multiplied by
a history feature on another, combined with other
products to return to the dictionary, and fed
again to every edge. Every strict reduction drops
dimension, so use at most dim(F)+1 passes.

**Bit bound for the closure.** Naively repeated
elimination in evolving rational subspaces would
need a bit-growth argument. Use the following
bounded implementation, which also makes precise
what is meant by a completed closure. Fix a
polynomial bit cap H in N,s,D above the initial
basis sizes. Use canonical reduced bases and retain
new linear consequences only when represented by
rows of bit length <=H. For example compute the
new annihilator in reduced form, keeping the old
rows as well as all new rows under the cap, and
select independent rows from that list. Implement
the two reductions in succession even when the
first produced no retained improvement. Outside
one such reduction regenerate E by elimination on
the retained rows. Intermediate arithmetic in one
reduction has polynomial bit complexity by minors
of matrices of polynomial size in the fixed data
and H. The retained system is always valid and
the dimension bound still holds. If a necessary
row was clipped, report the clipping explicitly;
the exact fixed-point description applies only to
an unclipped closure. (R6)-(R9) apply verbatim to
the retained space either way. No numerical rank
decision becomes a new identity.

**Direct exit from the closure.** Let I be the
retained space and

    Y=A-projection_I A.

When A(1-z) is included, <Y,A z>=<Y,A>=||Y||^2.
Consequently ||Y||>=theta ||A|| already implies
(R4) by Cauchy-Schwarz. More generally the same exit
can be tried with **any** g in F such that g(1-z)
belongs to I, in place of A. Find the entire subspace
of such g by linear elimination on products. On
it test for a nonzero direction with

    ||g-projection_I g||^2 >= theta^2 ||g||^2.                (R11)

Both sides are quadratic forms. Test positive
definiteness of their reversed difference on an
independent basis by symmetric elimination: a
nonpositive diagonal already supplies a direction;
otherwise pivot on a positive diagonal, recurse on
the Schur complement and back-substitute. A passing
direction yields an actual priced word by conditioning
on g^2 as in (R4). This can be much wider than D:
it is used once for extraction, not retained through
the next iteration.

**What a stall now provides.** In an unclipped closure
let g0=U in (R8), for any tried S containing A.
There is a q in E such that

    q(v)=<U,v>    for every v in S.

Indeed the functionals on S obtained by restricting E
are exactly those annihilating the intersection S
with I, by finite-dimensional duality. This q admits
the common conserved flows above, at the stable step.
It is not a probability flow. Any representation
q=sum_w a_w f(w) has

    sum_w a_w A(w) z(w) = q(A)=||U||^2,
    ||a||_2 > (1-gamma) ||A||/theta,                          (R12)

by the miss of (R4). With the full A Q_w(x,y)
identities the signed weights a_w A(w)/||U||^2
even represent P exactly. A minimum counting-norm
representation is computed by a Gram solve inside F.
If its absolute mass is small one may use the
earlier signed transfer; large counting norm by
itself does **not** establish such a price.
The flow calculation thus has a concrete residual
compatibility problem after all the local gains and
the additional exits have been tried. A conserved
vector is not by itself a successful word, since
different signed decompositions can coexist on
the same shared measurements.

### Changing the entire diagram, guided by the flows

The stable E also gives a way to **throw away** all
the current tensors. Try any new polynomial list of
matrix-product spaces S' subset F with a common
width-D layout per space, not necessarily containing
A. An example uses a fresh bank of prefix and suffix
histories on disjoint time segments meeting at one
variable site. Their endpoints can come from the
edge lists in the preceding calculation. Include
the proposed spaces in F before forming E. Solve

    m(S') = min { ||b'||^2 : b' in S', A-b' in I }.

An infeasible minimum is infinity. This is a linear
system followed by a Gram solve. It preserves all
genuine values exactly. If m(S')<=(1-gamma) M,
replace A by that b' and apply the same reset.
There is **no** need to store S+S' between rounds.
One can choose different time blockings provided
each original-letter matrix product is polynomial
width, e.g. by carrying one partially read
superletter when doing contractions.

There is an exact characterization in terms of
the shared test vectors. For q in E write ||q||_L
for the norm of the functional restricted to
the subspace L of F, with the counting inner
product there. This is the norm of its Riesz
representative, computable using the Gram matrix.
Then

    m(S') = sup_(q in E) |q(A)|^2 / ||q||_(S')^2.             (R13)

Ignore 0/0 and take a nonzero numerator over zero
as infinity, empty supremum zero. If infeasible,
a separating linear equation of the system has
precisely the infinite form. If feasible, every
ratio is bounded by the squared norm of any
feasible b'. The minimum-norm b' is orthogonal
to S' intersect I, so the functional <b',.> on
S' extends to a q annihilating I by the same
duality as in (R12). It attains equality when
b' is nonzero.

In particular there is a sufficient directional
test independent of rank. It suffices that on
one proposed space, for every q in E,

    ||q||_(S') >= 2 theta ||q||_F.

Indeed q(A)=q(A z) and the failed (R4) gives
|q(A)|<=theta sqrt(M) ||q||_F, so this gives
m(S')<=M/4. The actual test (R13) only asks for
the lower bound |q(A)|/sqrt((1-gamma) M), not
relative accuracy on every irrelevant direction.
If the test fails, obtain an explicit losing q
by the proof of (R13). It has

    ||q||_(S') < theta ||q||_F / sqrt(1-gamma).

On an unclipped closure this same q extends to
the conserved vectors on **every** device. One
can now enlarge the proposed layout adaptively:
for each spare-bank option contained in F measure
the restricted norm on the enlarged space and
choose its largest increase, then resolve (R13).
Try this within a public polynomial cap and the
actual stored width, retaining E unchanged. This
uses the measured missing direction rather than
fitting the largest entries of A z. A different
direction can become limiting after the addition;
there is no asserted uniform rate for this search.

## 7. Exact implementation and resetting precision

Every matrix-product inner product contracts pairs of
transition matrices over the same letter. A fixed number
of simultaneous products, polynomial direct sums, pins,
empirical misses and all the displayed Gram systems
therefore take poly(N,s,D,H) time for fixed polynomial
menu bounds. Use the same alphabet within each grouping
by enumerating each group locally. Compute function
intersections by the kernel of the joint Gram matrix
of the two spanning lists, with a minus sign on the
second list. Compute (R6) by ordinary least squares in
the direct sum of its three Euclidean spaces using
weights 1/M and 1/delta^2, so no square roots need
be represented. Remove dependent columns by taking
an independent subset. Rational elimination gives
a minimizer. A Gram solve and any one adjacent site
replacement have polynomial bit size given bounded
bits at the start of the round; do not iterate such
a bound recursively without rounding.

Here is a reset after an update, including diagrams
with canceling entries of very different sizes. Write
F0=A-g and let t0<=T be the number of sites. At
each proper cut consider the columns of the original
partial product from the left, functions of prefixes.
Take independent columns in fixed order by their
Gram matrix, subtracting from each the projection
onto the span of earlier selected **original** columns.
Scale these orthogonal columns by powers of two to
norms in [1,2). All operations are rational, computed
from the original matrices at this update. Do this
independently at every cut. A zero prefix span makes
the whole function zero; it cannot occur for the
accepted update by the witness bound. Start with
the scalar 1 at the empty prefix and end with the
one column F0.

At letter a, the new columns restricted to that last
letter lie in the preceding column span, since the
original partial products have that property. Compute
their coefficients by inner products divided by the
preceding squared norms. The resulting matrices
realize F0 exactly, with no width increase. Their
Euclidean operator norms are <=2 except at the last
site where the bound is ||F0||: restriction does
not increase norm, and taking coefficients on
orthogonal columns of norms >=1 has norm <=1.
All Gram operations on prefixes can use the
original site matrices before any rescaling.
This avoids a chain of inversions on rounded factors.

Round each entry of the new matrices down on a grid
of step 2^(-p). Choose p large enough that

    D 2^(-p) <= 1,
    2^B T D 2^(-p) 3^T (2^B+4) <= delta.

This needs O(B+T+log(T D/delta+2)) bits. Each
matrix perturbation has norm <=D 2^(-p).
Using ||F0||<=2^(B/2)+1 from the preceding bounds,
telescope the product at a fixed word, with norms
<=3 except at the last site. Multiplying by the
square root of the word count, at most 2^B,
gives the claimed absolute error <=delta in
counting norm. This is a grid reset, not a rank
approximation. One site, zero entries and redundant
channels are allowed. The integer parts are bounded
by the same operator norms. Thus every new round
starts with a fresh polynomial bit bound.

## 8. Scope and first gap

One can run the exact full-price exits and the
unweighted sparse-history proposal in the same round.
After a missed sample guarantee, an empirically good
word is never used without checking the actual price.
On the simultaneous event the sampled history itself
supplies a correction A e with inverse-polynomial
gain before the storage constraint. At the opposite
boundary, if all words are good the first extraction
already works. With I={0} one must not assert the
strong angle bound: it needs A(1-z) in I. With
S the whole function space, subtracting A(1-z)
would always fit; this space is not provided to
the algorithm. These cases distinguish the
functional calculation from a universal storage
guarantee.

As in signed powers, on successful rounds use the
actual priced positive word and sign only. No
amplitude, stored history or coefficient occurs in
the printed answer. All ties and all probabilities
are table-only. With the new rule as an additional
search, a passing run gives the same single-pool
inequalities as before; [pooled transport](
pooled-transport.md) and its cited implementation
give the same eventual length 2^floor((1-eta/400)n),
same n wires. Use verification and exact padded
fallback on every tape, with the original finite
conventions. A deterministic always-passing table
search would give zero complete-output gap; with
negligible table-only failure the same coupling
gives negligible gap in N for nonuniform poly(N)
tests and polynomially many fresh calls, with both
equivalent spellings supplied even at unequal lengths.
No such failure bound follows just from (R2).

**First gap.** Give a polynomial storage/menu rule
ensuring a priced extraction or R(S)<=1-gamma
on each reached amplitude, or use the common
evaluation flows of a stall to obtain another
direction. In particular (R8) only puts a vector
near I. Moving it into S intersect I, or certifying
the much smaller absolute error in (R6), remains
unproved. There is no assumption of a small power
diagram in this search and no solution yet of
unrestricted comparison B.
