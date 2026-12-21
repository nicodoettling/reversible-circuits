# One history for every parity account

21 December 2026 on 146675c with direct drafts.
[One-parity transfer](one-parity.md), [checkpoint](one-parity-checkpoint.md),
[Q198](../whole-history.md), [Q199](../selector-chains.md).
**Unconditional algorithm and alternative. Not coverage.**
Use (P1) and the parameters and scope of one-parity.
Each account u has its own positive weight w_u. This
strengthens Section 5 there: a single price calculation
serves all accounts, and the readout need not be the same
parity as the target.

## 1. Scalar transport and independent readout

Use ordinary dot products on N coordinates. Start with
these signed vectors on y and terminal vectors on x:

    f_u(y) = w_u(R^(-1)y) chi_u(y),
    b_u(x) = w_u(x) chi_u(R(x)).

Each has l1 norm one. The same unknown true reverse word
of h letters sends every f_u to b_u under push-forwards
L_g. Thus s_(i,u)=L_(g_i) ... L_(g_1) f_u uses a common
permutation for every u, even at very different weights.
Use **all** b_u as terminal nodes.

Let C be a family of candidate prices c(y)=H0(y)/2 for
cheap output signs H0, including all parities. The objective
at a complete path of reverse action W^(-1), root read
c and terminal u is

    2<c, pulled-back b_u> =
        sum_x w_u(x) chi_u(R(x)) H0(W(x)).                       (C1)

This sign is a valid vote for account u even when H0 is a
different parity. More generally one needs a classical
predicate usable in the eventual majority, not necessarily
a balanced output bit. For example allow **all** Boolean
lookups on the first floor(n/4) bits of W(x). Test each
setting by ANDs of word bits, then XOR the appropriate
conditional triples. By Q134 this costs 2^(n/4+o(n)),
still inside the singleton Q185 bound after the polynomial
number of votes and decoder gates. Such a lookup is used
only internally, not as the output circuit. Do not iterate
through its possible truth tables.

## 2. First and last layers of the common game

Use the Q199 mass constraints (positive, <=1 per layer)
and internal residuals

    r_(i,a)=mu_(i,a) v_(i,a)
         - sum_(g,j) lambda_(i+1,a,g,j) L_g^T v_(i+1,j)

with mu the incoming mass, internal l1 unit-ball directions.
Replace the fixed root residual cost by

    1/2 - sum_(g,j) lambda_(1,g,j)
                           max_(c in C) <L_g c,v_(1,j)>.        (C2)

Add the same sum of l1 norms of internal residuals as in
Q199. Fix an actual maximizing readout on each first edge.
For the lookup family the maximum is half the sum of absolute
cell sums of L_g^T v_(1,j). The signs of these sums specify
a maximizing lookup. Include also the best parity by scanning
N possibilities. No maximization on unlisted directions is
needed. Each first edge may have a different root readout.

To check unfolding, start with all first-edge masses.
At each occupied node extend a visiting prefix by outgoing
mass divided by mu; a zero-incoming node is not reached.
The total visiting mass at any node is <=mu. The pullback
of its residual divided by mu paired with a prefix's own
c costs at most its l1 norm divided by 2mu. Summing over
visits and nodes therefore gives, even using the looser
factor one,

    1/2 - sum_complete mass(path) (C1)/2 <= full cost.          (C3)

No product of the number of root readouts appears. Total
complete mass is <=1; missing mass contributes zero. The
best complete vote can be found to at least this mean:
for each first branch track its own c, and at the terminal
sum the known b_u's with the actual branch weights. For
clarity, at a prefix normalize by **total complete mass
below it** before comparing children, ignoring zero-mass
branches. A positive aggregate payoff divided by total
complete mass only increases. All sums use ordinary
N-coordinate transfers. This does not pretend the raw
lambda/mu ratios are stochastic.

Against box prices the minimum linear cost is exactly
1/2-sum_i sigma_i with Q199's formula, taking the entire
family C at i=0 and zero at i=h. The last maximization
includes all terminal indices. Root and terminal prices
require no gradient updates. The same internal estimates
as Q199 Section 1 apply: bounded l1 gradients, product
box, rational rounding, tolerance 1/256; the N^2 size
bound there is conservative here. Thus get (P1) or
sum_i sigma_i<1/64, with the same simultaneous incoming
inequalities as (199.2) including every root readout.
There is **one** history of internal prices, not a
different one per u.

## 3. Signed columns and the common failure condition

Use Q199's processes with the same eta, B and T there.
Include a deterministic root process per u emitting
chi_u/2. For each process, letter and state keep two
columns per address indexed by (x,sign), sign=+1,-1.
Before pricing use the single direction

    v(x) = (A(a,x,+)-A(a,x,-)) / sum_(y,sign) A(a,y,sign),

or zero on an empty state. Use the same q_(t,a) maximizing
on this v for both columns. Multiply each column in the
Q199 update by

    1 + eta sign (L_g incoming - q_(t,a))(x).

Summing the increments gives exactly the signed direction
inequality times the total column mass. The initial total
is 2N<=N^2. The conditional event proof of (199.5) holds
on each signed column. Use the absolute masses of s_(i,u)
on the corresponding signs to average those inequalities.
The event must be the same for those coordinates, but it
may differ across cuts and accounts. Thus signed arguments
of l1 norm one are legitimate. Arrays and bit bounds
are those of Q199. The polynomial menu cap counts the
N-1 deterministic starting processes; no root process
per lookup function is necessary.

For every u the root support at f_u is exactly 1/2,
attained by its deterministic process. The terminal
support is zero and b_u is listed. Consequently after T
price exits, on every common true path and simultaneously
for every account u,

    sum_(i=1 to h-2) e_i(s_(i,u)) > 3/8,                        (C4)

where e_i may be the achieved average loss for **any**
deterministic rule included, or the loss level reached
with probability >=2^-B by any included process at cut i.
Use the minimum available level separately at each cut.
This is the proof of (199.6), with root loss zero. For
h<=2 use direct enumeration. In particular it is enough
to cover a single parity, not a common good selector
across the whole basis.

## 4. A quantitative restriction on common failures

Here is a test of (C4) that would not follow from N
unrelated histories. Put any probability pi on accounts,
even retrospectively. Define

    Lambda = N || sum_u pi_u f_u f_u^T ||_op .

The same value holds at every cut for the transported
vectors by the common permutation. The number can be
bounded by rational PSD comparisons. At the initial
uniform call, uniform pi gives Lambda=1/(N-1), since
the characters divided by sqrt(N) are orthonormal.
This identity is **not** automatic on later weighted
calls.

At each interior cut in (C4) include any fixed polynomial
list of deterministic public rules as in Q199. Their
outputs in trial t are r_(t,a) in the current price menu
Z_t (zero included). In the next calculation all quantities
are local to that cut. For each a choose a fixed vector
m_a retrospectively, for example its mean output, and
assign each z in Z_t an index a(z,t). Take a PSD matrix
G_t dominating dd^T for each of the deviations

    z - m_(a(z,t)),            r_(t,a) - m_a.                   (C5)

For example take m vectors of infinity norm <=1 and
G_t=4N times the orthogonal projector onto the span of
these deviations. Smaller ellipsoid bounds are allowed.
With just the zero rule one may use N times the projector
onto the span of Z_t. A fixed dictionary of arbitrary
size within the polynomial rule cap costs **nothing**
here if its members can be tracked exactly. Its anchors
can be chosen after the run because the actual trajectories
of the rules were included in the run.

For any signed s choose the fixed a maximizing <m_a,s>.
Every trial's support minus that rule's value is at most
2 sqrt(s^T G_t s), by (C5). In particular the retrospective
choice for s_(i,u) is an admissible deterministic process
in (C4). Average first over pi, then trials, then sum
over cuts. The covariance bound and Cauchy give

    3/8 < 2 sum_i sqrt(Lambda mean_t trace(G_(t,i))/N)
         <= 2 sqrt((h-2) Lambda sum_i mean_t trace(G_(t,i))/N).

Hence every all-price run satisfies

    sum_i mean_t trace(G_(t,i))/N > 9/(256 (h-2) Lambda).        (C6)

This is a simultaneous price variation requirement. For
example at uniform weights the sum of mean dimensions of
the deviation spaces above must exceed
9(N-1)/(1024(h-2)). It is not a rank requirement on P
or on individual signs. Large-rank menus can still have
small variation, and the spans may change every trial.
The inequality permits other process families simultaneously;
it uses only the deterministic trajectories actually tried.

**Limit.** Poly(N) menus can still exceed this dimension.
The constant number of hidden directions per coordinate
in Section 3 does not bound the number of independent
price deviations. In particular one may not append a
rule for every price recursively through h layers without
bounding the new menu sizes. Neither a small enough (C6)
budget nor a way to exploit its violation on every weighted
call is proved. The remaining obligation is (P1).

## 5. Smaller votes

The constant in (P1) can be replaced by

    rho = 2^(-ceil(a n)),     0<a<1/4 fixed,                  (C7)

eventually. Choose any fixed rational 0<alpha<=1/64
with a+alpha<1/4, using this alpha in Q185 and its final
length. The changes and rank decoder in one-parity are
identical. Use eta_vote=rho/4 and
q_vote=ceil(64(n+1)/rho^2). Each vote has the same
polynomial-in-n physical length before decoding, for
example H0 a parity of a short word. Each account needs
O(q_vote (n+1)) bits per weight after clearing denominators;
this is now polynomial in **N**, which suffices. The exact
majority proof uses eta_vote rho q_vote, so does not change.
There are at most (N-1) q_vote calls per observation.

Use the **internal counter** of Q193 Section 3 on these
votes, not its extraction guarantee. The majority has
O(n)-bit total weight in binary. Small prime powers,
residue checks and recombination cost poly(n) complete
copies per vote. In a requested Q185 local triple, if
extra counter space is necessary, specialize O(log n)
context coordinates successively. Every restricted affine
address is still injective. For each borrowed pattern
place the requested triple at that pattern; the completed
counter test fixes all other bank points. Thus Q134
applies to the word leaves and no bank value has to
start clean. Polynomially many observed majorities and
the O(log n)-depth code decoder cost together

    2^o(n) q_vote poly(n) <= N^(1/2-2 alpha).

This would not follow from a large fixed power of q_vote
for one majority. A root lookup of size <=N^b is also
permitted if 2a+b<1/2-2 alpha; test its settings as
in Section 1. The earlier floor(n/4)-bit lookup is
not automatic at all a.

For the price game use regret tolerance rho/4 instead
of 1/256 and the threshold sum sigma_i>=rho. The same
projected method with step proportional to rho divided
by the squared gradient bound and iterations proportional
to squared radius divided by step times rho is polynomial
in N. More explicitly take gradient bound G>=1, squared
radius bound D>=1, step rho/(16 G^2) and at least
16 D/(step rho) iterations, with projection rounding
distance <=step rho/(256 D). Expanding the squared
distance gives the two usual terms <=rho/32 each and
rounding cost <rho/32 per step after division by twice
the step. The diameter is <=2 sqrt(D). Thus (C3)
gives >=rho on a word or (199.1) with the smaller
right-hand side. The history tolerances for (C4) need
not become smaller. In particular (C7) is a relaxation
of the score needed on the real word, not a requirement
to approximate the maximum selector to additive rho.
This statement still needs success on the later exact
weights, whose bit bound is larger than in Q198.

## 6. Linear advice and post-price choices

The [Q201](../linear-advice.md) calculation also applies
to this game. Use interior mass cap A there, including
the first layer but excluding the last. In (C3) the
reached mass proof charges discrepancies once per node
and complete mass is bounded by the last layer. Root
readouts can still vary per edge. Use G=2hA above and
the **weighted** slack sum of (201.1). The feature
calculation (201.2)-(201.3) uses N columns here; even
its looser N factor for N^2 columns suffices. The s_i
are signed but have Euclidean norm <=1 as required.
Use one constant root rule per parity. Hence (C4)
and (C6) hold also in the common linear-advice game if
the indicated deterministic rules are included with
unit constant features. This is a separate choice of
trial horizon, not a claim that two different histories
are the same.

There is a useful exact post-price special case. For
each fixed positive integer d, use a retrospective tape
of D=poly(N) symbols from a polynomial alphabet. Before
pricing include the unit features indexed by a d-tuple
of locations (repetitions allowed) and their assignment.
Use the ordinary Q201 bound W at least the number of
features, and U at least the number of tuples. The
hidden theta has one unit per tuple, at the assignment
specified by the tape. After seeing prices one may
choose **any probability distribution over the tuples**
independent of the hidden symbols. For each tuple and
each potential assignment choose any convex combination
of the current prices. This realizes an arbitrary such
post-price randomized rule by averaging the convex
combinations with those tuple probabilities, placing
unused mass at zero. Only the assigned entry of a
tuple contributes. All signed scalar states can for
example use a tape specifying the transported label
and location of each input. A coordinate observation
can be selected with its account weight by a public
rule for that account.

For precision, do **not** put the tuple probability
only inside the price vector by mixing with zero. That
would give total weight equal to the number of tuples
on the q terms of (201.3). Instead insert the usual
normalized direction for each unit feature and use
the same maximizing q as in (201.2). After pricing
multiply the **entire** increment for that
feature, including q, by the chosen nonnegative tuple
probability. The potential proof is unchanged: both
the increment norm bound and the bound on its inner
product with the old R follow by the triangle inequality
with nonnegative multipliers <=1. After applying theta
the q weights now sum to one, as do the selected prices'
weights. This argument also allows
post-price nonnegative scaling of any prelisted features
as long as the total scaled norm is bounded and the
resulting advice weights are legal. It does **not** make
general post-price rotations available. It also permits
a randomized decision tree of depth <=d on the symbols
chosen **after pricing**: use a tuple-assignment feature
for every possible transcript, padded to d by repeated
reads if necessary. Its multiplier is the probability
of choosing those successive locations given the preceding
answers, zero for impossible transcripts. Use a convex
mixture of the replies conditional on the transcript.
For a fixed hidden tape the compatible transcript
probabilities sum to one by induction down the tree,
even though the multipliers can now depend on the
assignment. Their unconditional sum is at most the
number of listed features. Require the public tree
calculation and its rational probabilities to obey the
same bounds. This does not allow unbounded-depth joint
queries just because individual reads are small.

This flexibility does not prove (P1). In particular
estimating a support maximizer of the hidden signed
state from a constant-size sample need not reach
the required cumulative precision. The actual choice
of a successful parity account remains open.
