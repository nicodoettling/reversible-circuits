# Crossing audit and nonlinear slice coordinates

20 December 2026. **Verdict: keep** [crossing](../review-q9-q11/crossing.md).
**New partial results, author proof** below. [Checkpoint](crossing-checkpoint.md).
Use [December B](../plan.md), N=2^n, any fixed polynomial input bound,
same-wire positive NOT, CNOT and two-control Toffoli with the usual
distinct wires, rightmost acts first. The target is identical whole
words on qualifying endpoints, not uniform words. All tables are
known, choices deterministic from the endpoint alone. No premise.

## 1. Independent audit

I find no blocking gap in Sections 1-6.

* The orientation is P=G^(-1)F or G^(-1)L F. Equality of a
  separating family on the same records cuts out the graph on
  independent arguments. Halving on the detectable pairs preserves
  the entire zero set, even in the version with extra pairs. For L,
  separate affinity gives total degree <=2d, not d, after substitution.
  The change to .01 n is sufficient. The two orientations can use
  unrelated families as long as each contains all actual pairs.
* At the central address there are exactly 2q unrestricted rows.
  Moving either way cannot decrease this number. For an exceptional
  difference on only the x side the effective count is >=q+h before
  the center and >=h thereafter; for only y exchange h and m-h.
  At most N 2^(2q) ordered pairs are in each exceptional class.
  This proves the claimed W,Z estimates, including the fixed
  completions at the ends (Z=0 there). Conditional expectation uses
  shared variables at repeated occurrences. Missing half the buckets
  would cost >=NM/2, so the resulting address rank is sufficient.
* At i=h the Y prefix still has only q unrestricted rows. The
  changing bit is not among the constraints used to find H. Both
  names, including completed end tags, are affine in the formal
  variables. Equal full column and augmented rank q is exactly the
  odd case. The minimal weight term in [project](project.md) Section 2
  is unique since the first row and column bases each minimize their
  own sum uniquely and give an invertible joint minor.
* The first exponent is <=1-.16+.142+8200/2^20 < .990 before
  lower order terms. This includes b from enumeration, 8192b for
  the expanded sorts and 3b for requests. An extra pair affects
  one pile per switch, so discarding those piles costs O(nN/M)
  without multiplying a repair through the sorts. The overflow
  exponent 1-2^(-21) fits the stated 1-2^(-22). A relay edge
  between odd-relative numberings must indeed postpone repair:
  the legal word is even, and disagreement adds under composition.
  The stated 2^(2^(-24)n) edge allowance leaves positive slack
  under the adjusted total budget, not the old relay cap.

## 2. A nonlinear replacement at the same parameters

Keep q,b,m,K_x,K_y and the exact search conventions of crossing.
The following replacements preserve the conclusion, including
eventual length 2^floor((1-2^(-22))n), bounded poly(N,s) compilation,
zero comparison gap for repeated full releases, and verified length
and correctness only on fallback.

On the active side write a=(c,u) in coordinates adapted to K,
|u|=2q. Write t for the opposite n-bit argument. Let R_r be
the space of functions of u of binary degree <=r. Use integers
r>=1, p>=2, J>=0 with

    (J+1) (1+rp)^2 log^2(n+2) = o(n).                         (1)

Fixed constants work, as do r=2,p=2,J=ceil(n^(1/3)).
For a subspace B of R_r containing 1, use the operation

    Grow(B) = R_r intersect span{ b_1 ... b_p : b_i in B }.

Take the span **before** intersecting. This can retain cancellations
of high terms. No iteration enumerates the elements of B.

**Two-child theorem.** Retain degree <=floor(.02 n) toward the
midpoint. On each active coset require only that the active map
U_c(u) to the midpoint have degree <=r there, and that starting
from span(1, all coordinates of U_c), after J applications of Grow
all the bits of u belong to the space. The expressions can differ
arbitrarily between cosets. Use this for F on x, G on y. As in
crossing, the two witnesses may be different. The result also holds
with a separately affine middle graph as in crossing Section 2
at degree <=floor(.01 n) on both sides.

Examples of the sufficient condition:

1. If all the slice coordinates are polynomials of degree <=p in
   the midpoint coordinates on this coset, one round suffices.
   The coefficients need not vary at low degree with c.
2. In some affine coordinates of the slice, suppose its inputs
   consist of J successive blocks. Each block equals affine functions
   of the midpoint plus degree <=p polynomials of previous blocks.
   One Grow step per block suffices, since the *result* is affine
   in u. There is no bound on the expanded degree in the midpoint.
   Neither block coordinates nor rules need be searched for.

**Non-affine example.** Split n into B=ceil(n^(1/3)) blocks of
nearly equal widths. Output the first block unchanged and block i
as u_i+Q_i(u_(i-1)) using arbitrary vector quadratics. This is a
permutation by triangularity, realized by positive NCT updates in
descending block order. On any coordinate K-coset Example 2
applies with J=B,r=p=2. The quadratics can even be chosen so that
there is no linear-size space on whose cosets the map is affine.
For input width w and output width w'>=w-1, a uniform list of
w' quadratics is affine on a fixed four-space with probability
2^(-6w'): restriction is surjective by a basis change and the six
cross coefficients must vanish. There are <2^(4w) four-spaces.
Thus each Q_i can be chosen to avoid them all for large n. Any
space of affine restriction then projects to dimension <=3 on
each block except the last, hence has dimension <=3B+ceil(n/B).
This separates the two hypotheses on the given halves, not all
possible midpoint representations of their product.

## 3. Synthesis proof

Use the full space of polynomials E(a,t) of degree <=floor(.02 n)
vanishing on the actual graph with live degree <=r. These are
linear constraints on the known table. At fixed c,t, define

    B_0(c,t) = span(1, E(c,.,t) for all these E).

On the graph the value of 1 is known and every E has value zero.
Require the J-round closure to contain the u bits at least for
every (c,t) occurring on the actual graph. Check this by table
operations. Also check that the full system cuts out the graph
exactly, or leaves at most N/M^2 extra pairs as in crossing.

The two-child claim implies both tests: coordinate differences
belong to the space, and constants are allowed in B_0. For the
middle graph fix the opposite midpoint. Its equations now give
an affine system on the other midpoint with a unique point, by
bijectivity. The linear parts therefore span all coordinate rows.
After substitution and restriction, B_0 contains all active
midpoint coordinates. This works independently at each c,t.
Exactness of the graph equations follows by the same substitution
on the full pair cube. This argument uses the witness only to
prove inclusion and exactness.

**Preserve spans, not just separation.** Put R=dim R_r. Keep
O(nR) actual equations whose restrictions at every fixed c,t
span the restrictions of the whole system. At each of R stages,
for each still deficient setting seek one rank increase. A uniform
combination succeeds with probability >=1/2 there. By conditional
expectations choose one increasing rank at half the unserved
settings, mark them served and repeat <=2n+1 times. Use the
span at the start of the stage as the target to beat. Events
of membership are linear in the remaining combination bits, so
this is deterministic in poly(N,s) even for all <=N^2 settings.
At each setting the retained equations now also have precisely
the same zero set as the full system. Merely retaining the
2n+1 equations from the original pointwise separation argument
would not justify Grow.

**Reader.** Use crossing's unchanged w and enumeration, leaving
q free directions in H inside K. For a fixed enumerated index,
c and t are affine in w, independent of the q formal bits.
Coefficients of the retained equations as functions of u are
obtained from evaluations at the inputs of weight <=r by the
binary subset transform. Each such value costs poly(n) 2^(.142 n)
after affine substitution, and R=2^O(r log(n+2)). From here on
work with coefficient arrays and one attached value per row.
The initial values are 1 and zero as above. At a product take
the product of the values; at any linear combination take that
combination of values. On every actual record this computes
evaluation of the corresponding functions at its actual u,
regardless of dependence or choice of basis.

In one round enumerate p-fold products of basis rows, reducing
squares. Keep a basis of combinations with high coefficients zero,
then select independent low-degree rows. Concretely take a kernel
basis of the map to degrees >r in the product list, apply those
combinations to the full rows and their values, and use prefix
ranks for the final basis. Use zero defaults and fixed array sizes.
At the end, express each u bit by the selected basis, using a failure
flag if not spanned. This gives one proposed u. Check the original
affine enumeration constraints (including membership of the
specified H-coset), both names and all retained equations at that
u. Evaluate the latter from the already computed coefficient
arrays. This last detail avoids a second exponential substitution.

Every true pair is represented once: its c,t give the right u
by the evaluation invariant, and only its original enumeration
index and names can accept. An empty section can yield arbitrary
values but cannot pass unless it produces a pair in the tested
zero set. Thus the original extra-pair charge still suffices.

All arrays, including product indices and intermediate monomials,
have size at most 2^O((1+rp) log(n+2)). Products can expand by
tuples of monomials followed by parallel XOR on the union of
supports. A round needs only constantly many rank, basis and
linear combination computations. Use [project](project.md)
Section 2, prefix ranks and nonsingular minors for the multipliers
and kernel bases. The resulting bounded fan-in depth above the
initial evaluations is O((J+1)(1+rp)^2 log^2(n+2))=o(n).
Whole-product expansion therefore costs a factor 2^o(n), including
all copies, giving the same per-name exponent n+b+1-q+.142 n+o(n).
Use crossing Sections 3-5 without any changes to physical routing.

## 4. Arbitrary overlapping subsets instead of cosets

There is a second tradeoff: no linear slice geometry and **no
printed slice membership tests**. For each orientation take a
public cover of the active inputs by <=2^(.20 n) nonempty subsets
S, from a deterministic endpoint-only procedure. Require an exact
graph given by equations of degree <=floor(.02 n). On each S,
take any public linear space A of functions on S containing 1
and the active input bits, with a known table basis of size R.
For example restrict degree <=r polynomials in any public features
on S. No efficient feature evaluation off S is needed. Use

    (J+1) p^2 log^2(n+R+2) = o(n)

uniformly. Form the graph-vanishing equations of that degree
whose restrictions E(.,t) to S lie in A for every t. Require that
for every actual record with active input in S, starting with
1 and these restricted equations at its t, J rounds of Grow
(intersecting with A) span all raw active bits. These are again
linear-space and table tests; there is no requirement that these
particular equations define the full graph. The midpoint example
suffices if on each S the active midpoint coordinates belong to
A and their Grow closure contains the input bits, with the same
global degree bounds as Section 2.

For each fixed S synthesize a proposed active word as a function
of t by Section 3, preserving spans simultaneously for all t.
Read coefficients on A via R fixed evaluation rows giving an
invertible minor. To multiply functions on S, precompute coordinates
of all products of p basis functions in an extended basis spanning
A and those products, of size <=R+R^p. Use this multiplication
table and project out the complement exactly as in Section 3.
The whole-product price of the proposal is 2^(.142 n+o(n)) per
bit. It is correct when the record belongs to S. Otherwise it
need not be meaningful. Validate it by the **independent exact**
graph test (<=2n+1 equations by halving). Here we do pay the
substitution factor: cost <=2^(.284 n+o(n)) per proposal including
the validation. A valid proposal from any subset has to be the
same true word, by bijectivity.

For each desired bit take the OR of the validated one-proposals
over S. To avoid a depth charge linear in n above these expensive
leaves, compute the vector of their truth tables at generation.
Choose n+1 parity masks on the subset indices detecting every
nonzero vector that occurs. Each round halve the undetected set
by conditional expectation, a uniform parity being fair at every
nonzero vector. Take a balanced OR over these n+1 parities. This
handles arbitrary overlap and costs 2^(.484 n+o(n)) per bit.

Finally use the mixed addresses of crossing with all rows
unrestricted. At each switch at least floor((m-1)/2) of the
unchanged bits are on one side t. Enumerate the other bits of t
in a completed affine basis, apply the preceding word formulas
in the opposite orientation, and check all address and name bits.
Every true record in the pile occurs once. The exponent after
the routing overhead is at most .5 n+.484 n+8200b+o(n)<.995 n
with the same b. End tags, reserves, overflow, one final correction
and public conventions are as before. All preprocessing remains
bounded poly(N,s) including validation, parity selection and
search on failed inputs.

**Remaining qualification.** No proof that arbitrary short halves,
or even all low-degree halves on small slices, generate the input
bits within the stated growth budgets. The cover and feature spaces
in Section 4 must be obtainable from the endpoint alone. The result
removes the affine-slice hypothesis for the stated classes; it
does not supply a general midpoint or an unrestricted compiler.
