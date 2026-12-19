# Q7. From weak prediction of linear checks to exact scalar publication

19 December 2026. **Author reduction. General input family; open
predictor.** This does not posit a new hardness assumption. It replaces
the pointwise correctness obligation at the deterministic scalar step of
I1 by a weak *average* prediction task. Complete-transcript privacy for
equivalent functions is not weakened. Nothing in Q7 uses an ideal oracle,
pairing, or an implication between security experiments.

## 1. Sufficient task, including its quantifiers

Use the scalar input class of I1/D12 in the campaign identified in
[plan.md](plan.md): common parameter n, N=2^n, h in [n/4,n], Boolean
function f on h bits given by a fan-in two circuit of depth o(n) with
a public bound for all the descriptions including hybrids. In particular
one can use the padded D12 family. The output must eventually be a
one-bit-instruction program with whole product identity or a prescribed
5-cycle on five states (rightmost acts first). Fix 0<xi<1 and a fixed
integer d>4/xi. Let

    k=ceil(h/d),   W=2^k,   h0=dk,   eta=2^(-ceil(n^(1/12))).

There is an explicit binary linear code Enc below of address length
H=h0+k+o(n). Its individual bits are parities of at most W values
of f along an affine line, with address-dependent public coefficients.
Pad f to h0 bits by ignoring excess high bits; restrict to the original
domain at the end. Consider a candidate algorithm producing **one full**
program on H bits of length at most 2^((1-xi)H). Assume:

* It runs in poly(N) on the original descriptions. Each instruction
  is a constant or one-bit choice of even permutations on five states.
  Define its prediction to be one exactly when the whole product is
  the prescribed cycle. A different fixed Boolean test of that product
  works as well; the conversion below does not assume correct form on
  wrong answers.
* For equivalent descriptions the one-program gap against nonuniform
  tests of size S, including both descriptions, is at most Delta(S).
  Include all other public data used in decoding in this comparison.
  No experiment asks for privacy of descriptions of different functions.
* On every description, with probability at least p>=N^(-C), the
  program has the following property. Partition the code into W^d
  blocks as below. If a_B is the fraction correct on block B, then

      average_B |a_B - 1/2| >= eta.                                   (7.1)

  This permits a separate choice of polarity per block, made only
  during postprocessing. Ordinary global accuracy 1/2+eta suffices,
  even without absolute values. A bound 1/2+2 eta on expected global
  accuracy implies (7.1) with probability at least eta by averaging.

Then for any fixed

    0 < chi < min(1/d, 1-(1-xi)(1+1/d))

we obtain length <=2^((1-chi)h) eventually, including every copy of
the weak program, the advice, the correction and the fallback. The output
meets the exact scalar specification for **every** compiler tape.
For T=ceil(n^2 N^C) independent trials, one-program gap is at most

    T Delta(S) + 2 exp(-n^2).                                        (7.2)

Take S large enough for the final test and an entire comparison with
the other trials, including computing and using the whole common table,
all code coordinates, tests, advice and program postprocessing. For Q
fresh outputs telescope the bound Q times, with the corresponding
larger S. Polynomial work in N remains polynomial at fixed d,C,xi.
Thus negligible Delta at every poly(N) size suffices with the same
nonuniform and repeated-observation convention. The result is a scalar
input to I1 with an arbitrary constant saving as allowed there; integration
with the actual other compiler stages and rates would still need checking.

## 2. A family of partitions that spreads good blocks

Use a binary field K of cardinality W and identify the padded domain
with K^d by fixed linear coordinates. For a in K put

    v_a=(1,a,...,a^(d-1)).

Block (a,b), b in K^(d-1), contains the W positions (0,b)+u v_a as
u varies in K. For a fixed a these are a partition. Store a binary code
of the W-bit string in each block. Block addresses use exactly h0 bits.
At x the incident block for a is obtained by subtracting x_1 v_a and
dropping the zero first coordinate. With a fixed this is binary linear.

Call a block good if its absolute bias is >=eta/2. Under (7.1) a fraction
g>=eta is good, since the maximum absolute bias is 1/2. For each x let
p_x be the fraction of directions leading to good blocks. For **any**
assignment of good blocks,

    average_x (p_x-g)^2 <= (d-1)/W.                                  (7.3)

Indeed lift each good indicator to a function of x constant along v_a,
subtracting its individual mean. Expand in orthonormal binary additive
characters of K^d with the uniform measure. Explicitly any nonzero
binary linear functional L on K gives the distinct characters
(-1)^L(sum_i w_i x_i): variation of a nonzero coordinate proves
distinctness and orthogonality. For w nonzero, at most d-1 directions
can have a nonzero coefficient at w, since invariance requires
sum w_i a^(i-1)=0. Apply Cauchy-Schwarz to the sum of coefficients
over directions, then sum their squares; each indicator has variance
at most one. This proves (7.3). Outside a set of at most

    4(d-1) 2^h0 / (W eta^2)                                          (7.4)

points, p_x >= eta/2. At compilation choose ceil(4(h0+1)/eta)
directions that cover every such point by a good block. Greedily
maximize the count of still uncovered such points resolved by the
next direction; averaging implies a factor <=1-eta/2 remains each
time. This proves coverage with deterministic ties. The compiler can
find the good flags and all those counts by full enumeration.

For each **chosen** direction only, store block good flags and the
better polarity. The tables have W^(d-1) rows per direction. The choice
of directions is permitted to depend on the sampled program and common
truth table. Committing to the short direction list before measuring
the errors is not justified by this proof.

## 3. Within a good block: interpolation and one anchor

Use v=ceil(n^(1/6)), t=ceil(k/v), l=ceil(n^(1/12)), and let F have
q=2^u elements, u=v+12l+10ceil(log2(n+2))+40. All rounded powers can
use integer roots. Pad the W-bit block by zeros to (2^v)^t positions,
the fixed product grid of t copies of a specified 2^v-element subset
of F. Interpolate the unique polynomial P of individual degrees <2^v
on this grid. Its total degree is at most D=t(2^v-1). This is tensor
Lagrange interpolation, a linear map of the grid values. The binary
codeword in this block is

    (w,r) |-> <bits(P(w)),r> over F_2,     w in F^t, r in F_2^u.

The block length is 2^(u(t+1))=2^(k+o(n)). This proves the claimed H.
In particular the uniform address distribution is exact, with no
exceptional addresses. The tensor weights, field operations and binary
maps are fixed, independent of f. Field choices throughout can be made
by enumerating monic irreducibles and testing all lower-degree possible
factors within poly(N). Field multiplications in fixed binary bases are
bilinear over bits; nonzero inverses can use repeated squaring and
powers. Polynomial existence uses only elementary finite field theory.

For a good block complement predictions if needed. Let c(w,y) be the
correlation of the q predicted signs at w with the binary character
specified by y in F. The average over w of c(w,P(w)) is at least eta.
At each w form a list of the y with correlation >=eta/2; it has size
<=4/eta^2 by orthogonality and the sum of squares. A fraction at least
eta/2 of w have P(w) on the list.

Fix a grid point x0 to recover. Choose an anchor z uniformly from F^t
with advice consisting of the **one true value P(z)** for this block.
If z=x0 return the advice. Otherwise use the line through x0 and z,
parametrized as x0+X v0 with the first nonzero coordinate of v0 equal
to one. Then z=x0+alpha v0, and conditional on the line, alpha is uniform
nonzero. Compute the lists for all q points on this line. Importantly
their order and all interpolation tie choices are fixed independently
of alpha once the line and x0 are fixed. Write p(X)=P(x0+X v0).

With probability at least eta/8 over a uniform line a fraction at
least eta/8 of its points have p on their lists, eventually. To see
this, averaging over nonzero line positions gives uniform w other
than x0; reintroducing x0 loses at most 2/q in the original eta/2
lower bound. The fraction is between zero and one. For each line
construct a nonzero polynomial Q(X,Y) with degree bounds

    L=floor(eta q/1024) in X,    M=ceil(8192/eta^3) in Y,

vanishing on every listed pair. The number of coefficients exceeds
4q/eta^2, so fixed-order linear algebra suffices. Eventually
L+MD < eta q/8 by the chosen field size. Thus on each line with the
stated agreement Q(X,p(X)) is identically zero by the root bound.
There is no claim that this equation has only one polynomial root.

### Recovering the intended root without a list of factorizations

At the anchor let y0=P(z). Abstain if Q(alpha,Y) is the zero polynomial
or if Q(alpha,y0) is nonzero. Otherwise let m be the multiplicity at y0
of Q(alpha,Y), obtained by shifting Y. Except with probability at most

    (L + M D)/(q-1)                                                  (7.5)

over alpha, either the procedure abstains or p is a polynomial root
and m is its **generic** multiplicity. Indeed in Q(X,Z+p(X)) choose the
first nonzero coefficient of Z, in increasing degree. It has degree
at most L+MD in X, and determines that same first position after
specialization except at its roots. This argument also treats lines
of arbitrarily low agreement.

Here is explicit root evaluation on the generic event, including
inseparability in characteristic two. Let s be the largest power of
two dividing m, j=m/s odd, and write

    Q(X,Y)=sum_{r=0}^{s-1} Y^r Q_r(X,Y^s).

Every Q_r(X,U) is divisible by (U+p(X)^s)^j, since
(Y+p)^m=(Y^s+p^s)^j and decomposition by exponents modulo s is unique.
At X=alpha at least one Q_r(alpha,U) has multiplicity exactly j at
y0^s: if all had higher multiplicity, Q(alpha,Y) would have multiplicity
>=m+s. Choose the first with multiplicity j. Take its Hasse derivative
of order j-1 in U, meaning the coefficient of Z^(j-1) after U -> U+Z.
It has p(X)^s as a root, simple at the anchor: the first-order
coefficient there is j times the nonzero leading local coefficient,
and j is odd. This step is essential for even m.

Starting at y0^s compute this simple root as a power series in X-alpha,
doubling precision to >s D. Use Newton's update w <- w - R(X,w)/R_U(X,w)
for that derivative polynomial R. The denominator is a unit with known
nonzero constant term. The polynomial expansion around a solution modulo
the old precision shows that the update squares the vanishing order;
the nonzero derivative also gives uniqueness coefficient by coefficient.
Thus the resulting truncation is the whole polynomial p(X)^s in shifted
coordinates. Evaluate it at X=0 and undo the power s by inverse
Frobenius. This gives p(0) exactly. Outside the good case totalize every
step with a fixed abstention where a required choice fails. Any other
wrong outputs cost at most (7.5). Verify membership in {0,1} at the
grid point or abstain.

## 4. Simultaneous advice and cost

Since MD/q=o(eta), (7.5) is <eta/256 eventually.
For each good block and each of
its original W grid points, the signed vote (+1 correct, -1 wrong,
zero abstaining) for a random anchor has mean >=eta/16. This follows
from the eta/8 line fraction, the bound on bad anchors counted twice
and the z=x0 case. It does not require the erroneous answers to be
independent.

Use R0=ceil(4096(h0+k+2)/eta^2) independent anchors **shared across
all chosen directions and blocks**. For one block and point the
probability of nonpositive sum is at most exp(-R0 eta^2/512), by
the bounded-variable exponential moment inequality (a variable in
[-1,1] centered at its mean has log moment generating function <=u^2/2,
by bounding the tilted variance by one). There are at most W^(d+1)
block/point pairs including all directions. Hence a successful list
exists. It can be chosen deterministically: enumerate all anchors
and compute the vote probabilities by enumeration for each pair.
Conditional on any prefix, for the remaining iid draws the distribution
of the sum is a convolution of the three-point law, with polynomially
many entries and rational bit lengths poly(N). At each step minimize
the conditional expected number of failed pairs. Each selection is
polynomial in N, and the final expectation is an integer less than one.
No independence between different targets is used.

For each chosen direction store the R0 advice values at each good block,
padding bad blocks with fixed entries. The addresses of all **weak
program** requests on the line use the block address, fixed anchor,
requested grid index, evaluation point index, and character index only.
They do not require a separate W^(d-1)-size lookup inside the weak
program. This distinction prevents a product of the two expensive
lengths. The flags and advice are additional inputs to the postprocessing
circuit. At an original x choose the first incident good block and
take its majority among nonabstentions. Apply exact point corrections
on the uncovered set from (7.4); tests and the correct values can be
hardwired by the compiler. If using a fixed default of zero, XOR just
the listed uncovered ones.

For detail on depth:

* The address computations use binary linear maps, field operations
  and first-nonzero selection. For a fixed grid ordering take the
  subset of F with its last u-v bits zero. All these operations have
  polylog(n) Boolean depth, including inversion by multiplying selected
  Frobenius powers. The algebra for K at a fixed direction is binary
  linear.
* The per-line tables have q^2=2^o(n) bits. Parallel candidate lists,
  threshold tests and root multiplicity checks have depth o(n). The
  matrix for Q has dimensions polynomial in q, allowing zero rows for
  missing list entries. Use rank and minors as in Q2 section 2 over F
  to choose a nonzero kernel vector. In detail the weighted minor sum
  has squared determinants with a unique least-weight nonsingular
  maximal minor, so works over F as well. Choose independent rows and
  columns by prefix ranks; set a free variable to one and solve the
  resulting pivot system by determinants. The rank circuits cost
  O(log^2(q+2) polylog(n+2)) depth by the trailing-block recurrence,
  including the fixed-variable polynomial convolutions for the weights.
* Degrees, precisions, and the branching over possible m and s are
  polynomial in q. Truncated polynomial products use balanced field
  sums. Polynomial evaluation uses balanced products and sums for
  each monomial. Power series inversion uses a geometric series after
  normalizing the constant term; compute its powers in parallel.
  Hasse derivatives, substitutions and all multiplicity choices can
  be tabulated or made in parallel. Each doubling has depth
  O(log^2(q+2) polylog(n+2)); O(log(q+2)) doublings thus still have
  depth o(n). Final votes and direction choices have depth o(n).
  The Boolean circuits can be ordered uniformly in poly(N).

To test the weak prediction on five states let G=A_5.
For any g!=1 there is an h with [g,h]!=1
because the center is trivial. More generally we can build a word
in an input variable x and group constants supported on any one
point g of G: for each other y start with x y^(-1), which is identity
at y and nonidentity at g. Combine two such words by a commutator,
conjugating the second by an even permutation to keep the value at
g nontrivial. Such a conjugate exists because the conjugacy class of
a nonidentity element generates the whole group by simplicity of A_5,
and the other nonidentity value cannot commute with the entire group.
Induct to kill all y!=g. Finally multiply conjugates and inverses of
the result to specify a 5-cycle at g, again by simplicity. This is
a fixed finite recipe found by enumeration, independent of n. For
completeness the nonidentity classes have sizes 15,20,12,12 by the
double-swap, triple and split 5-cycle centralizers of orders 4,3,5,5.
No proper sum of these sizes plus one other than one divides 60, so
the asserted simplicity and trivial center follow. Combine disjoint
supports for other Boolean tests. Only constantly many copies of V
and its reversal are used.

When a tested product is addressed by computed bits, implement each
instruction by a constant number of controlled 5-cycles. A branch
choosing g0 or g1 factors as a constant g0 and the conditional
g0^(-1)g1; every even permutation is a bounded product of 5-cycles.
Use the bounded fan-in commutator expansion and parity rule of P7
section 3. A flag or advice lookup costs poly(n) W^(d-1), by
concatenating true address matches. Every path above a weak program
or lookup has depth o(n) so the expanded length overall is

    2^o(n) (2^((1-xi)H) + W^(d-1) + 2^h0/W).

This yields section 1's exponent with slack. No private workspace for
the code is required by the printed output.

## 5. Selection, exactness and scope

Try T independent weak outputs, selecting the first passing (7.1) by
full-table computation. This test, the advice, corrections, all tie
choices and verification are functions of the common f table and
the weak outputs alone. Use a fixed common dummy at exhaustion in the
comparison. Replace it on each real endpoint by the direct program
for the shallow input via commutators, of length 2^o(n), and charge
(1-p)^T<=exp(-n^2). The construction can check the final product on
every input, and outside its asymptotic range use the public finite
conventions of the enclosing compiler. Pad lists with identities.
An independent trial telescope gives (7.2); conditioning a single
privacy bound on success without this accounting is not needed.

The open step is a private weak predictor at positive constant
exponent saving for this particular code and the target scalar family.
It need not locate its mistakes, give any lower bound at particular
cells, predict with the same polarity on different blocks, or be
correct on all calls. Q7 supplies none of the required privacy by
itself and does not transfer a small average error of a *nonprivate*
predictor into a privacy theorem.
