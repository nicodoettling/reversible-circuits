# Q217. A resampling algorithm on the original wires

21 December, 146675c with direct drafts. [Contract](plan.md),
[earlier lifted path](review-q9-q11/local-path.md) Sections 5-7,
[semantic transfers](return-path.md) Sections 3-4,
[probe](component-probes.md), [route](sparse-routes.md).
**New candidate. Unconditional connectivity of the required
starts, exact implementation, amplification, entropy and layer
bounds. No proved comparison at the required time.**

The private input is a positive NOT/CNOT/Toffoli word on n wires
(distinct wires, unordered controls, rightmost gate first), of
any fixed polynomial length bound s(n). Set N=2^n. Use the actual
spelling, also for the reverse orientation. Never search for one
from the table. The target is exact recompilation on every tape,
same wires, bounded poly(N) generation, fixed length
Theta(N^(1-epsilon)), epsilon>0 constant. Compare all output
symbols given both equivalent inputs even at unequal lengths,
for nonuniform poly(N) tests and poly(N) fresh calls with
negligible gap in N. The proposed sufficient bound is statistical.

This walk is **not** on transposition identity bridges. Its
two-letter resampling is exact on its own alphabet. In particular
there is no assumed mixing statement for a symmetric group, and
no proposal to sample a uniform gate realization of P. A short
path can use both spellings in the proof. Only the walk starting
at one of them must be implemented.

## 1. A fixed alphabet and a circuit which can be wrapped again

Write a point as (u,z) with z the final three bits indexed 0 to 7.
Let C be any word acting on each u by either identity or
(0 1 2) on z. These choices may be arbitrary. Take T to act on
every row by (0 1)(3 4). Then T C T = C^(-1), and hence

    C^(-1) T C T = C^(-2) = C.                                 (217.1)

This is the reason for using a triple rather than the bit
function represented as a lone swap. **After an arbitrary
product-preserving walk on the spelling, (217.1) still holds.**
No decoder is needed between successive walks.

For n>=4 use this finite alphabet of distinct permutation
tables on n wires, merging duplicate tables with fixed ties:

* Blank I and all elementary positive gates.
* For every binary prefix a of the first n-3 bits, T_a acts
  by T only in rows starting with a. Include the empty prefix.
* Every double swap on four distinct n-bit points, with all
  other points fixed.

Write A for its size, bounded by 1+O(n^3)+2^(n-2)+3 binom(N,4).
Every symbol has a canonical positive implementation of length
poly(n). In fact a fixed double swap is two triples and a prefix
marker is the same two prefix-controlled triples on the prefix
and the last three bits, ignoring the intervening bits. Apply
[Q24 Section 1](orbit-copies.md) on that register of size >=3.
An explicit polynomial bound B(n) can also be taken as the
maximum length of the constructed alphabet expansions, with a
minimum of 1. All alphabet tables and products, including the
partition of the A^2 pairs by their exact permutation product,
can be made in bounded poly(N) work.

Fix a maximum ordinary word length m >=1 for this round. For
each eligible C with spelling W of length <=m, start a line of

    l = 8(n+1)(m+1)

slots with W^(-1) T W, padding on the right by I. Hold the
last T of (217.1) outside the line. A step chooses a uniform
position i in 1,...,l-1 and replaces the pair by a uniform
ordered pair of alphabet symbols with the same product. All
other slots stay fixed. There is no cyclic seam and no added
hold. Each local operator is an orthogonal projection with
respect to counting measure. The line law is symmetric and
positive semidefinite, with uniform stationary measure on
each component. We need make **no** assertion about the
number of components within a full product fiber.

After a fixed number of steps expand the symbols canonically
and append the held T. The result is a new ordinary word for
the SAME C, of length <=(l+1) B(n). There are no extra wires.
For implementation use capped rejection with (n+1)^2 attempts
per integer choice from the next power of two, charging the
negligible probability of any exhaustion over poly(N) calls.
A failed step may simply keep the current line. The proof
uses the ideal kernel and this coupling, not reversibility
of a silently altered sampling law.

## 2. A path inside the line, without extra work wires

For any two ordinary words W,V of length <=m implementing
the same permutation (here even the special shape of C is
unnecessary), the two lines are connected by at most

    L = 100 N (l+1)^3                                           (217.2)

two-letter replacements. The very same walk, independent
of these words, permits all the required moves.

Perform a depth-first traversal changing W^(-1) T_a W to
V^(-1) T_a V. Split T_a into T_(a0) T_(a1). Between them
insert W W^(-1) from cancelling pairs, outside letters first,
so that there are two child conjugates. Change first the
left child, then the right. Cancel V V^(-1) between them and
fold the markers. At a leaf the marker is a double swap D.
Reduce W^(-1) D W by moving each elementary g across the
current double swap by

    g D  <->  (g D g^(-1)) g,

then cancelling the two adjacent g. The new double swap
is a single alphabet letter. End at the canonical letter
for W^(-1) D W. This same letter ends the reduction on V;
reverse that path. The identity of actions is used **only**
at this meeting. No table of an arbitrary intermediate
permutation has to be represented by one letter.

For a fixed-slot proof, split uses T_a I, insertion uses I I,
and cancellation and fold are their inverses. Slide blanks
by swapping with a neighboring symbol. At most one waiting
child of length <=2m+1 per ancestor, and at most two such
fragments plus two blanks locally, are needed. This fits l
even while inserting. There are <N nodes, each requiring
<=8(m+1) non-slide edits. Gathering the blanks and restoring
the packed order between edits uses <=2 l^2 slides per edit;
the stated bound has slack. All edits are chosen from the
exact heat-bath fibers. Every intermediate word, expanded
with the final T, computes C for inputs of Section 1. The
path and all tables cost poly(N,m) to construct given both
starting words. In contrast with Q140 there is no pair of
blocks of unspecified syntax to reprint, and in contrast
with the lifted route no auxiliary wires appear in the walk.

## 3. Only a modest root comparison is necessary

Let m_0 bound the Q134 probe length for the input size s,
including affine relabelings as explained below. It is
(s+poly(n)) 2^O(sqrt(n) log(n+2)), with public effective
constants or a generous fixed asymptotic upper bound such
as 2^ceil(n^(3/4)) after an eventual threshold. Define

    h=ceil(log2(n+2)),     m_(j+1)=(l_j+1) B(n),

with l_j computed from m_j. The maximum length through h
applications is 2^o(n), since each factor is poly(n).
A sufficient quantitative lemma is the following.

**Root comparison (open).** For some common polynomial bound
on steps, at each of these h sizes, for any C of Section 1
and any two spellings W,V of C within the current bound, the
laws after one round (including canonical expansion and final
T) have TV distance <=N^(-c) for some fixed c>0. It is enough
to prove this for the actual reached inputs in a coupling.
A bound on the unexpanded lines suffices. There is no claim
about all pairs of arbitrary states of a component.

Indeed, couple the first round maximally and use equal coins
ever after meeting. On nonmeeting both results are still
ordinary spellings of the same C, regardless of syntax. Thus
the final gap is <=N^(-c h) plus negligible draw exhaustion,
negligible in N. This is not a computational-to-statistical
conversion. A constant gap such as 1/2 is NOT enough for
this number of rounds. We do not apply the global assembly
h times.

To return to P use the singleton case of [Q185](sparse-routes.md)
Sections 1-4 with alpha=1/64: F=V=P and G=P^(-1), i.e. the
forward, selecting and backward maps are exact. At every
requested bit and injective affine substitution Q134 makes
the specified conditional triple from the actual source or
its reverse. By an affine map on the r>=3 local bits, send
the ordered labels to 0,1,2 with the other r-3 bits zero
and permute the last three bits into position. This exists
because two distinct nonzero binary differences are linearly
independent. The extra local bits are now part of u. On the
other values of those bits the triple is off. This is exactly
Section 1. Apply h rounds and undo the fixed relabeling.
Its literal price is still 2^o(n), less than N^(1/2-2 alpha)
eventually for either orientation. One can abort the proposed
construction on a price overrun at any size.

Make each requested reader afresh with both inputs fixed in
the proof. Include every copy actually printed, not just
addresswise evaluations. The prior charts, masks, tables and
history of already equal readers can use identical randomness.
All reader requests use the same common history and the table,
with private syntax only for Q134 before the iteration. At
most poly(N) readers are needed by Q185. Charge the first
coupling mismatch by a union bound, also over poly(N) complete
calls. The remaining selection, affine substitutions, sorting
and assembly are common processing; all required bit functions
are exact. Use Q185's verified sparse repair, positive padding,
finite conventions and padded-source fallback on failure at
either honest endpoint. The inherited length is
2^floor((1-alpha/20000)n) eventually, with every tape correct.
At n=1 respect the separate parity convention. This depends on
Q134, Q185, Q110 and Q24 including their recorded assembly
dependencies, not a new verification of that entire stack.

## 4. A quantitative alternative to a gap on every component

The next sufficient estimate can ignore components containing
no initializations. More importantly it concerns the entropy of
**the random transformation**, not of the state at one input.
All logarithms of probabilities in this section are natural.

Fix the component O of one initial line. Implement a step as
a random permutation G on O: choose the site and, for every
possible adjacent product, choose an independent uniform cyclic
shift on a canonically ordered list of pairs giving that product.
Use that shift whenever the corresponding product occurs at
that site, independent of all exterior symbols. This is a
bijection and gives exactly the Section 1 transition at each
state. No need to list O for this implementation.

Let G_1,...,G_t be independent such choices, F_t=G_t ... G_1
as an action on O, F_0 the identity, and H_t its entropy.
Let D=(l-1)A^2. For any one permissible pair rewrite x to y
in O, both G x=x and G x=y have probability >=1/D.
We claim that for t>=1

    TV(K^(t-1)(x,.), K^(t-1)(y,.)) <= sqrt(2 D H_t/t).        (217.3)

Indeed H_j-H_(j-1)=I(G_1;F_j) by conditioning on the first
permutation and composing on the right. This is nonincreasing
in j by the Markov property of successive random products,
so at j=t it is at most H_t/t. Project F_t to F_t x, and
G_1 to G_1 x. The resulting mutual information is the mean
over z=G_1 x of relative entropy of K^(t-1)(z,.) to K^t(x,.).
For completeness relative entropy is at least twice squared
TV: partition at the subset of positive mass differences, use
convexity of u log u within both parts, and use that binary
relative entropy in its first argument has second derivative
1/(u(1-u))>=4 with its minimum zero at the second argument.
Use both z=x and z=y terms and the triangle inequality (or
each term separately). This gives (217.3).

In particular a sufficient bound at a public t=poly(N) for
every required size and initial component is

    H_t <= t/(2 D L^2 N^2).                                   (217.4)

With t-1 steps the distance between the two initial lines is
then <=1/N by (217.2). This needs neither a stationary sample
nor a diameter bound for all states of O. Contrapositively if
the initial-line distance is >1/N after t-1 steps, the action
at t has more than exp(t/(2 D L^2 N^2)) distinct possibilities
on this component alone. The conditional implication uses the
actual random maps, not a fictitious homomorphism from a
schedule of state-specific choices.

For instance if the groups induced by the local shifts on
these components admit faithful actions of degree poly(N), or
even just have log order poly(N), one can take t polynomial
large enough. More generally a small entropy rate at one such
scale suffices. **Not proved.** The state count <=A^l gives
log |O|<=l log A. It gives no such bound on log |Sym(O)|,
and using the entropy of one evaluated line in place of H_t
would invalidate the conditional entropy equality. In
particular listing only the states along the two-word path
does not give a closed action.

## 5. What can be reused from the identity-bridge work

Adapt the projection argument of [parallel Hurwitz layers](
../20261015-134144-parallel-hurwitz-layers/proof.md) Section 4.
That experiment has cyclic matchings, ternary Hurwitz updates
and transposition alphabets. Here the line has no wraparound,
the local operators are projections, and a different proof is
given below to avoid importing any transposition classification.
In particular its all-length conjecture is not a dependency.

Let P_i denote the exact two-slot averaging projection on O.
The restricted uniform measure indeed conditions uniformly on
the entire local fiber, since each pair replacement is an
allowed move. Projections on disjoint pairs commute. Put

    K=sum_i P_i/(l-1),     A0=product_{i odd} P_i,
    B0=product_{i even} P_i,     Klay=(A0+B0)/2.

Klay is an alternative sampler: independently refresh all
disjoint pairs of one uniformly chosen parity. Both kernels
have the same components since every other updated pair
can stay fixed with positive probability, and each layer
is a sequence of legal edits. Both are positive semidefinite.
On a nonsingleton component let gamma be the ordinary spectral
gap of K, lambda=(l-1) gamma. Then

    min(lambda,1)/20 <= gap(Klay) <= lambda/2.                 (217.5)

For the upper bound, I-A0 <= sum_(odd i) (I-P_i) by simultaneous
diagonalization, and similarly for B0. Test at a first nonconstant
eigenvector of K. For the lower bound start with mean-zero f,
apply all odd projections and then all even ones, and let
u=B0 A0 f. For each applied projection let d_j be the norm
of the change it made. Pythagoras gives

    sum_j d_j^2 = ||f||^2-||u||^2.

Every even constraint is now exact. An odd i was exact after
the odd layer. During the even layer a disjoint projection can
only decrease ||(I-P_i) current|| by commutation. A neighboring
one increases it by at most d_j. There are at most two such
neighbors, each charged at most twice over i. Hence

    lambda ||u||^2 <= sum_i ||(I-P_i)u||^2 <= 4 sum_j d_j^2.

Thus ||B0 A0|| on mean-zero vectors is at most
r0=(1+lambda/4)^(-1/2). On this space use the row operator
(a,b) -> a+b on the two projection images. Its squared norm
is <=1+r0 by the inner product bound between those images.
Its product with its adjoint is A0+B0. This gives
gap(Klay)>=(1-r0)/2>=lambda/(4(4+lambda)), as claimed.

A uniform inverse-polynomial-in-N bound on gamma at the
relevant sizes would of course suffice: L2 contraction from
a state costs at most sqrt(|O|) upfront, with polynomial log,
and (217.5) would also apply. No such bound follows here.
Nor is (217.5) itself a worst-start comparison between **two**
heat kernels at a fixed time. Section 4 and Section 5 are
different sufficient routes, not successive implications.

## 6. Status

The [independent spatial proposal](
discovery-resume/spatial-issuer-checkpoint.md) also uses a
dyadic path of double swaps. It starts with a conjugate of
a bit translation. Here (217.1) makes the smaller conditional
triple task repeatable **without** an intervening assembly.
The printer, the path and the two quantitative implications
do not by themselves prove the root comparison. No unproved
mixing statement is adopted as a cryptographic premise.

## 7. Reproduction

On 146675c plus direct drafts, from the project root, Python
3.14.4, no dependencies or random choices:

    python3 -B experiments/20261219-xio-direct/check_marker_bath.py

[Output](marker-bath-results.json). The script makes the
ordinary and controlled triples two ways on each of n=4,5,6,7,
with unequal lengths 16 and 18, verifies (217.1) and the two
endpoints, and checks the equality of each adjacent product
before performing its rewrite in the padded line. Across these
eight paths there are 462708 edits including slides. The largest
number of occupied slots is 185 on the n=7 examples. This is
a check of the deterministic path only, not a random experiment
or an estimate of (217.3), the gap or the comparison error.

The [role 1 spatial proof](discovery-resume/spatial-issuer.md)
additionally permits weighted alphabets and gives a sufficient
local quadratic-form inequality (A4)-(A5) for its gap approach.
The unweighted special case is applicable here with this alphabet
if those inequalities can be established. They are not assumed.
