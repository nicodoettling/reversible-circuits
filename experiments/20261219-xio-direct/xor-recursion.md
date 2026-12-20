# Q50. Fixed error and fixed computational gap for one XOR translation

20 December 2026. **Author proof of a conditional reduction. No
publisher yet.** Same [December B](plan.md) target and SC handoff
as [Q48](xor-translation.md). This is an alternative to the
large graph of [Q49](xor-amplify.md). Only a fixed field and a
fixed number of parties per layer are needed. Both starting rates
can be positive constants independent of n. Their concrete values
below are small. The sign of a computational difference is not
assumed uniform over auxiliary values.

## 1. What would suffice

Use h in [n/4,n-3], I,J,M,k of Q48. The aim is still a bounded
poly(N) compiler on any fixed polynomial input bound, with a
fixed positive exponent saving and the complete printed-word
guarantee. No new cryptographic assumption. Use Q48's uniform
local generator R with ordinary comparison gap eta at the
enlarged nonuniform sizes. Let H_0 be (48.3), d>=1 a constant
bounding the binary degrees of H_0 and R at every address.

Let P_0=2^(d_0+1)-1 be the original party count in Q48, with
d_0 the original garbling degree. Choose a fixed positive
multiple m of four with

    P = 2^m-1 >= max(15,2d+1,P_0),    B=P/5.

Use P vertices partitioned into five equal parts of size B;
join each pair of consecutive parts cyclically by every possible
edge. This simple graph is 2B-regular, deleting <=2 vertices
leaves it connected, and every triple contains a nonadjacent
pair. Use one fixed ordering of incident edges per vertex. Let
L be an odd constant large enough that

    exp(-L/8) <= 1/(4P),    C=128 L (P+1)^3.

Set D=2 ceil(log2(n+2)). The following family is specified
without reference to any hidden circuit. Given public M-bit
strings A_0,...,A_(D-1), recursively set

    F_i(v) = H_i(s) + a A_i,                  v=(s,a),
    H_(i+1)(V,u_1,...,u_(2B)) =
        pi(F_i^*(V)) + sum_j R(u_j),          0<=i<D.              (50.1)

Here a is a bit. Use a fixed polynomial basis of the field with
2^m elements, projection pi onto the constant coefficient and
the coordinatewise multilinear lift F_i^* of Q49. All additions
outside the field lift are XOR. Each new generator has ordinary
gap <=eta by replacing its first independent pad, even given
arbitrary **fixed** public parameters.

**Single missing task.** Only for the *last* H_D, seek a bounded
publisher of an address-bit program as in Q48. Public parameters
are fixed before drawing any challenge data. Require some fixed
gamma>0 and length <=M^(1-gamma) up to 2^o(n), and:

* Utility at each address: for independent uniform W and s,
  Pub(W,s,0) disagrees with H_D(s) at that address with
  probability <=1/(4P) over these data and its coins.
* Comparison: for independent uniform s,t put W=H_D(s)+H_D(t).
  Given both s,t and W, the complete law of Pub(W,s,0) versus
  Pub(W,t,1) has gap <=1/(16C) eventually at every nonuniform
  poly(N) size, uniformly in the public parameters.

There is no accuracy requirement for Pub on mode 1. The issued
object may use the stated public column controls of Q48, including
the precomputed local templates, and W-dependent preprocessing.
It knows just its own key and mode. The comparison is averaged
over an ordinary independent pair, not a worst case over keys.
These are goals for an algorithm and proof, **not** hypotheses
about a new cryptographic problem. Section 5 gives the precise
implication if both are met.

The price for constant rates is a slightly wider local rule.
If K_i is the input length, K_(i+1)=m(K_i+1)+2Bk, so
K_D<=k poly(n). All binary degrees stay <=d: field multiplication
of m-bit elements is bilinear over F2, and pi is linear. A
degree-d monomial contributes at most m^d bit monomials per
coordinate after one lift. Each new R contributes constantly
many. Thus the number of specified seed bits and monomials
per output is poly(n) through all D layers, including cancellation
and square reduction. Public instructions for these evaluations
are computable in poly(N). Looking up the required private bits
by their public indices, then combining by the indicated products
and parity, costs k poly(n) whole-product letters. This explains
the available length margin for ordinary evaluation, not privacy.

## 2. A recursive compiler

Starting with the sought Pub, build the issuer for H_i using the
issuer for H_(i+1), in descending order. Given public A_i and
private v, publish F_i(v) by Q49 Section 3 with the graph above
and Shamir degree **two**. Explicitly, in each of L independent
copies choose a quadratic with constant term the bit at each
coordinate of v, with two fresh independent coefficients in the
fixed field. For each nonzero field point r let V_r be the
evaluation vector. Give each edge an independent k-bit seed, and
let s_r be V_r with the incident seeds appended in order. Then

    Y_r=H_(i+1)(s_r),          sum_r Y_r=F_i(v).

Indeed the field degree is at most 2d<=P-1; sum over all nonzero
points and use pi as in Q49. Each s_r is uniform, and any two
nonadjacent vertices have independent uniform keys even for
fixed v. Give each vertex a fresh uniform M-bit public column
A_(i+1), and use the next issuer on its key in mode zero.
XOR readings inside a copy and take majority over copies.
All later public columns are chosen independently for each node,
shared across compiler rows at precisely that node. They and all
their deterministic preprocessing are available in the comparison.
Private coins are not shared across calls. No statement conditional
on a realization of these fresh columns is used.

For each fixed v, address and existing public A's, the error
of an XOR is at most P/(4P)=1/4. The L copies are independent
conditional on these fixed data, so majority has error <=exp(-L/8).
This proves the required next utility, in fact for either mode
and every fixed key. Totalize all programs as in Q47.
Each recursive comparison will hold for any fixed v,v' with
F_i(v)=F_i(v'), using fresh data from that level down. For the
translation comparison for H_i the outer A_i is programmed;
we may hardwire both possible v's and that A_i. For a test
averaging over those public data, every fixed pair is covered.
This inference is not used for a bottom comparison at fixed seeds.

## 3. Quadratic improvement per layer

Let b be the next issuer's comparison gap at the required sizes,
e the ordinary PRG gap there, and Q a positive integer. An
upper bound on the new gap for the fixed equal pair is

    C (e + b^2 + Q^(-1/2)).                                       (50.2)

Here and below costs include the provision of all public columns
and dependent data at the corresponding issuances. First telescope
the L copies one at a time: v and v' are known to the reduction.
Inside one copy, program each public A_(i+1) by Y_r+H_(i+1)(t_r)
using independent fresh t_r. Cost <=P e on either side as in Q49.
Use the same R_r,S_r notation as in (49.3), including all fresh
lower columns of that call as part of the publication.

Expand the product of R's as S plus differences, **stopping at
the third difference** from the left. The terms with zero, one,
or two differences are exactly those in Q49. For every fixed
choice of branch on the differing vertices, delete those vertices;
the complement is connected, and all their evaluations and
internal or incident edge seeds have a common law on v and v'.
The field evaluations at two nonzero points are independent
even if the vertices are adjacent. Any common edge seed is
sampled once. Replace every remaining edge pad by uniform in
both places, as in Q49 Section 4. The remaining outputs are
uniform subject to their sum, with no remaining use of their
original keys. Reversing costs at most 2 P B e per unsigned
term. There are <=1+2P+4 binom(P,2) such terms.

For a third-difference term there is a triple i<j<k. Its three
factors are differences; earlier nonselected factors up to k
are S, and **every later factor is R**, by summing their
expansions. Choose a nonadjacent pair in the triple. Expand
only the third difference into its two alternatives. The two
remaining independent signed factors give the two-record
calculation of Q49 Section 5. Their actual keys are independent
and their programmed pairs have the required joint laws. From
the two supplied ordinary keys, interpolate all quadratics from
the known constants and the two values, fix their disjoint
incident seed sets and sample every other seed. This produces the
context conditional on the two ordinary keys, without needing
either sign. The construction is valid separately for v and v'.
Thus each product with two remaining differences contributes
at most 4(b^2+2/sqrt(Q)) by using Q independent signed suffixes.
There are two expansions per triple and two sides. No dependence
assumption across the entire graph occurs here.

**Constant detail.** The crude bound above for the low terms
with PB edges would be order P^4 e rather than P^3 e. For
each deletion replace only a fixed spanning tree of the connected
complement, leaving all other edge strings as they were. Given
all non-tree data, this already induces a uniform split at
cost <=(P-1)e per side. The non-tree strings inside the complement
can then be discarded, since nothing uses them outside those
outputs. Use this sharper bound in the low terms. Including
both programming costs, summing over triples and multiplying
by L now gives (50.2) with the stated C.

A second, unsquared bound at every layer is

    C (e + b).                                                       (50.3)

Program every column and switch every R to S individually.
For one comparison independently sample the needed other field
evaluations conditional on the given ordinary key by the
one-point version of Q49's interpolation. The remaining seeds
and contexts are generated as above. With all calls marked,
replace just a spanning tree to get the common split, then
reverse. The number of vertex changes and tree replacements
is <=2L(2P+P-1) including programming. This argument never
requires a comparison at a fixed realization of an active
ordinary key or a lower public column.

## 4. Size accounting for amplification

The exponent D=O(log n) does **not** by itself justify nesting
a polynomial test-size enlargement D times. Here are bounds that
avoid that problem. Use Boolean circuit sizes and nonuniform
advice, with extra independent randomness fixed by averaging.
All ordinary generation, conditional sampling, verification of
formats and copying other publications across the entire tree
are bounded by one polynomial A(N), independent of Q:
the number of ordinary nodes is <=(PL+1)^(D+1)=poly(n), with
one bottom call of polynomial cost per leaf. Convert ordinary
bounded auxiliary computations to circuits once. Fixed external
inputs, randomized conditional sampling on supplied keys and
any subsequent public postprocessing are included in A.

For a size S test a sufficient new budget in (50.2) is

    S' <= c0 (Q+1)^2 (S+A(N)),

for some fixed constant c0, and in (50.3) take Q=1. Indeed
one independent signed estimate uses Q direct copies of the
**given circuit** on fresh contexts, plus bounded counts and
a threshold. A hardwired chosen prefix is just data. No step
needs a simulation of a circuit from its universal description
or a squaring of S. Use the same budget for the auxiliary
generator tests, enlarged by A if necessary. Multiplying the
bounds after adding A at each step costs at most

    (S_initial+A) (2c0+2)^D product_layers (Q+1)^2.

Fix any integer c>=1 as the desired final decay power; it is
not a compiler parameter. Use (50.2) on the deepest

    j0 = ceil(log2((c+4)n))

levels, which is <=D eventually. Number these in order from
the bottom by j=1,...,j0 and put

    a_j = 2^(-2^j)/(4C)        (also for j=0),
    Q_j = ceil((4C/a_j)^2).

Take (50.3) on the rest. Since sum_j log Q_j=O_c(n), the
preceding size bound is poly(N) for each c. Thus the hypothesis
at the leaves covers every needed test, and the maximum ordinary
generator gap e is eventually <=a_(j0)/(4C) since a_(j0) is
inverse polynomial in N at fixed c. This is only invoking
negligibility at a predetermined polynomial size, not selecting
a size depending on a measured security threshold.

At the bottom 1/(16C)<=a_0. If the preceding gap is <=a_(j-1)
then C a_(j-1)^2=a_j/4, and the two other terms in (50.2)
cost <=a_j/4 each. Induct. At j0 the gap is <=N^(-(c+4)).
All remaining multipliers cost at most (D+1) C^(D+1)=poly(n),
with similarly small generator terms. The final bound is <=N^(-c)
eventually for every c, and therefore negligible in N.

## 5. Handoff

The recursive algorithm now meets Q48's comparison for H_0. Its
ordinary error is <=1/(4P) <= 1/(4P_0), which supplies the
fixed slack required by Q48.
on negligibility. There is no assumption about agreement of
the marked branch inside an intermediate security experiment.

Total extra Boolean depth on top of a bottom reading is O(D)
at fixed m,L. Including relabeling, XOR, majority and repeated
uses, total whole-product length grows by at most poly(n).
Public lookup choices grow by at most poly(n) as well, and
all shared public columns at a node are regenerated consistently
in every other row, exactly as Q49 Section 6. Q48 yields
SC for any fixed saving below gamma/2, plus its separate
ordinary generator and downstream dependencies. The exact
verification and fallback are at the final SC end only, not
inside a signed expansion. All other bounded-time and small
size conventions are retained.

**Gap.** The recursive part does not construct its leaves. It
shows that sufficiently small *constant* error and comparison
gap for the single independent-pair experiment at the last
layer suffice. This differs from assuming security at all
levels or obtaining a negligible local gap. A solution must
still produce the short leaf program and prove those two
estimates from eligible premises.
