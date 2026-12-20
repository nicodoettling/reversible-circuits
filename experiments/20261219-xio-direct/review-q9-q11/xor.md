# Q48-Q49: audit and an iterated constant-gap version

20 December 2026. **Keep the conditional reductions.** [Checkpoint](
xor-checkpoint.md). [December comparison B](../plan.md), N=2^n,
rightmost first, via SC in [the array note](../binary-route/array.md).
The only generator comparison used here is the ordinary local Boolean
one of [Q9 Section 2](../common-affine.md). No new assumption, test or
assessment of any premise. The array and outer inputs remain separate.

**Extension proved below.** One can ask for sufficiently small **fixed**
positive computational gap and **fixed** positive per-address error
at the same power saving on a different explicit family of local
generators. Even its extra public coefficients can be independent
uniform field columns in the joint comparison, rather than arbitrary
fixed strings. The family has bounded binary degree, polylog(n) local
input count and k poly(n) seed length. No algorithm satisfying this
bottom publication task is claimed.

## 1. Audit

* [Q48](../xor-translation.md) Sections 2-3: the Boolean cube identity
  uses d<m and the low-degree expression *after* replacing raw coins
  by the specified local-generator bits. Each nonconstant monomial
  in the party index sums to zero over nonzero points. The constant
  survives since P is odd. The incidence argument only needs a
  connected graph; the dimension calculation for D also checks out.
  At d=1 the cycle is already a triangle. One party's key is uniform
  even given v, but the XOR error uses a union bound, not independence.
  The repeated garblings use the same v, as is needed to vote on the
  individual records.
* Q48 Section 4: programming needs no fresh alternate seed, and the
  single-key conditional generation requires solving only for one
  of the independently sampled sharing vectors. Set both incident
  seeds from the supplied data. After changing every program to the
  marked branch, a tree's worth of internal edge substitutions would
  suffice. For all repetitions together the resulting law depends on
  the old input only through the **same** F(v), so the final change
  of R(x) costs eta once. Equation (48.5) and Section 5's exponent
  follow. A public control precomputed from W must be regenerated
  from the actual W in every hybrid.
* [Q49](../xor-amplify.md) Sections 1-3: (49.0), not raw garbling,
  is essential to the stated proof. Equal fixed F_A tables allow a
  one-repetition change. No loss exponential in PL occurs. The graph
  union bound uses D independent derangements, each with conditioning
  penalty <=3. The conditional expectation DP is bounded by
  2^O(P) poly(P) at fixed d with exact rational arithmetic (each
  partial choice has one common product denominator). After deletion
  the component argument uses P>=4l, and 2l<=t. Greedy independent
  selection uses degree at most 2D even with parallel edge instances.
  The field sum retains its constant because dt<P, not merely <=P.
* Q49 Section 4: when conditioning for the algebraic expansion,
  take W as a fixed field in the record. Average back over the keys
  before using any comparison. For small U retain **all** vertices
  outside the connected component, including those outside U, and
  the common seeds of incident edges once each. The uniform internal
  incidence image is exactly the required affine XOR fiber even given
  these data. For large U, no selected keys share an incident edge.
  Conditional on the supplied ordinary keys and the external input,
  each degree-t polynomial has t-r free coefficients; the other r
  follow by the nonzero-point Vandermonde system. The rest of the
  record generation does not inspect a selected sign. This is the
  precise reason an averaged computational comparison suffices.
* Sections 4-6: the 2^r conversion from signed averages and
  2^(|U|-r) expansions cost <=3^P in total. The suffix estimate uses
  the original conditional test on complete records, **not** tests
  selected after inspecting a key. Conditional simulation may use
  fresh tapes; include these in each estimate, or fix them by
  averaging. Totalize inconsistent prefix strings. Clipping and
  thresholding need no computable upper bound for the actual gap.
  Formula (49.4), uniform negligible-in-N claim and cost check out.
  Jointly sample the next level's public columns once across rows
  per parent invocation, including them in the challenged record.
  In a change of row, other rows are regenerated with those columns,
  not via a gap conditional on their realization.

I find no blocking issue at either stated scope. Q49's last sentence
about nonvanishing gap is correct for its **one use** of (49.4).

## 2. Iterating the equality compiler

Here is a version with explicit slack. All logarithms below are base
two. Start with G_0=H0 from Q48. A level-i generator G_i has a key,
and possibly public coefficient columns inherited from earlier levels.
The level-i publication should read

    G_i(key) + mode W                                             (1)

at its M addresses. As in Q48 the real comparison is between
independent uniform keys on opposite branches with W equal to their
generator XOR, supplying both keys and W to the test. Ordinary
utility concerns the unmarked branch with independent uniform W.

To implement (1) at level i-1, use Q49 on its exact table, with a
new level-i field and party count P_i. In particular (1) for the
previous level plays the role of F_A. Define G_i by (49.1) using
that table, the previous level's W and any inherited public columns
as parameters. For now take every such parameter fixed. At the end
we replace the last generator by an averaged version. Only the
last publisher needs to be constructed. All previous ones are the
unmarked XOR-and-majority construction of Section 3 of Q49 applied
to the supplied table input (including its mode).

**Stable degree.** Fix d>=1 bounding the binary degrees of G_0
and R. In a field lift a monomial of degree j in private bits
is a product of j field variables. Every projected bit is a sum
of products of at most j basis coordinates. Multilinearization
cannot increase degree. Each new mode contributes degree one in
private bits. Thus the same d, and D=1024 d^2, suffice throughout.
In fact every public binary coefficient column enters the table
separately as that column times one designated private bit: field
lifting the linear term followed by pi selects its constant basis
coordinate. All remaining terms are independent of these columns.

For P=2^m-1 use t,l,r exactly as in Q49. Fix

    B = 6d(2D+1),      b_* = 2^(-2B).

For all sufficiently large P, r>=P/B (use l>=P/(5d), then absorb
the floor). Therefore for any local gap <=b_*,

    3^P beta^r <= (3/4)^P .                                      (2)

Choose one sufficiently large constant P_*=2^m_*-1 so that the graph
and floor inequalities hold for all P>=P_*, and

    4 P [(3/4)^P + P (3/8)^P] <= b_*/2                            (3)

there. The graph construction is the same at every size and is
independent of parameter columns. Choose P_* also large enough for
the geometric decrease below. Take

    P_1 = 2^ceil(log(n+1))-1,   L_1=2n^2+1.

While P_(i-1)>P_* take P_i the smallest integer of the form 2^m-1
at least max(P_*,16 ceil(log(P_(i-1)+1))), and

    L_i = 16 ceil(log(4P_(i-1)))+1,             i>=2.

Stop at P_s=P_*; use the asymptotic branch P_1>P_*.
The power-of-two rounding implies P_i<=P_(i-1)/2 for large enough
P_*: if the floor P_* is active the preceding possible size is
at least 2P_*+1, otherwise use the logarithmic update. Also
L_i<=2P_i for i>=2. We have sum_i P_i=O(n), s=O(log^* n),
and P_2 tends to infinity. Finite exceptional sizes use the usual
SC convention.

**Bottom task.** At level s ask for a total Q48-format short issuer
with gap <=b_* eventually at every nonuniform poly(N) size, ordinary
unmarked error <=1/(4P_*) at every fixed address, and length
M^(1-gamma) 2^o(n) with fixed gamma>0. For the fixed-parameter
version take both bounds uniformly in those parameters. There is
no requirement to achieve these constants on smaller-depth tasks.
If the construction stops instead at s=2 with P_2 growing as
above, the same b_* suffices with ordinary error <=1/(4P_2),
of order 1/log n, and only two lifts.

**Interface at every depth.** A parent invocation samples a bank
of child columns once, indexed by repetition and vertex, shared
across I rows. Each child has its own independent descendant bank
conditional on the parameters along its ancestry. For a selected
row include that entire public subtree in the record, never the
selected private branch choice. It can be sampled given its parent
column, without the parent keys. In a programmed hybrid generate it
from the actual programmed column; in a child comparison take it
from the challenge. Other rows can then run with those same public
subtrees, their own independent sharing data and private tapes.
In particular (4) below uses gaps jointly with public banks but
not conditional on them. At the last lift of Section 3, the
coefficient-share bank is a single correlated draw across siblings
and is handled by the separate interpolation there.

**Accuracy.** If level i has error <=1/(4P_i), the ordinary
level-(i-1) bit at a fixed address has error <=exp(-L_i/8).
This is conditional on the fixed input of level i-1, but averages
the newly sampled banks. It follows by Q49's uniform one-party
marginal, the XOR union bound and majority. For i>=2 this is
<=1/(4P_(i-1)); at i=1 it suffices for Q48. No intermediate
verification or honest marked utility is used.

**Privacy.** For a given external test size and desired accuracy,
let eta bound all ordinary generator comparisons at the enlarged
sizes. Each G_i has ordinary gap <=eta by a single independent
R pad. Write b_i for the required level-i gap upper bound. Q49's
one-level calculation gives

    b_(i-1) <= L_i [2P_i eta +
          2 * 3^P_i (D P_i eta + b_i^r_i + r_i delta_i)] ,        (4)

where delta_i is the expected absolute suffix estimation error.
At i>=2 take delta_i=2^(-3P_i). Under b_i<=b_*, the non-generator
part is at most the left side of (3). The generator part is
uniformly negligible since 3^P_i=poly(N) and the enlarged sizes
below are polynomial. Induct from i=s, reserving b_*/2 for those
terms. At i=2 the same upper bound actually tends to zero because
P_2 grows. Thus b_1=o(1) at each size needed for the top level.
At i=1 take delta_1=N^(-c) as in Q49 for any fixed integer c.
Now (4) gives negligible b_0 in N. The algorithm is independent of c.
The two innermost constants may be extremely small, but neither
shrinks with n.

**Resources.** Let m_i=log(P_i+1). The successive logarithmic
updates give sum_i log(m_i+1)=O(log log(n+2)): after a sufficiently
large fixed cutoff m_(i+1)<=O(1)+log(m_i+1), so the logarithms
decrease at least geometrically above the cutoff. Thus the product
of m_i+1 is polylog(n), and sum_i log(P_i+1)=O(log n).
Key lengths satisfy K_i=m_i(K_(i-1)+1)+2Dk, so K_i<=k poly(n).
Term counts in a local multilinear expression grow by at most
m_i^d per old monomial plus the bounded pad contribution. This
gives polylog(n) actual input positions per address and uniformly
computable templates; coincident terms can be collected over F2.
The total number of leaves per Q48 publication is bounded by
product_i(P_i L_i)=poly(n), with O(log n) total bounded-fan-in
depth above them for XOR and majority. Q48 packing still gives
log length h-gamma b+o(n). All real generation is bounded poly(N).

For clarity, the nonuniform size estimate is not an iteration of
an arbitrary polynomial in the preceding size. At one descent the
conditional simulation forms a complete string for its parent
test, and calls that circuit once. All context synthesis, including
actual subpublishers below it, has one common additive poly(N)
size bound C. Threshold tests on suffix estimates can use
O(delta_i^(-2)) copies of this circuit plus summation and comparison.
For example a size recurrence

    S_i <= c0 (1+delta_i^(-2))^2 (S_(i-1)+C)

suffices, enlarging C for arithmetic and fixed advice. No circuit
for summing the signed expansion is needed. The product of these
factors is polynomial in N for each c by sum_i P_i=O(n). This
allows the same uniform bounds at every depth, including all
other rows and any fixed polynomial number of fresh calls.

## 3. Averaging the public data at the bottom

In fact all public coefficient inputs of the bottom generator can
be independent uniform field columns in its challenge, given to
the test. This also applies by itself to Q49 with just one level.
Write the last exact table being compiled as

    F_A(v) = G(v) + sum_j A_j v_(i_j),

where the A_j are the inherited binary columns and the last W
being absorbed, G has no such parameters, and the indicated input
indices are fixed. There are s such columns in the iteration.
Use the last field, P=P_s, t=t_s, and independently per repetition,
column j and address draw a field polynomial Q_j of degree at most

    h0 = P-1-t

with prescribed constant A_j at that address and uniform remaining
coefficients. In this variant take d>=2 from the beginning so
h0>=t. The evaluations B_aj=Q_j(a) are public, shared over all
compiler rows at that parent invocation. The modified bottom
generator at vertex a is

    pi(G*(V_a) + sum_j B_aj (V_a)_(i_j)) + sum_e R(u_e).          (5)

The bottom task uses (5) with **independent uniform** field columns
B_j, independent uniform keys and the same W experiments as Q49.
Include B_j in the challenge. Require the bottom rates averaged
jointly over B_j, keys and coins; the publisher uses just its B_j,
not the other vertices' columns or the parent A_j. It uses fixed
public address templates and can read all the B_j at the address.

* Correctness of the XOR holds for every tape: the extra products
  have degree <=h0+t=P-1 and the desired constant. Each vertex sees
  independent uniform B_j, even given fixed parent inputs, by
  interpolation. Across repetitions sample new Q_j. This suffices
  for the one-party utility above.
* The ordinary programming cost still uses just one fresh pad,
  even conditional on the public data. For low-order terms fix
  the entire Q bank. The giant-component simulation uses only
  the equality of the total tables and the exposed data, both
  valid for that fixed bank.
* For high-order terms do **not** fix the Q bank. On the chosen
  independent vertex set T, |T|=r<=t<=h0, the B_aj are independent
  uniform columns, jointly independent of the private draws.
  The samples for the parity lemma are precisely the averaged
  records including these columns. Given them, sample the rest of
  each Q_j by fixing the prescribed constant and evaluations on T,
  choosing coefficients above degree r freely and solving for
  degrees 1 through r. Do this separately from the same interpolation
  for the private shares. No sign is needed. The full public bank
  and every other row can now be generated for the test. Hence
  (4) is unchanged, and the resulting parent comparison is again
  uniform for every fixed A.

Thus the reduction need not demand worst-case public auxiliary
columns at its last step. This changes their **type** to field
columns and places them inside pi; merely averaging a binary A
in the unmodified Q49 would not establish this conclusion.

**Verdict.** Q48 and the revised Q49 check out. The extension
reduces the two rates to positive constants for the explicit
nested family (5), with all s public field columns averaged.
The first missing lemma remains a short issuer meeting these
two joint-law requirements. No conclusion for the full sampler
without that construction and the separate downstream inputs.
