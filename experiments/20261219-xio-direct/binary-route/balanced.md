# Balanced pool: review and a semantic candidate by label certificates

2026-12-20. Independent author check of [Q21](../balanced-pool.md),
SHA-256 41c606d53dbf28a42a3312f9079e1d54e13352eecbff224e4853750aec9c6bdf,
under [December B](../plan.md). **Keep, partial.** No blocking
error found in the reduction. Sections 3-6 below give a deterministic
one-J candidate with zero complete comparison gap, bounded work and
the requested length. Its success is proved for a restricted family,
including some approximate and high-degree tables. I do not have a
success proof for arbitrary polynomial-length toggles.

## 1. Lifting and density

Use N=2^n, h=floor(n/3), fixed rational 0<xi<=1/4,
a=h+ceil(xi h/4), delta=xi/256. Work on the large branch. Use PS
for [pooled-slices](../review-q9-q11/pooled-slices.md); my check
of its routing and the averaging estimates is in [pooling](pooling.md)
Sections 1 and 3. No external security assumption is used here.

* The selector toggle (21.3) is a permutation on **every** input,
  even with the borrowed bit initially one. Splitting l controls
  into S,T gives two contributions
  (borrowed + product S) product T and borrowed times product T
  to the target. An inner borrowed wire may be a control not used
  by that smaller toggle, because the smaller call restores it.
  At l=3 the two arities are 2,2; for l>=4 they are at most
  ceil(l/2)+1<l. Four subcalls give polynomial length (above
  a fixed cutoff each arity is at most 3l/4). The unused width
  6a-n-(a-u)-1 leaves room. Computing one orientation and undoing
  it gives the claimed equality on equivalent inputs, not merely
  on a clean subcube.
* Begin with an unconditioned binary affine map. For each nonzero
  row dependency of the selector block its restriction to w
  vanishes with probability 2^(-a), giving loss <2^(-u). For
  each fixed full-rank selector the restriction map on the
  independent x coordinates is onto all affine maps on a+u
  variables, with equal fibers by basis extension. A nonzero
  direction there vanishes with probability 2^(-n); hence second
  loss <2^(a+u-n). The two tests imply injectivity of J because
  the direction space of the selector-one flat is the entire
  selector kernel. Conditioning on injectivity can only increase
  Pr(E). The affine target bit contributes zero for a>=2, even
  if it is nonconstant in w. This proves (21.4).
* The conditional law of U is uniform and independent of which
  full-rank selector map was used. The section and kernel basis
  defining l should be deterministic given the selector. Given
  S,D, choose ordered bases, **uniform lifts** of a quotient basis
  and a uniform origin. This gives every parameterization equally
  often. Extend the x restriction uniformly and keep the unused
  maps independent. This is the right conditional J, not merely a
  way to manufacture some injection. The good mass given E is
  >=1/100-2^(-10)-2^(a+u-n)>1/128 eventually.
* Since the good mean is >=1/128, a fraction at least 1/256
  of directions have mean >=1/256. The linear averaging variance
  for u inside h is <=2^(-(h-u)); for extensions above a fixed D
  the affine quotient gap is (a+u)-h, giving variance
  <=2 2^(-(a+u-h)). Both claimed Markov losses follow. Also,
  conditional on S,D,J and the first success tested on S/D,
  the smaller B/D is uniform by the reversed flag law. The
  restriction variance is bounded by the diagonal term
  2^(-(h-u)); the ordered distinct-pair contribution to covariance
  is nonpositive. This check is on the **whole flag law** before
  restricting to regular B. After the two losses, the direction
  fraction is at least 1/512-2/4096=3/2048, and success mass
  per surviving direction at least 1/512-1/1024=1/1024.

## 2. Numerics, integration and comparison

The following checks use true quotient tables, not labels computed
from the errors of the earlier program.

1. The minimum extension dimension is 172. The variance losses
   sum to at most 2^(25-172), from a threshold gap of 2^(-12)
   and increasing dimensions. Taking the maximum deficit at a
   level suffices because the extension average uses the larger
   direction set as a whole. The width sum is <4 delta h by
   geometric growth, and 2t_i<h-u at the levels used.
2. With m=2^64 e^2 V, K=2^(t-20), the square-root contribution
   is sqrt(e V/(K m))=2^(-22). Together with 2^(-20)+e this is
   <2^(-19), so the bad-certificate fraction is <2^(-16).
   Intersection with the viable children has mass at least
   2^(-12)-2^(-16)>2^(-13). The latter counts proposals of viable
   children, not necessarily their realized successes. One may
   union bound the failures of all viable subcalls separately as
   in Q21, or halve this last constant when using induction.
   The retirement coefficient at t=192 is <2^75 versus 2^96
   allowed, and its growth is slower thereafter. The final length
   before repair has saving at least (3 xi/4-4 delta)h-O(log^2 n);
   the repaired root has the advertised exponent.
3. If the average viable r-extension fraction at dimension l is
   >=p_l, at least p_l/2 of the next directions qualify at the
   smaller threshold p_l/2. At l=9 this lower bound is 2^(-21).
   Before reaching codimension 32 the fraction in the current
   span is <2^(-32), even sampling only nonzero vectors. Thus
   rank grows with constant conditional probability. The tail
   factor (n^2+1)^h is exp(O(n log n)), absorbed by the n^2
   exponent. Given the selected directions v_i and fixed complement,
   write x=x0+sum_i b_i v_i. Each b_i and x0 is linear in x
   in quotient coordinates. The i-th increment is b_i times the
   child value on x0+sum_{j<i} b_j v_j, by counting the two
   disjoint cosets. This proves (21.6) also on ties or constant
   tables. At most 2^32 anchors and r=10 stages cost poly(n)
   above exact leaves, with no iterative computation of addresses
   from previous **values**.
4. For a fixed potential call, the preallocated ancestor directions
   must be sampled without restricting them to rank-increasing,
   viable or selected choices. Within one sample slot they are a
   uniform flag. Different attempts in the same round are siblings,
   not a basis sampled without replacement. Conditional on the
   challenged J one can draw B in S through D as in Q21, generate
   the ancestral flag backwards and complete the appropriate
   affine chart. A one-dimensional binary extension has just one
   nonzero quotient vector. All other bases in the implementation
   can be fixed from the spaces, avoiding extra conditioning.
   Keep the same J across all its repetitions, with independent
   issuer tapes. The two outer spellings suffice as advice for
   every other call. Thus the signed hybrid for the uniform-J
   challenge returning zero outside E is Pr(E) times the desired
   signed difference. Division costs <=2, with no division by
   a success or selection probability. Use the fixed dummy on
   total exhaustion before charging the two real fallbacks.
5. Sequential outside-span selection with n^2 tries per vector
   costs <=2^(-n^2) failure each. This applies also to the
   conditional simulation and rank-conditioned selector rows.
   Use an integer upper bound for c in the trial counts if needed.
   The number of potential indices and the time per index are
   polynomial in N at fixed parameters. The bad-slice exponents
   beat chi=delta/2 since a-h>=64 delta h. The label price and
   three routing exponents then follow from PS as checked in
   [pooling](pooling.md) Section 1. The all-tape finite-size
   conventions, odd surplus identity and pair padding apply;
   the n=1 parity exception is essential. The resulting comparison
   is (21.2), not a security guarantee for the missing candidate.

## 3. A one-J construction: successive public label certificates

Here is an explicit attempt at the missing algorithm. Its output
is a deterministic function of the full endpoint, public dimensions
and J, including failure. It can first try the following reader on
the actual a-bit table (21.1). On a toggle of type (21.3) it can
also try the separate tables

    T_l(z)=F(U(z,l)),             l in {0,1}^u,                    (C1)

and XOR their answers. This second route uses E, testing it publicly.
For each allowed u evaluate the given permutation with all selectors
one, unused wires zero and last input zero to get F. Test the
toggle formula on all inputs. Try every matching public layout
in a fixed order; only a verified final answer is returned. Thus
no input annotation or promise that the spelling visibly has this
form is needed. The enumeration of 2^(6a) positions is polynomial
in 2^a. Only the Q21 family of u values is needed for this route.

For a table T on z in {0,1}^a use a fixed finite collection of
public linear spaces of functions, over fields of orders 2,3 or 5.
Each space is specified by a list of <=2^(.722 a) binary features
with poly(n)-length whole-product readers; linear dependence is
allowed. Use floor(2^(a/256)) rounds. In one round, with R the
remaining addresses, form for each space the homogeneous linear
equations in the coefficients of two functions P,Q:

    P(z) T(z) = Q(z)     at every z in R.                          (C2)

Start with all addresses. Call z covered in this round if some
solution has P(z) nonzero there in at least one space. Compute
solution bases directly on the known table. No input gate variables
enter these equations. At a covered address in a particular space,
a uniform linear combination of its basis has nonzero P with
probability 1-1/p, where p is the field order. Deterministically
choose a combination covering at least half the currently uncovered
such addresses by fixing its coefficients one at a time to maximize
conditional expectation. For each address a remaining nonzero
coefficient of the evaluation functional gives a uniform field
value; otherwise the value is already known. Repeat at most a+1
times per space to cover them all. Remove all covered addresses
from R at the end of the round. Stop if none were removed.

Order the selected pairs by round then fixed ties. At z return
one if the **first** pair having nonzero P has nonzero Q; use a
fixed default, say zero, if none. On every address removed, the
answer is correct: the first pair is from its removal round, and
(C2) held on the entire current R. This is not interpolation on
a subset followed by an untested extension.

Allow only explicitly specified feature lists. For instance start
with all squarefree z monomials of degree <=floor(a/5) over F2.
Their count is <=2^(H2(1/5)a)<2^(.722 a), H2 the binary entropy
(the usual bound follows by weighting the binomial sum with
probability 1/5). Further examples are in Section 5.

**Actual printed cost.** A field sum is evaluated in a cyclic
subgroup of A5 of order p, using respectively a double swap,
a triple or a five-cycle. Convert each true feature to the
specified power of the generator by constant-size group words,
concatenate, and use [Q7](../weak-prediction.md) Section 4's
constant-cost test for nonidentity. This is a whole-product
calculation; no ring arithmetic register is assumed. The first
nonzero test is XOR of disjoint clauses, one per pair, requiring
all preceding P zero and this P,Q nonzero. For S pairs, a balanced
AND costs O((S+2)^2) above each largest operand by the 4^depth
commutator bound; XOR costs linear total length. Here
S<=poly(n) 2^(a/256). The overall compiled length including (C1)
and every feature and comparison is at most

    poly(n) 2^((.722+3/256)a+u) <= 2^((1-xi)a)                    (C3)

eventually: u<=5 delta h<=5a/1024 and .722+3/256+5/1024<.75.
Use u=0 in this display for the direct attempt. Selection among
attempts is done by the compiler; only one list is printed. All
linear algebra, elimination, deterministic choices, enumeration,
and verification take bounded poly(2^a) work. Return failure if
any cap is exceeded or the final error is above 2^(-200). This
defines the candidate even off the utility conditions. The
complete comparison on every J is exactly zero for equivalent
spellings, not only after averaging, because all fields are
constructed from the common permutation.

## 4. Robust coverage without the error set

The following gives utility conditions on the original F, before
J. Let b_d=sum_{i<=d} binom(a,i). Suppose off a set E of original
inputs, F has the following ordered cover with <=floor(2^(a/256))
layers. In one field of order p, the pairs in a layer are
polynomials P,Q of the original x variables satisfying P F=Q
wherever no earlier layer covered the point, outside E. A layer
covers where at least one of its P is nonzero. Require coverage
of all points outside E by the last layer. The number of pairs
*within* each layer is unrestricted; neither the pairs nor E
are given to the compiler. This condition is only for the utility
proof, and can be verified from explicit identities for a family.

For a given (C1) table let E_l={z:U(z,l) in E}. Choose d>=0 so
that a public feature space of Section 3 contains every product
of each restricted P or Q with every z polynomial of degree <=d.
For p=2, if the original degrees are <=d0 with

    d0+d <= floor(a/5),                                           (C4)

the standard monomial list suffices since the restriction is
affine binary. Other options below need not use (C4).

Write v_d(z) for the b_d monomial evaluations over the field.
Define the set

    Z_l={z:v_d(z) in span{v_d(t):t in E_l}}.

It includes E_l. Every polynomial of degree <=d vanishing on
E_l vanishes also on Z_l; for each z outside Z_l one such
polynomial R_z is nonzero at z by basis extension. In the first
round use R_z P, R_z Q for any first-layer pair covering z.
These satisfy (C2) even on the exceptions and cover z. For a
later round, among residual addresses outside Z_l, all those
belonging to earlier layers have already been removed. Inside
Z_l both products vanish, including on any remaining earlier
layers. This proves by induction that Section 3's actual
deterministic construction removes everything outside Z_l.
The R_z and the witnessing pairs are not computed separately.

**Size lemma.** For any E_l, even adversarially chosen,

    |Z_l| / 2^a <= rank{v_d(t):t in E_l} / b_d <= |E_l|/b_d.      (C5)

Indeed take the b_d addresses of Hamming weight <=d. Evaluation
there is triangular with diagonal one in subset order. Every
XOR translate is also an information set: replacing any variable
by 1 minus itself is an involution preserving the degree bound
over every field here. Each translated set therefore contains
at most the indicated rank many points of Z_l. Average its
intersection over all translations. This works also for d=0
and E_l empty.

**Proved one-J guarantee.** Put epsilon=|E|/2^n. Conditional on
Q21's lifting event, every U(z,l) is uniform by translation
invariance. Hence the expected final error fraction after the
XOR of all the (C1) readers is at most

    E_J sum_l |Z_l|/2^a <= 2^(a+u) epsilon / b_d.                  (C6)

This needs no independence of the different l or the errors.
If the right side is <=2^(-202), Markov gives a passing program
on at least 3/4 of J conditional on the lifting event, and thus
on more than 1/100 unconditionally. There is no guessing of a
spelling or of a favorable location. The success probability of
the algorithm on each such J is one. On an exact cover every
(C1) table is computed exactly on that event. Alternatively one
may apply (C5) directly on (21.1) with no lifting or size charge
for l, if a cover is known on the pooled functions themselves.

For example d=floor(.19 a), d0=floor(.01 a) permit arbitrary
epsilon<=2^(-a/3) eventually at all Q21 dimensions. Indeed
b_d>=2^((H2(.19)-o(1))a), H2(.19)>.70, whereas
1+5/1024-1/3<.68. The lower bound follows by taking the largest
term in the binomial distribution with parameter d/a, where d
is a mode. Thus the original exception set can still have
exponentially many entries. The stronger rank version of (C5)
can help when the exception positions are structured.

## 5. Examples and parameters

* **Many guards in one layer.** A union of arbitrarily many
  affine conditions of codimension <=d0 in the original variables
  gives such a binary F: for each condition take its product of
  affine truth bits for both P and Q, then default to zero with
  the pair (1,0). One may replace the value on each condition by
  a different low-degree function by multiplying Q, charging
  the additional degree and requiring consistency on overlaps.
  Exceptions and a later default are allowed by Section 4.
  The expansion is not charged once per condition.
* **Arbitrary use of active groups.** Let each group be active
  if some polynomial in it is nonzero, of degree <=b. Off E
  suppose at most t groups are active and on each active set S
  the desired value is a polynomial Q_S of degree <=b' there.
  No order or size of the groups is needed by the algorithm.
  Use t+1 layers in decreasing order of active count. For each
  S of that size take all products P of one test from each
  group of S and Q=P Q_S. Nonzero P implies all of S active;
  off earlier layers there are no other active groups. At least
  one product works at every point with that active set. This
  proves the condition at degree t b+b', including the empty
  product. In particular the output need not be a polynomial
  of that degree globally.
* **Odd characteristic.** A binary affine substitution need not
  preserve degree over an odd field. For p=3,5 use instead the
  public list on (C1) of all products of a z monomial of degree
  <=d and a monomial of degree <=d0 in the n actual bits U(z,l).
  Those bits are inexpensive XORs, so this is allowed whenever

      b_d sum_{j<=d0} binom(n,j) <= 2^(.722 a).

  Use a fixed pair of cutoffs per additional field. For instance
  d=0, d0=floor(n/100) fit since n<=3a+2 and H2(.01)<.081.
  This includes the bit indicating a nonzero residue of a sum
  of arbitrary low-degree monomials mod 3 or 5, with a default
  zero layer. For mod 3, the OR of pairs of such tests or any
  Boolean combination on a bounded active count is covered as
  above. A different example is the nonzero test of a large
  mod-3 sum of individual input bits: its degree as a **binary**
  polynomial need not be small. For a direct check on 2^j input
  bits, the coefficient of their product in the binary ANF is
  one: all interior binomial coefficients are even, weight zero
  gives zero and weight 2^j is not divisible by three.

The displayed numerical budgets are conservative. For any
constant gamma>0, the construction also gives a restricted
December B theorem if, separately on each forward and inverse
coordinate, there is a cover of degree o(n), with 2^o(n) layers,
outside an arbitrary fraction <=2^(-gamma n). To see this,
fix 0<alpha<1/2 with H2(alpha)>1-min(gamma/2,1/4), choose a
fixed lambda strictly between H2(alpha) and 1, and use
d=floor(alpha a). Pick positive xi<=1/4 and a positive layer
exponent b* so small that

    lambda+3 b*+5 xi/256 < 1-xi,     5 xi/256 < gamma/4.

Use the product features of the third example in all fields,
choosing a sufficiently small fixed positive linear degree
cutoff on x so that their count is <=2^(lambda a) eventually.
Cap layers at floor(2^(b* a)). These parameters cover the
stated sublinear degrees and layer exponents. Equation (C3)
holds with the new constants, and (C6) is exponentially small
since n>=a. The same candidate is used regardless of which
field or witnesses prove coverage. Uniform rates over a family
are required for a common sufficiently-large cutoff. In this
restricted application it is enough to succeed on the toggles
of Q21 Section 2; no property of unrelated 6a-wire inputs is
invoked. Insert the verified generator into Q21 with beta=0.

### Explicit family without a supplied error promise

Here is a further specialization, with **unrestricted guard
width**. Suppose F is the value of the first matching member
of an ordered list of <=2^(n/65536) affine subspaces of the
n-bit domain, with binary affine output on each member and
an affine default. Neither this list nor any agreement set
is given to the algorithm. Take

    xi=1/4096,     d=floor(.465 a),      d0=floor(n/256)+1,
    feature degree floor(.48 a) in z over F2,
    layer cap floor(2^(a/8192)).

In the utility proof only, omit guards of codimension >floor(n/256).
Each omitted guard contains at most a fraction 2^(-n/256) of the
domain. Their union has fraction <=2^(-(1/256-1/65536)n), and off
that union the shortened list is correct. Take one layer per
surviving guard, plus the default: P is the product of a basis
of its affine truth tests and Q is P times its affine output.
Empty guards can be omitted. This uses degree <=d0 and the
layer cap fits since n<=3a+2. Binary restriction preserves the
degree, and d+d0<=floor(.48 a) eventually.

For the numeric margins H2(.48)<1-1/1024 and H2(.465)>1-1/256.
Indeed 1-H2(1/2-t) is between 2t^2/ln(2) and
2t^2/((1-4t^2)ln(2)) by integrating its second derivative.
Thus the new printed exponent divided by a is at most

    1-1/1024 + 3/8192 + 5/(256*4096) + o(1) < 1-xi.

The base-two log of (C6) is bounded by

    (1/256+5/(256*4096)) a - (1/256-1/65536)n + o(a),

negative by a linear margin since n>=2a eventually. This
proves the required one-J success for this entire family.
In particular all polynomial-size DNFs of affine tests with
arbitrary widths are included. One can try this variant after
the other attempts and still publish only the first verified
candidate, at this fixed xi. Applying Q21 requires that **each**
forward and inverse coordinate qualify. This conclusion covers
every spelling of a qualifying endpoint within the original
polynomial bound; the proof description of F is not used in
selection or printed.

**Optional deterministic consequence.** For this affine-list
family one can avoid even Q21's random lifting losses. Choose
the deterministic routing charts by PS Section 5 with
chi=1/4096. At each stage and direction split the specified
side into parallel h-slices as there. For each requested
coordinate run the same certificate procedure directly on
each h-bit restriction, using h in place of a in the last
display of parameters, and correct **all actual disagreements**
by equality tests. Use the same bank before specializing tags.
For a fixed stage and coordinate those original slices partition
the domain, regardless of which charts were chosen. By (C5)
the total number of repairs for that bank is at most

    2^h |E| / sum_{j<=floor(.465 h)} binom(h,j)
      <= 2^(n - (1/256-1/65536)n + h/256 + o(h)).

Here E is the union of omitted wide guards for this coordinate;
the algorithm never needs E. The total preliminary price is at
most 2^(n-h/1024+3h/8192+o(h)). Both bounds save more than chi h
in the exponent. This is exactly the label interface of PS
Section 5, so the existing deterministic endpoint sorting,
tagged sweep, even repair and fixed padding yield a common
word of length 2^floor((1-chi/200)n) eventually. Every choice
on the qualifying class is a function of public sizes and the
permutation. Verify and use the same public cutoff and fallback
rules as PS on overflow or finite exceptions. In particular this
version has zero comparison gap on the stated class, not merely
a negligible failure probability. It is not a reduction of
arbitrary short words to affine lists.

## 6. Scope

**Proved:** the reduction in Q21 at author-review scope and the
algorithm, length, comparison and restricted utility above. All
programs are evaluated rightmost first with the required full
five-state interpretation. Length/accuracy are checked before
acceptance; the construction is total even if no addresses are
ever removed. Constant tables are handled by (1,0) or (1,1);
an empty residual needs no further pair. The two constant cases
also check that an identically zero pooled function does not
need any inference about its summands.

**Unresolved:** give the one-J candidate a general success proof,
or another generator meeting Q21 Section 1. A concrete open step
for this algorithm is to show that on the required fraction of
injections the surviving (C2) residuals lead to at most 2^(-200)
error after the XOR. There is no derivation here of such coverage,
of the polynomial-pair conditions, or of (C6) from a general
short spelling alone. The examples are sufficient cases, not
additional premises.
