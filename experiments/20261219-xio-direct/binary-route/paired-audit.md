# Q73 audit; a one-key simulator and a balancing protocol

20 December 2026. **Keep, conditional proof; no full issuer.**
[Checkpoint](paired-checkpoint.md), [Q73](../paired-probes.md),
[December B](../plan.md). N=2^n, rightmost first. Sections 2-6
give a different sufficient goal for unrestricted SC. In it a
simulator can generate the **entire public environment** as it
likes given a single target table. No marked algorithm, translation
input, test-chosen key, or prescribed format for simulated masks.
Only one uniform key in the comparison. A small **constant times
the random-address advantage** suffices as the gap. This variant
uses the ordinary independent local generator of Q9. It does not
give that rate for the unchanged Q73 task.

The new steps are (i) charge a verified clear fallback to the
one-key gap, (ii) work with an intermediate **signed** simulator,
and (iii) keep just **one** balancing output when using that
simulator many times. In particular (iii) avoids multiplying
polynomial coefficients at a growing number of positions.

## 1. Q73 review

**No blocking issue found.** Specific checks on the shared context:

* Lines 29-76. After the four independent replacements, conditional
  on the affine maps and permutations, a chosen cell is uniform
  and different m use disjoint cells. Pairwise independence of
  evaluations of a,d follows from the augmented rows even with a
  constant output coordinate realized on a particular tape. Use
  the unconditional law when taking these probabilities. The
  single-address centering is exact by the independent permutations
  under ideal sampling. Keep the stated rounding loss.
* Lines 115-172. Fix the switch **index**, not a name selected
  for use. The scheduled digit is a uniform affine bit on m even
  for a constant letter (use identical choices). Its coefficient
  string from a supplied A or B probe fixes that digit on the
  entire copy, including all letters querying it. The supplied
  d fixes all rows of precisely its trial. For B recover the two
  original shared permutation variables by left multiplying by
  P_l(c); carry over their supplied seed variables, and sample
  the other two A slots independently. The conditional law is
  exact since each left translation preserves uniform measure,
  even for equal choices. For B0 neither map is prescribed. Use
  that call's first key for every occurrence of the specified
  boundary vertex, including B and the cyclic alias if applicable.
  At T=2 the two boundaries are still distinct. Draw D independently,
  recompute representatives after the maps, and include unused
  copies. Hardwiring a previously successful representative could
  destroy the independent-operand law.
* Lines 174-199. Each padded column is programmed before using
  its new pad key. Give all other rows at the switched position
  the **supplied** W and public bank tape; regenerate the other
  programmed columns using the completed joint variables even
  when the same boundary key is used. There are 4TV boundary
  seed variables, and 4+2+4 per trial (the shared slots are
  not two further draws). This gives exactly the stated a_*.
  The ideal independent variables are indexed by draws, not
  by the realized strings. All the indicated ordinary hybrids
  use only outputs of the changed private seed after switching.
* Lines 201-213. Q_l P_l=P'_l Q_(l-1), so Q_T=1 for equal
  products. Conditional on the public data, couple the uniform
  colors, **not** pre-replacement seeds or a single permutation
  per slot across all addresses. On U the transformed second
  probe is (P'_l)^(-1) times the transformed first; off U the
  two uniforms remain independent. Rotate the B0 probe as well.
  Thus each equality column at all m is fixed, including unused
  positions. No private slot permutation needs to be public.
  Common marked tapes and all other rows then couple exactly.
  Telescoping costs 2 I n^2 a_* plus rounding. This argument
  needs no test given a hidden color or conditioned on success.

The singleton/error constants also fit: delta^2/1600-1/H
>=delta^2/4000, and 10^9/(32*10^6)>30. The cost uses the
reindexed **common** U flags, not one table per row. As in
[the Q72 check](five-audit.md) Section 1 the end of the hybrid
can equivalently be simulated from one row's true answers by
using canonical products in the ideal equality calculation.

## 2. A different sufficient channel

Use the frame records of [frame-stream](frame-stream.md) Sections
2-3, not its conditional issuance in Section 4. To avoid a name
collision write J0 for the next power of two >=J n^2 and E for
the number of scalar records, padded to a power of two; E=2^o(n).
Put M=E J0. Let R be Q9's ordinary Boolean local generator to J0
bits, with seed length k=2^floor(b/2), binary degree <=d0 constant.
Write Rbar for E independent copies concatenated. Any further
ordinary pads below are obtained by fresh independent draws of
the same allowed family with the necessary fixed compositions.

Here are the public parameters of the single key, quite independent
of the private formulas. Set

    d=2d0,  t0=ceil(log2(n+2)),  P0=7(2^(d t0+1)-1).
    U(v) = Rbar(x) Rbar(y) + sum_(i=1..P0-1) Rbar(u_i),
    v=(x,y,u_1,...,u_(P0-1)).

Products are entrywise and sums XOR. U has degree <=d; its
ordinary gap on uniform input is negligible by one fresh pad.
For the inner graph use [Q49](../xor-amplify.md) Sections 1-2:

    m=ceil(log2(n+1)), P=2^m-1, D=1024 d^2,
    t=floor((P-1)/d), l=floor(t/4), r=floor(l/(2D+1)).

Use its fixed field basis over F2, projection pi on the
constant coefficient, and coordinatewise squarefree multilinear
lift U* to the field of size P+1. Define one stream

    H(s)=pi(U*(V)) + sum_(j=1..2D) Rbar(p_j).

A uniform s consists of one independent uniform field element
per bit of v and 2D independent pad keys. Take A the **sparse**
code of [Q65](../packet-code.md) on M bits with fixed rational
0<alpha<=1/8, packet parameter delta/2 and rho=delta/32.
For explicit dyadic delta inverse polynomial in n or larger,
its length M' is <=M^(1+alpha+o(1)).
With one additional ordinary M'-bit pad R' put

    X(s,u)=A H(s)+R'(u).

**Missing channel.** One sampler draws a public tape and bank
independently of its input; given them and a uniform key (s,u)
the honest algorithm produces a private program. The common tape
and bank are reused across rows at that position, and independent
at different calls. Require:

1. Mean sign of agreement with X at one uniform address >=delta,
   averaging everything including the key.
2. There is a bounded poly(N) sampler Sim(X) of the entire
   publication, including bank, tape and program, given only X.
   Compare the real and simulated publications **given (s,u)**
   at gap <=c_d delta eventually at every enlarged nonuniform
   poly(N) size. Sim may choose its tape depending on X.

Require the Q73 packed option budget M^(1-gamma) 2^o(n), fixed
gamma>0, legal bounded programs and poly(N) work. Sim is a goal
to implement, not an oracle. A Q73-style programmed-column switch
for X would suffice: program by X plus a fresh ordinary pad and
let Sim draw that pad key and run the marked side. The converse
is not required. In particular Sim need not have paddable or
invertible outputs. The constants below specify c_d>0. As in
Q66, even X has a short unprotected evaluator: scan the at most
M^(2 alpha) terms with public indices, using the next paragraph
per term, at total M^(1/2+2 alpha+o(1)) cost.

## 3. Verified fallback gives perfect readings

First obtain a channel on s reading H(s) **exactly**, with a
sampler from H(s) at arbitrarily small fixed gap b0. The comparison
still gives the key s. The clear fallback has packed cost
M^(1/2+o(1)): a coordinate of the lift uses poly(n) terms and
poly(n) selected input bits, since the base degree and local
arities are constant, and there are poly(n) additive pads.
Products of at most d field elements can be expanded into
poly(n) binary monomials with public coefficients. Scan the
O(E k poly(n)) key bits at the indicated public indices, then
use the bounded-degree products and linear parity rule. Keep
the fallback slot at fixed price, filling it by zeros on success.

Let b1=c_d delta. For fixed s let p(s) be the mean sign in
item 1 with fresh u and all other randomness. Let a be the
mean sign of Sim(X) against uniform X. For every efficient
sign test of s,

    |E test(s) (p(s)-a)| <= 2(b1+eta'),

where eta' is the ordinary gap of R'. Indeed switch the whole
publication, then u is used only via X, and translating a
fresh uniform pad gives uniform X. In particular a>=3 delta/4
eventually for small c_d. Estimating both means with N^2 fresh
known-input samples in the proof and choosing the sign of the
difference gives E |p(s)-a| <=2(b1+eta')+4/N: a wrong sign
costs at most twice the sum of absolute estimation errors. Thus
Pr[p(s)<delta/2] <=8 c_d+o(1). This is the Q64 mean argument;
no conditional security assumption is made.

Take L=ceil(log2(8/b0)), K=ceil(4 L/delta) independent attempts at fixed s
using fresh private u. Correct each received word by adding
R'(u), at a clear cost M^(1/2+o(1)) using Q9's local generator.
For simulation given H(s), draw u the same way, compute X, run
Sim, and apply the same correction. The printed correction can
even include its seed since the one-call comparison supplies it.
Do **not** include that seed in the preceding mean calculation.
Use the first corrected word of actual correlation >=delta/4
with A H(s), evaluated exhaustively. On p(s)>=delta/2 each
attempt qualifies with probability >=delta/4, so all miss with
probability <=b0/8. Keep all K calls, not just the successful
one. Use a private selection flag of the fixed layout.

**Private packet choice with public queries.** Mark packets of
the chosen word of actual correlation >=delta/8. Their density
g is >=delta/8 by averaging. These sets can depend on the row!
Write d'=2^floor(alpha log2 M), T'=M/d' for the group count.
By Q65 Section 2 the fractions of good incidences at the T'
groups have mean g and variance <=lambda^2 g(1-g), with
lambda^2<=64(log2 M+1)/d'. Thus at most 4 lambda^2 T'/g groups
have fraction below g/2. Draw ceil(64 n^2/delta) independent
uniform indices in the Q65 shift multiset, shared across all
groups and rows **after** the publication trials. Except with
probability <=T' exp(-4n^2), each other group has a good
candidate. Store the first good candidate number privately per
group, with a sentinel; store the bits of sentinel groups by
indexed exceptions capped at ceil(32 lambda^2 M/delta) entries
(use the stated public upper bound on lambda^2). On overflow
fall back. These lists cost M^(1-alpha+o(1)) including indices.

Run all public candidate queries, not a row-dependent reindexing.
Each query uses the prescribed shift, hence both its packet and
the position of that incidence in the packet are public functions
of the requested bit. Select by the private group scan. Decode
with poly(n) fresh common anchor locations independent of the
calls and assignments, including the private true anchor values
for every packet. As in Q67 Section 2, the vote fails at a
requested covered position with probability exp(-Omega(n^2))
by taking at least 128 n^2/rho anchors. Verify at all M positions.
On no success or any failed check use the clear program. The
simulator uses the same postprocessing on H(s) but a dummy
instead of the clear fallback. Replace the fallback by the
dummy **first**, charging the real probability, then switch the
K calls. Thus the channel gap is at most

    8 c_d + b0/8 + K c_d delta + o(1) <= b0

if e.g. c_d=b0/(64(10+4L)). The simulator can compute the
assignments and anchor values given H(s), without synthesizing
the fallback. The decoder above the scans has 2^o(n) physical
overhead by Q65. Scan all K attempts
with private enables, never reindex common columns by a private
choice. This yields price M^(1-g') 2^o(n), g'=min(gamma,alpha).

## 4. A signed simulator with polynomial cost

For **any fixed** v issue U(v) by the Q49 graph, with no
translation. Evaluate independent random polynomials of degree
<=t with the bits of v as constants over the field at all P
nonzero points. Each vertex receives its evaluations and the
2D incident edge seeds, each edge instance sampled independently
and used at its two ends. Its table is H(s_i). These XOR to
U(v) since dt<P, pi preserves binary constants and the pads
cancel. Use the Section 3 channel independently per vertex.
There is no accuracy amplification at this step: it is exact.

Write O_i for that channel, S_i for its sampler on H(s_i),
Delta_i=O_i-S_i. In the formal product expansion keep the
terms with <=l differences, expanding those differences into
their two unsigned branches with signs. For each such term use
Q49 Section 4's small-set simulation: expose the complement of
the largest component after deleting the difference vertices,
of size <=t. Sample the exposed keys by uniform evaluations and
independent edge variables with the required aliases. In the
large component only S_i are needed; replace a spanning tree
of its pad streams by uniform and sample its H values uniformly
subject to their XOR being U(v) plus the exposed sum. This
needs only U(v); the masks internal to this component are not
used by any exposed key. Each unsigned change costs poly(N)
times a negligible ordinary gap. Denote the resulting signed
sum by S*(U(v)). It is defined on **every** M-bit table, not
only realizable ones. It has <=3^P<=N^4 ordinary sampler terms
with signs, each of bounded polynomial cost. It is not a
probability sampler and will never be run by the compiler.

For each omitted term there are r mutually nonadjacent difference
vertices. Their inputs are independent uniform. Given these
inputs, fill the other polynomial evaluations by conditional
interpolation and the other edge seeds independently. This
does not depend on which channel is selected at any of the r
vertices. The Q49 Sections 4-5 signed product bound therefore
applies directly to the single-key experiments of Section 3.
Concretely, the expectation with a fair sign per channel costs
<=b0^r+r N^(-20), by estimating the original signed suffix,
clipping at its bound, then using the next comparison. Restoring
the factors of two and counting unsigned branches costs in all

    3^P (b0^r + r N^(-20)).

Take nu=1/(6d(2D+1)), so r>=nu P eventually, and
b0=2^(-10/nu). Since n<=P<=2n+1 this is <=N^(-7) eventually.
Thus, for fixed v, the true channel O*(v) and signed S*(U(v))
differ by <=N^(-5) on any [0,1] efficient test eventually,
uniformly at enlarged polynomial sizes. Both the finite gap
and the polynomial **absolute cost** of S* matter below.

## 5. One accumulator, not a product of signed samplers

Suppose the desired record vector is the XOR of seven products
Rbar(x_j) Rbar(y_j). Fixed public corrections are permitted.
Use seven groups each of 2^(d t0+1)-1 vertices on a complete
graph on P0 vertices. In each group share its pair of private
input vectors by a random degree <=t0 binary multilinear
polynomial with that constant, at all nonzero binary points of
dimension d t0+1. Use independent coefficient vectors across
groups. Any t0 evaluations are uniform independent conditional
on the parent: isolate a point from zero and all other selected
points by multiplying <=t0 affine factors. The sums of the
products are correct by the full-cube degree bound. Give each
edge an independent Rbar seed, used at both ends in the P0-1
pad slots of U. Run O* at each vertex, independently given all
keys, and XOR. Write U_i=U(v_i) and B for their total.

Here is the crucial bound. The complete publication has negligible
gap on any two fixed parent lists with the same B. More precisely
we can transfer each retained term using B alone. Do not start
by multiplying P0 copies of S*: their absolute cost could be
superpolynomial. Fix a desired power N^(-c) in the proof, and a
constant q with 5q>c+10. Write Delta(v)=O*(v)-S*(U(v)).
Maintain at most one accumulator S*(X), using this expansion:

1. In order, write O*=Delta+S* until the first S* (the root a).
   Record earlier differences as exposed. Initialize X=U_a.
2. At every later vertex j write O*(v_j)=Delta(v_j)+S*(U_j).
   The first branch is exposed and leaves X unchanged. In the
   second branch replace the fresh edge (a,j) by a uniform
   stream. The only two uses of that stream are in X and U_j:
   neither root nor j is exposed. Previously absorbed vertices
   no longer have channels on their old keys. Conditional on
   all other data the two arguments now form a uniform split
   of X+U_j, in which that edge cancels. Draw a fresh independent
   uniform key w_j and use U(w_j) for the j part, translating the
   root part accordingly. This second change is an ordinary
   fresh U comparison. Explicitly, now set

       X <- X + U_j + U(w_j).

   Use the **old** X and U_j in that sum. The two comparisons
   only require the supplied output strings at their respective
   steps; w_j need not be used by a channel until afterwards.
3. Write S*(U(w_j))=O*(w_j)-Delta(w_j). Keep the first as a
   genuine channel at a fresh independent key, and record the
   second as a fresh difference, with its sign. Neither branch
   exposes v_j. Stop a term at q differences of either kind,
   leaving unvisited channels real.

At each rewrite at most q differences and two S* factors occur.
Expanding them costs at most (1+N^4)^(q+2), a fixed polynomial.
The number of visited terms is poly(P0)^O(q): except for a
difference there is just one continuing choice. Thus the ordinary
hybrid costs are negligible. Conditional on the sampled data in
a stopped term the q differences have fixed keys and independent
channel randomness. Their product costs O_q(N^(-5q)) plus any
desired inverse-power slack. For precision, integrate the last
q-1 differences at each fixed first transcript; by induction
the signed value lies in [-a,a]. Estimate it by direct sampling
of the <=(1+N^4)^(q-1) unsigned branches to mean absolute error
N^(-D') at any fixed D'. Clip to that interval and scale to
[0,1]. Applying the first comparison costs <=2a N^(-5) plus
O((1+N^4) N^(-D')) for integration and rounding error. Use e.g.
D'=10q+c+30. The base is the fixed-input bound of Section 4.
All these tests have polynomial size for each fixed c. The one
possible accumulator adds at most N^4, so stopped costs summed
over the poly(n)^O(q) terms are o(N^(-c)).

In a completed term let A be the old exposed vertices, and J'
the absorbed ones. Eventually q<t0, so a root exists and the
exposed shares and incident edge seeds have a parent-independent
joint law. The final accumulator argument is exactly

    X = B + sum_(i in A) U_i + sum_(j in J') U(w_j).

Draw the exposed data once with prescribed edge aliases and the
fresh keys independently. This realizes the entire term from B,
including any fresh signed branches, at polynomial cost per
expanded term. In particular the unexposed shares do not occur.
The proof cutoff q never enters the algorithm. The procedure
works for arbitrarily large fixed c, unlike paying once for the
inverse-power signed comparison of Section 4 at every root.

## 6. Handoff and limits

Use [frame-stream](frame-stream.md) Sections 2-3. Each record
entry is a sum of <=7 products of R streams. Fill to seven by
dummy pairs of zero-seed arguments: each added term is the
known R(0), so include the public parity correction as appropriate.
The number of terms is fixed by the public schedule. Concatenate
across E records for each term to obtain exactly the seven pairs
above; shared arguments and public address seeds are allowed.
This keeps a **single** expansion of Section 5 for the entire
row. In each completed term only B is needed. Replace the private
frame and inactive-mask streams there by uniform; the relabeling
of frame-stream Section 3 then gives identical laws for equal
sources. Public name seeds are kept. Other rows are regenerated
from their own data with the shared public tapes and banks of the
current channels; in particular each channel includes the entire
public field, not a private response conditioned on a fixed bank.
Take c larger by two for the row telescope. All generation and
ordinary gap charges are polynomial in N at each fixed c.

Both graphs have poly(n) vertices. The only honest issuers are
the Section 3 calls; their outputs are verified, and votes,
linear sums, record decoding and fixed controls incur 2^o(n)
overhead. Precompose public option columns by the public address
and offset maps and apply [paired columns](public.md) Section 6.
The scalar length is 2^(h-g' b+o(n)); take any final saving below
g'/2 with standard exact verification, padding, fallback and
finite conventions. Frame coverage and name failures have the
negligible bounds of frame-stream. The array and outer inputs
remain separate.

**First open step.** Implement the real and simulated one-key
channel of Section 2 at subtable price. In particular the proof
does not obtain simulation of the complete public bank from the
ordinary generator premise. Nor is the allowed average comparison
in Section 2 being inferred from separate per-address comparisons.
The contribution is a different sufficient target and explicit
protocol for using it, not an issuer meeting Q73 as written.
