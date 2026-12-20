# Pooled slices: cross-check and a half-density scalar reduction

2026-12-20. **Keep, partial.** Independent author check of
[pooled-slices](../review-q9-q11/pooled-slices.md) (PS), Sections
1-6, under [December B](../plan.md). The target is exact positive
NCT words on the original wires with a fixed public length and a
comparison on complete words for equal endpoints. This is not a
uniform bridge. Rightmost acts first.

**New implication, proved below.** In PS Section 6 it suffices to
have the required generator on **half** of the uniform affine
injections at each required pool size, instead of all but a fraction
2^(-delta h). There is no common good set across pool sizes. The
same argument gives a scalar theorem with no routing. The compiler
can tolerate a positive fraction of unusable derivative directions
inside a slice. It uses three extra differences in the reconstruction,
not any promise on the missing directions. The approximation
algorithm itself remains open.

## 1. Check of the original argument

I find no blocking error in PS. I used [Q2](../local-graphs.md)
Section 4 and the uncommitted P7, publisher/charts-v1.md, Sections
3-7, campaign/xio-pairing-free-20261219 at base 1172f728be6dc00b0588a6f7540a22a2a9962d60
in the path of the December plan. Its SHA-256 here is
cd6af26d8162975d0e833d208b7e87d3118ed1770479efd3c2d90039a7b3af77.
Only the elementary routing construction is used.

* PS Section 2: when 2t<b the displayed k is an integer before
  rounding. For each x the collision charge excludes x even if
  it is wrong. The diagonal terms of the squared bucket masses
  are sum p(x)^2 and the off-diagonal terms cost at most
  (1-sum p(x)^2)/R. Subtracting 1/R proves the claimed variance.
  Cauchy-Schwarz applies to **any** e R bad buckets after H is
  chosen. The certificate mean is at most 1/64+e+1/16. One can
  retire until no overweight point remains: comparing the active
  weight just before each retirement to V/2 until half are gone
  bounds their number by k(T+1)+1, strictly below V/2. Final
  active majority errors require at least T/2 doublings even
  with adverse ties. The final numeric inequality holds at t=64
  and its linear factor grows more slowly than 2^(t/2).
* PS Sections 3-4: the error applies to the actual parity table,
  so distinct child fibres compose to a disjoint partition of the
  original fibre. A residual-dependent call would not have this
  property. The growth ratio >=47/32 bounds the sum of removed
  bits by (32/15)t_j<4 delta h. The AND depth over translated
  operands is not proportional to the number of translations:
  the XOR rule converts true cycles to a common involution first.
  The root pin retains exactly those terms with U as their first
  r indices. In particular pinning approximate answers before
  repair is not justified; PS repairs first.
* PS Section 5: a transition has at least (m-1)/2 specified bits
  on one side, more than h, even ignoring the tag. Enumerating
  n-h constants must include tests of the other specified bits
  on that side. The opposite coordinate programs then give the
  other tests and the original input label, including when
  enumerating on the output side. Thus no duplicate candidate
  for a record survives. The bound d(tagwidth-b-1)>n+Omega(n)
  follows from d>=200/chi, b=floor(chi h/16), h=floor(n/3).
  P7's independent-difference count, dyadic variance, two reserves,
  sweep margins and final even correction have the stated arities.
  The three savings are b/2, chi h-5b and chi h-b-tagwidth,
  all larger than chi n/200 by a linear margin. At n>=4 both
  permutations in the residual are even, since every NCT letter
  is even. The five-letter identity plus repeated NOT pairs
  covers every surplus >=6.
* PS Section 6: the full potential tree argument works provided
  that a child is assigned its own future trial slots by its
  **ancestral edge indices**, including the parent round and
  trial number. No history of the previous rounds in the same
  parent is needed: the composed linear map depends on the
  selected edges only. Precomposition by the specified J preserves
  the affine injection law. Generate fresh trials using that
  parameterization, not a promise conditional on their selection.
  The error exponents 7 delta/8 and 3 delta/8 then follow by
  union and Markov. The random charts must be tested only after
  the uniform-marginal bounds are taken, as PS specifies.

## 2. New sufficient task

Take N=2^n, a fixed polynomial source length bound s(n), and put
h=floor(n/3). Fix rational 0<xi<=1/4, delta=xi/128 and
0<kappa<delta with kappa log2(e/kappa)<delta/8. Put

    r=floor(kappa h),   w=h-r,   t_0=64,
    t_(i+1)=floor(3 t_i/2),   j=min{i:t_i>=delta h},
    a_i=t_i-6.

Use the large branch. Let F be one coordinate of either semantic
endpoint table, forward or inverse. For each

    u = r + sum_{i in I} a_i,       I subset {0,...,j-1},

draw a uniform affine injection of h bits into the n-bit domain,
and sum F over its last u input bits. Suppose for at least **1/2**
of the injections, a fresh bounded poly(N,s) call from the endpoint
table and query alone has probability >=N^(-c) of returning a
program of length <=2^((1-xi)h) with at most fraction 2^(-64)
errors on this pooled table. Require this separately for each F
and u with fixed c. Use the PS whole-product convention, or its
fixed finite group test. Verify by enumeration before accepting.
No guarantee on the remaining injections. This is a sufficient
construction task, not a premise about a cryptographic experiment.

I prove an exact compiler for a random w-dimensional affine slice
of F of length <=2^(w-2r) with failure probability
2^(-r+o(h)). Failure is detectable. This is the new ingredient.
In particular there is no union bound over exponentially many
successful root directions. All changes of query below are made
on known tables and public affine spaces.

## 3. Averaging between dimensions

Here is the subspace estimate used twice below. For a function on
uniform i-dimensional linear spaces of a binary vector space, form
its average on all such spaces inside a uniform (i+b)-space.
The variance of the average is at most 2^(-b) times the original
variance. The adjoint estimate holds for averaging a function of
larger spaces over superspaces of a given smaller one.

Proof. Use uniform probability inner products. Let A_i average
from dimension i to i+1; its adjoint averages over superspaces
by double counting flags. On dimension i in ambient dimension n0,
A_i^* A_i and A_(i-1) A_(i-1)^* have respective stay probabilities

    a=1/(2^(i+1)-1),    b0=1/(2^(n0-i+1)-1).

Off the diagonal both are uniform on neighbors intersecting in
dimension i-1 by linear symmetry. For 1<=i<n0 the first operator
is therefore lambda I+(1-lambda) times the second, with
lambda=(a-b0)/(1-b0)<=a. If the preceding squared norm on centered
functions was <=c<=1, the next is <=a+(1-a)c by the Rayleigh
quotient, even when lambda is negative. At dimension zero there
is no centered part. Induction gives

    ||A_i||_centered^2 <= 1-prod_{k=1}^i (1-1/(2^(k+1)-1))
                         = 1-2^i/(2^(i+1)-1) < 1/2.

Compose and take adjoints. Only proper adjacent dimensions need
the calculation.

Affine version needed here: for a [0,1] function on affine
h0-flats of a space of dimension n0, average over the extensions
of a random affine w0-flat, w0<h0. Its variance is <=2 2^(-(h0-w0)).
Embed the flats as linear (h0+1)-spaces in one extra dimension
not contained in the hyperplane at infinity, using the section
of last coordinate one. Center on the affine law and set the
centered function to zero on spaces at infinity. Its linear-space
mean is zero. Every extension of a non-infinite space is itself
non-infinite; restriction back to such smaller spaces costs a
factor <=2 since a uniform nonzero vector already lies outside
the hyperplane with probability >=1/2. Apply the adjoint estimate.

## 4. Many usable directions on one smaller slice

Fix u. Describe a random base query by an affine h-flat U, a
u-direction D in its translation space and a parameterization
whose last u axes span D. The induced flag law is uniform. Given
U,D, let p(U,D) be the conditional fraction of parameterizations
with the success guarantee of Section 2. These probabilities are
for analysis only. Write m(D) for their average over U containing
D as directions. Since E m>=1/2, at least 3/7 of all D have
m(D)>=1/8.

Take a uniform affine w-flat B. Except with probability
O(2^(-(w-u))), at least 3/8 of its u-directions satisfy that
last condition. This follows by the linear averaging bound in
Section 3 on the direction space of B, with fixed gap 3/7-3/8.
For each fixed D, quotient the ambient space by D. The flags
D inside B inside U become ordinary affine extensions from
dimension w-u to h-u in dimension n-u. By the affine estimate,
for m(D)>=1/8 the probability over B having this direction that

    p_B(D) = E_{U containing B} p(U,D) < 1/16

is O(2^(-r)). The nested uniform choices give exactly the same
joint law whether B or D was drawn first. Thus by Markov, except
with probability O(2^(-r)) over B, at most 1/48 of its directions
are lost this way. Union over the O(h) possible u. With failure
2^(-r+o(h)), for every required u at least 17/48 of its directions
have p_B(D)>=1/16. Here w-u>r eventually. Below fix such a B.

On such a direction, an actual base attempt samples a random U
extending B and then the parameterization given U,D. Run the
generator on the last-u query and **restrict** its quotient
program to B/D by the affine injection into U/D. Verification on
U/D alone would not ensure the required error after restriction.
The following step is essential.

Put e0=2^(-64). For a parameterization having the required
probability, repeat ceil(n^2 N^ceil(c)) times and take the first
verified success **on U/D only**. Conditional on U,D and this
parameterization, its error set on success does not depend on B.
For a fixed such set, the mean error fraction on a uniform affine
(w-u)-flat B/D in U/D is at most e0, and the variance is at most
2^(-(w-u)). Indeed the images of two distinct domain points of
a uniform affine injection are uniform distinct points, so the
two indicators have nonpositive covariance. Thus by Chebyshev
the chance of error fraction above 5 e0/4 is at most
16 e0^(-2) 2^(-(w-u)). This averages over successful outputs
without division by the original small success probability. The
failure of the amplification itself is at most exp(-n^2).

Integrate this loss on the good parameterizations over the full
flag law. By Markov twice, except with probability
O(2^(-(w-u))+exp(-n^2)) over B, at most 1/192 of all D in B have
conditional loss above 1/32. This again holds simultaneously for
all required u at cost 2^(-r+o(h)). Consequently at least 67/192
of the D at each size give restricted success probability >=1/32
per random extension and parameterization. Call these directions
level-zero usable. The compiler tests the restricted errors as
well, but only after fixing the larger-table candidate.

Sampling takes bounded trials: adjoin h-w independent fair n-bit
vectors to a fixed basis for the directions of B, rejecting a rank
failure. To parameterize U with last u axes spanning D, take uniform
bases in D and in the quotient by D, independent uniform lifts
of the quotient basis and a uniform affine origin. Each basis can
be sampled in one random binary matrix trial with singularity
counted as failure. Each of the three rank conditions costs at
most a factor four, by the invertible-matrix product bound.
Conditional on success the law is the required uniform law by
equal counts. With n^2 fresh attempts the chance of exhaustion
on a usable direction is exp(-Omega(n^2)). No test of p_B or
usability is part of the algorithm.

## 5. Adaptive contraction with missing children

On B use the derivative table

    f_D(x+D) = XOR_{v in D} F(x+v).

Use fixed bases/origins for all quotients, translating query
coordinates by affine maps as needed. For u that can occur at
level i+1 define its usable directions to be the level-i usable
ones with at least 1/4 of their (u+a_i)-dimensional superspaces
in the directions of B usable at level i. In this recursion the
relevant dimensions at level i are r plus subset sums of a_k
for i<=k<j. At every such size and level the usable density
stays above 1/3. In fact given child density >=1/3, by Section 3
at most 144 2^(-a_i) of the u-directions have extension density
below 1/4. The sum of these losses is <1/192 since a_0=58
and they strictly increase by at least one per level. Start from
67/192 and use induction.

For level i use error tolerance 5 e/4, e=2^(-t_i), and perform
the PS induction on B/D, now with b=w-u, V=2^b, K=2^(t_i-6),
R=V/K. We still have 2 t_i<b by the PS sum bound. The changes
to PS are:

1. Use the larger cap parameter k=2^21 e^2 V, an integer.
   Draw a uniform a_i-dimensional kernel in B/D, not just
   the field-multiplier family. Use its quotient as the next
   map. Each pair collision probability is (K-1)/(V-1) by
   symmetry. Its inverse image is a uniform (u+a_i)-superspace
   of D. The child parity is f on that superspace, since
   summing over quotient cosets counts each original point once.
2. With the PS notation, any child raw error <=5 e/4 yields
   the certificate C_H+5e/4+sqrt((5e/4)R sum(q_H-1/R)^2).
   Its expectation under the cap is at most

       5/256 + 5e/4 + sqrt((5/4) 2^(-15)) < 1/36.

   Hence a fraction >=1-8/36 pass the 1/8 test. Intersection
   with the usable children has density at least 1/4-8/36=1/36.
   No independence of these two properties is assumed.
3. In each round use up to n^2 fresh kernel attempts. A random
   column basis attempt with rejection of rank failure gives an
   additional factor at worst four. On a passing certificate
   call the child and verify its actual errors. Take the first
   verified answer; abort the node on exhaustion. Arbitrary
   successful children suffice by the certificate. For usable
   parents, producing g at the same dimension and one usable
   child when needed succeeds by induction: conditional on
   each past the per-attempt lower bound is at least 1/288
   eventually if a usable recursive call succeeds with
   probability >=1/2. Total failure on any fixed usable node
   is exp(-Omega(n^2)) by induction and union over the
   2^O(log^2 n) recursion budget. An unusable node is always
   bounded and may still return verified success.

Use the same 8t_i doubling rounds, weights and retirement rule
as PS. The active-error and retirement estimates become

    (2^21 (8t_i+1)+2) 2^(-2 t_i) <= 2^(-floor(3 t_i/2)).

At 64 the parenthesis is <2^31, and the relative slack only
increases. This is stronger than the next allowed tolerance.
Weights have O(n) bits per node, and selection and validation
use poly(N,s) work. There are O(log h) levels and polynomial
branching per level, not a search over subspaces. Only answers
used by the final vote need be printed. As in PS, the growth
of printed length at a level is poly(n) 2^t_i. The restriction
in Section 4 costs poly(n) per instruction.

For each successful root D repair by direct equality tests on
B/D before using it further. Uniformly the exact derivative
length is bounded by

    2^((1-xi)h + 4 delta h + o(h))
        + 2^(w-r-delta h+o(h)) <= 2^(w-delta h+o(h)).             (P)

All recursive and repair programs operate on the full five
states; the bounded group relabeling, commutator and parity
rules are those checked in Section 1.

## 6. Reconstructing from a fraction of the root directions

Put s0=8r, d0=r+3. Choose an s0-dimensional space E inside
the direction space of B. For a uniform E the expected fraction
of usable r-directions in E exceeds 1/3. Thus with probability
at least 1/9 the fraction is >=1/4 (by bounding it by one on
success). No basis search is needed for this property.

Fix such an E with basis e_1,...,e_s0. Use the binary algebra of
formal translations T_v, v in E, with T_v T_w=T_(v+w). It acts
on tables on B. Write z_i=1+T_(e_i); then z_i^2=0 and the squarefree
monomials are a basis by triangular expansion in translations.
For an r-direction D with any basis v_1,...,v_r,

    P_D = sum_{v in D} T_v = product_j (1+T_(v_j)).

Acting by P_D gives exactly the lifted table f_D. Its terms have
degree at least r in z. Its degree-r part is the product of the
r linear forms given by the v_j: indeed T_v is the product of
(1+z_i) on its support. In this square-zero algebra the product
is the binary exterior product (the determinant signs coincide).

**Spanning test.** Collect the degree-d0 parts of z_I P_D for
all triples I of basis indices and sampled usable D. While the
span is proper take a nonzero annihilating functional on degree
d0. It is an alternating d0-form, since the evaluation on a
product of linear forms is multilinear and vanishes on repetition.
After contraction by a uniform independent r-tuple in E this
form remains nonzero with probability >=7/8. Indeed the radical
of a nonzero alternating j-form has codimension >=j: any j-tuple
on which it is one is independent modulo that radical, by testing
each coefficient against the other j-1 vectors. Already chosen
vectors are in the radical of the remaining form, so conditioning
the next vector to extend the basis cannot increase the failure
probability. Sum 2^(-j) over j=d0 down to 4, obtaining <1/8.
If the contraction is nonzero, some basis triple witnesses it.
This argument depends only on the space D, not its ordered basis.

Thus a uniform r-space in E has probability at least 1/8 of
being usable **and** adding an independent direction to this
span. The compiler need not know which are usable. Sample a
basis, attempt Section 5, and keep only verified exact programs
improving the rank. Gaussian elimination on public translation
coordinates checks the span. Allow n^2 attempts per needed rank
increase, rank at most binom(s0,d0), and n^2 independent attempts
at E itself. The constant probabilities of full-rank sampling
and of a usable call succeeding give exhaustion exp(-Omega(n^2))
on the B from Section 4, even after the rank union bound.
All dimensions and lists here have size poly(N); enumerating
all r-subspaces of E is **not** polynomial and is not used.

On success the translates of the kept P_D span every monomial
of degree >=d0. In detail the degree-d0 spanning representatives
are correct modulo terms of higher degree. Multiply by missing
variables to produce representatives of every higher monomial
modulo still higher terms. Starting at the top and subtracting
already obtained higher terms gives exact identities. Products
by algebra elements are sums of translations. Equivalently solve
once by the translation matrix with <=2^s0 binom(s0,d0) columns.
Each needed degree-d0 derivative of F on B thus costs at most
that many translated exact programs (P), with affine addressing
and parity overhead poly(n).

Integrate within E, leaving the other w-s0 variables as parameters.
For every subset of d0 basis indices, restore the monomials having
exactly these first d0 E indices as in PS Section 4. The derivative
is independent of the differentiated bits, by summation over
their translations. Lower E degrees have coefficient **functions**
of the other variables; compute them by the subset transform and
print each as a direct lookup. This reproduces the full F on B.
The total length is bounded by

    2^(w-delta h + 3 s0 + o(h))
      + poly(n) 2^(w-s0) sum_{j<d0} binom(s0,j) <= 2^(w-2r).

Indeed delta>80 kappa by the parameter inequalities, and the
binomial sum is at most 2^((log2(8 e)+o(1)) r)<2^(5r) eventually
(e here is Euler's number). The three extra differences are
important: density 1/4 alone was not used to span degree r.

## 7. Scalar and routing consequences

**Scalar.** The proof through Section 6 works verbatim with an
h-bit truth table as its own ambient space, h=Theta(n). The
injections in Section 2 then mean uniform *affine bijections*
and the larger flat U is unique. For a random partition into
2^r parallel w-flats (choose a uniform affine chart), the expected
failed fraction is <=2^(-r+o(h)). Use full lookups on failures.
Except with probability 2^(-r/2+o(h)), the failed fraction is
<=2^(-r/2) by Markov. Select the corresponding w-program by
testing the r other coordinates and concatenating disjoint
cases. This costs <=2^(h-r/2+o(h)), including affine rewiring.
Repeat n^2 independent batches and verify, with full-lookup failure
treatment inside each batch. On total exhaustion a direct short
source implementation is still needed for a fixed short cap:
for Q7's bounded fan-in o(n)-depth scalar inputs this is the
2^o(n) commutator program. Without such a fallback the generic
table statement is high-probability generation with a failure
flag, not an all-tape short program for arbitrary tables.

**December B.** For the original n-wire problem, take PS Section
6's independent routing charts, now w variables on the specified
side. For each stage and endpoint coordinate classify failed
w-slices by actual verification. Their expected fraction is
<=2^(-r+o(h)) using the uniform affine marginal of each slice.
Use full lookup on them and reject a batch if a fraction exceeds
2^(-r/2) anywhere among the polynomially many stage-coordinate
pairs. No tag-dependent selection of the bank is needed. The
label price is at most

    poly(n) 2^(n-w) (2^(w-2r)+2^(-r/2) 2^w)
         <= poly(n) 2^(n-chi h),       chi=kappa/4.

Conditional on invertible charts the probability of failing this
test is o(1). The simultaneous P7 discrepancy and tuple checks
cost at most 1/4+o(1) failure under the same unconditional chart
law. Two fair matrices are both invertible with probability >=1/16.
Repeat at most n^2 independent batches. The Section 1 routing
calculation applies with this smaller chi, giving eventual public
length 2^floor((1-chi/200)n) with room for padding and full
verification. Use the given source, padded, only on total failure
in the large branch. Use P7's public finite exception convention,
including the special parity cases n=0,1. Every tape is correct.

All selections, checks, including testing the full semantics of a
candidate, and repairs on successful batches depend only on public
sizes, endpoint tables and the sampled coins. Equal endpoints couple
identically up to the exhaustion event. For q0 fresh words the
statistical gap is at most q0 exp(-Omega(n^2)), negligible in N
for every polynomial q0. Work and storage, including all trial
and rank bounds, are polynomial in N and the input length for
the fixed parameters.

**Boundary and status.** At u=r the quotient is the uncontracted
root, not an unpooled bit. A zero child error set gives zero
restriction loss; a set supported on a pinned subflat explains
why Section 4 needs its averaging before fixing the restricted
output. Constant F is reconstructed by the low E-degree band
even though every nontrivial pool is zero. At degree d0 a term
appears exactly once by the first-index rule. Asymptotic branches
use r>=1, s0<=w, d0<=s0 and 2t_i<w-u throughout; the fixed
finite exceptions do not use the estimates.

**First open step:** a table-only generator achieving the
half-density base task of Section 2 for the required endpoints.
This is not inferred from short spellings. The contraction uses
the common truth at every node. In particular it does not license
an adaptive choice from a representation-specific error set in
the batch construction of [batch.md](batch.md).

## 8. Separate alternative: one prescribed weighted query

This trades away the typical-injection feature of Section 2 for
much weaker prediction. It is not a step in the half-density
proof. The observation is that even the **unweighted** endpoint
pool of PS can implement the weighted parity code of
[Q7](../weak-prediction.md) Sections 2-4 by passing to an auxiliary
semantic endpoint. One need only predict on one prescribed
injection per such endpoint. This requires the base routine at
the enlarged public sizes and a polynomial NCT bound covering
the auxiliary family, not just at the original s(n).

Take an arbitrary h-bit affine slice of the original endpoint
coordinate in either direction, h=floor(n/3), and call it f.
Put

    d=floor(1/kappa)-3,    k=ceil(h/d),    h0=d k,
    h'=ceil(k/kappa),     n'=3h'.

Thus floor(kappa h')=k, h0>=h, h0-h<d, and
3k<=h'-h0<=4k+1. Pad f to h0 by ignoring excess address bits.
In Q7's notation K has 2^k elements, binary block addresses
are (a,b) in K times K^(d-1), and the ordered block of values is

    f((0,b)+u(1,a,...,a^(d-1)))      for u in K.

Use the Q7 grid interpolation and binary character code, with
its parameters v=ceil(n^(1/6)), l=ceil(n^(1/12)), t=ceil(k/v),
field bit length j=v+12l+10ceil(log2(n+2))+40. For an evaluation
point z in the t-fold product field and character index y, let
W(u,z,y) be the character inner product with the binary
coordinates of the tensor Lagrange basis weight of grid point u
at z. The k bits of u are padded by zeroes to vt bits. Hence
the code bit at (a,b,z,y) is exactly

    XOR_u  W(u,z,y) f((0,b)+u(1,a,...,a^(d-1))).                   (P2)

The code address uses H=h0+j(t+1)=h0+k+o(n) bits. Since
H+k<=h', use the unused query variables as ignored padding.

**Realizing the auxiliary endpoint.** Use an n'-wire permutation
with one prescribed affine h'-slice carrying a,b,z,y,padding,u,
with u last, and the rest initialized to zero on that slice.
On the slice do the following by reversible gates:

1. Compute W into one bit. In a field of j-bit elements take
   the grid in one coordinate to be the subspace A of the first
   v basis bits. For a subspace B and a new basis vector c,
   L_B(X)=prod_{b in B}(X+b) satisfies

       L_{B+<c>}(X)=L_B(X)^2+L_B(c)L_B(X).

   This follows by the two cosets, starting with L_{0}(X)=X,
   and proves linearity over F2 inductively. Its derivative is
   a nonzero constant. Thus a weight for grid element a0 at Z
   is one for Z=a0 and otherwise
   L_A(Z)/((Z+a0)L_A'(a0)). The field-linear map over bits and
   the derivative can be hardwired from this recurrence. Inverse
   powers by squaring and multiplication take polynomial length
   and O(j^2) temporary bits if successive registers are kept
   and then uncomputed. Use a balanced product tree of the t
   weights, computing the children, multiplying out and reversing
   both children. Its reversible work is polynomial (at most
   four subcalls per halving) and O(j^2 log(n+2)) scratch suffices.
   The final binary inner product is direct. This avoids an
   exponential-size product in the **NCT spelling** of a weight.
2. With (u,b) initially in the first h0 original wires, add
   u a^i into the corresponding b_i. Each bit is a polynomial
   size Boolean formula of depth O_d(log n): field multiplication
   is a parity of bilinear bit terms and d is fixed. Computing
   a formula bit into its target, reversing its temporary work,
   takes poly_d(n) NCT letters and O_d(log n) temporary bits by
   recursive compute, combine, uncompute. The b targets are not
   inputs to these formulas. Move the ignored high padding bits
   to spare zero wires, then apply an invertible affine extension
   of the original injection on n wires.
3. Apply the original permutation (or its inverse) on the n
   wires, leaving the other wires untouched. Toggle an extra
   target by W AND the selected output bit. On this slice the
   target was zero and is precisely the summand in (P2).

There are n'-n>=9k-2 extra wires, of which the extra slice
variables occupy at most 4k+1; all other workspace above is
o(k) for the fixed parameters. All these operations are genuine
permutations even away from the zero restrictions. In particular
the **whole** auxiliary truth table, including states off the
slice, is computed by the fixed pre/post operations and a single
table evaluation on n wires. Its inverse follows by transposition.
It is a function of the original endpoint alone and has a positive
NCT spelling of polynomial length since a spelling of the original
exists and all NCT letters are self-inverse. The compiler does
not need to choose that spelling. The larger wires are used only
to define an auxiliary table in poly(2^n,s) work, never as clean
wires in the final circuit.

**Utility and reading.** Sum the target over the last k bits.
Ask for length <=2^((1-xi)h') with probability >=2^(-O(n'))
of global agreement at least 1/2+2^(-l), using only the table
and query. Check the truth by enumeration. Pin the ignored query
variables to the first assignment preserving that agreement;
one exists by averaging. This supplies Q7 (7.1) with eta=2^(-l).

The decoder dependency here is just Q7 Sections 2-4 at fixed d.
The hypotheses needed are a verified prediction of that code and
the known table f. In particular the h-bit endpoint need not have
a shallow spelling: the shallow-circuit hypothesis in Q7's final
fallback is not being invoked. The block-direction variance (7.3)
uses at most d-1 roots of a nonzero polynomial in a; it leaves
O_d(2^(h0-k)/eta^2) addresses for exact corrections. The good-block
interpolation, common anchors and fixed-polarity tests of Q7 use
the table to select advice. The degree bound there is
t(2^v-1), and with the chosen j, t 2^v eta^(-3)/2^j=o(eta).
This leaves the stated anchor multiplicity margin. The line
decoding depth O(j^3 polylog(n+2)) is o(n). With the actual base
cap in place of Q7's prediction length the resulting exact length
on the original slice is

    2^o(n) ( 2^((1-xi)h') + 2^(h0-k) ).

Indeed the predictor addresses are computed independently of
the large advice lookup, as required in Q7 Section 4. Since
xi h' > 6k eventually, this length is <=2^(h-k/2) eventually.
PS Section 5 with chi=1/(3d) now works using the original h.
Repeat the query a polynomial number of times in N for exhaustion
exp(-Omega(n^2)), over all requested slices. On common exhaustion
use the original input padded as in PS, not a purported short
realization of a failed endpoint slice. Nothing requires success
after conditioning the generator on a selected spelling.

This alternative still needs an actual weak, table-only generator
on the specified family. The prescribed injection can be extremely
atypical. In particular the random-injection task in Section 2
does not imply this one by pinning.
