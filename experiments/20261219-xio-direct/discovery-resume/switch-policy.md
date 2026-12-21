# Raw-pair planning and backward switch fitting

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](switch-policy-checkpoint.md), [Q183](
../slice-pairs.md), [contract](../plan.md). **Unconditional
polynomial table algorithm, exact rounding identities and
sufficient progress bounds. No general score guarantee.**

## 1. Put the literal witness inside a larger search

Use the Q183 parameters and arbitrary question exactly as in
Section 1 there. N=2^n, z=floor(alpha n), B=2^z,
p=2^-floor(g n/10^6), L=2^(z-ceil(g n)). Fix one F and put
U=T intersect F, r=|U|. Skip if r<p^2 B. Use ordered
trajectories of two distinct n-bit states starting at
(u,0),(u,1); all terminal tests forget the order. The
payoff a_u is +1 on the prescribed pair Y, -1 on its
rival, zero otherwise.

Open each of max(1,s(n)) chronological positions into the
list of all n-wire distinct-wire positive NOT, CNOT and
Toffoli letters in fixed order. A layer j has its letter's
target and control predicate. Give it a table of 2^q enable
bits indexed by q other (nontarget) wires, with

    q=z-ceil(g n)-ceil(C log2(n+2)).

Take C sufficiently large for the fixed source bound and
the polynomial overhead below. Choices of index projections
may vary by layer and may be invertible linear changes on
the nontarget wires followed by projection. Each cell acts
by toggling exactly on its index and the original controls.
Compute the conjunction after the coordinate change, or
preserve the controls among the selected coordinate basis
and restrict to those changes. The latter suffices here.
Use positive multi-controls with negative tests conjugated
by NOTs, one spare by q<=n-4 eventually, as in Q24 Section 1.
Disjoint cells of one layer commute. Total price is
poly(n,s) 2^q <= L. All-on or all-off layers include
every promised spelling, by turning on its one chosen
letter at each position. Time order here means rightmost
acts first. Do not initialize any input, even on F.

The extra freedom matters. A trial can use exponentially
many **different** projected decisions, and the algorithm
can choose them without identifying a source slot, first
fitting non-reversible path choices that refer to u and
the target, then converting them to a single word.

## 2. A concrete fractional fit

Use a rational unit flow per u on the layered ordered-pair
graph. Require the true unordered terminal label. On each
pair state at layer j read only the cells whose controls
pass. Read a repeated index just once. There are at most
two distinct reads, hence at most four local response
patterns. The outgoing edges encode these choices and
their actual state changes. They preserve distinctness.
Give every cell c a common variable m_jc in [0,1]. For
each u impose

    mass on edges reading c as 1 <= m_jc,
    mass on edges reading c as 0 <= 1-m_jc.

Unused mass can take either value. Strengthen if desired
by doing the same for pairs of cells with common four-way
probabilities and their one-cell marginals, summing only
where both are read. Also use joint flows for each two
different u with all projections consistent and common
responses at coincident cells. For the source relaxation
one may additionally require one letter per slot or blank
and common all-on or all-off switches: use joint flows
with the letter choice carried across each slot. All
options are polynomial in N,s with fixed tuple orders.
Keep the chosen polytope K unchanged in the backward pass.
Use rational LP with lexicographic ties. Integral lifts
of the **same unknown word** guarantee K nonempty, also
with the optional strengthenings. There is no claim of
global consistency of a fractional optimum.

For comparison, using the controls as independent gates
for the two records even at a shared index would not
give the trajectory of a permutation. And fitting only
the separate true endpoint marginals of the two records
would not impose the correct unordered-pair constraint.

## 3. Direct probabilistic exit

For any chosen flow let mu_ju(v) be its entering mass at
pair v. Conditional on v with positive mass let a_juv be
the distribution on the at most four local response
patterns. Use this fit to make a common independent
Bernoulli law Q over the switch table entries at all
times. For each c,j take its probability of 1 to be

    total mass of reads as 1 / total mass of reads,

summed across u and states (arbitrary for unused cells).
Do not count a coincident query twice. This minimizes
the following total discrepancy over product laws, in
bits, with Q_jv the induced product on the queried cells:

    d_u = sum_(j,v) mu_ju(v) KL_2(a_juv || Q_jv).

Indeed the terms depending on each probability are
exactly the binary cross entropy of these two read counts.
One can refit with different public row weights as well.
The KLs are proof quantities, not input to an exact LP.

For fixed u make a Markov path by sampling its local
responses according to the fit. Conservation gives the
prescribed marginals and a true terminal pair surely.
The path law under Q reads fresh entries at each time.
Expanding the log of the ratio of path probabilities
gives precisely d_u. Restriction of the Q law to the
successful event and nonnegativity of relative entropy
then give Pr_Q[true at u]>=2^(-d_u). In particular only
the cost of **queried responses** enters; the entropy
of all the irrelevant switches need not be paid.

Compute t_u and b_u, the true and rival probabilities
under Q, by forward propagation on each ordered-pair
graph. No independence between rows is necessary.
Success is certain for the derandomized proposal if

    sum_u (t_u-b_u) >= p^2 B.                                 (S1)

For example a sufficient bound is
r 2^(-mean_u d_u) >= p^2 B + sum_u b_u, by convexity.
For r>=pB/4 it suffices to have mean d_u<=h-3 and
sum b_u<=p^2 B, h=log2(1/p). Never substitute a
generic collision rate for the b_u: the rivals are
designated by the question. To derandomize, condition
each table bit on its better value in the sum (S1).
Each conditional law is again a product, including the
fixed entries. This needs only polynomially many passes.
All inputs and sums have polynomial bit length: per
layer a common denominator can be the product of the
individual denominators. Only one copy of the final
table is printed. Score it directly even if (S1) fails.

## 4. A different exit: refit the whole past after each layer

This version has no entropy budget and never commits to
one particular fractional history. Let J count layers.
For a fixed actual suffix after j let V_j(u,v) be the
terminal signed payoff of sending pair v through it.
Use the LP value

    H_j = max_(f in K) sum_(u,v) f_ju(v) V_j(u,v),            (S2)

where f_ju is the **post**-j marginal. H_J=r. At j=0
this is the actual score of the whole fitted word. In
between, the new suffix need not occur in K. The payoff
is a splice into the old pair paths, not a restriction
to paths going through a newly guessed suffix.

For a maximizing flow take weights mu and local responses
a just before j. For every state enumerate

    D_uv(d) = V_j(u, layer_j(v,d))

for its at most four response patterns d. Project this
layer alone as in Section 3 and fix its entries to
maximize by conditional expectation the sum of D with
weights mu (each summand depends on at most two bits).
Also try all-off, all-on and the best of any polynomial
number of other tables. For every trial refit (S2) at
j-1 and keep the best actual H_(j-1). This chooses all
the cells of a layer before the next LP. A one-layer
projection never calls the earlier, as yet unfitted
program on physical wires.

For the winner let A be its payoff against the old
maximizing flow and set

    delta_j = sum_(u,v) mu_ju(v) [ E_a D_uv - E_Q D_uv ],
    gain_j = A - sum_(u,v) mu_ju(v) E_Q D_uv,
    refit_j = H_(j-1) - A.

Here gain_j can be negative when the best refit was
chosen rather than the best old-flow trial. But
refit_j>=0 and gain_j+refit_j>=0 since the trial from
conditional expectation was included. Exactly

    final score = r - sum_j (delta_j - gain_j - refit_j).       (S3)

This follows by subtracting consecutive LP values. The
individual loss can be negative, e.g. after changing
the earlier trajectories. In delta_j, variations of
the control answers matter only through the spread of
the **already fitted ending**, including the rival.
An upper bound is the sum with weights mu of

    (max_d D_uv - min_d D_uv) TV(a_juv,Q_jv).

These are rational quantities. The strongest guarantee
uses the signed sum (S3), not its termwise absolute bound.

**A useful exact pivot before projection.** For every
cell calculate the two LP values with that cell fixed
in the old flow (impose zero mass on opposite reads,
and set its common bit accordingly). If H_j is unchanged
on one branch, restrict to that maximizing face for the
rest of this local fit. Continue to exhaustion or a
fixed polynomial scan budget. Refit from the original K
at the next layer. If every queried setting can be
fixed this way, the layer has no loss: the resulting
actual table has the maximizing payoff on that flow.
In particular one can test whole blocks of O(n) binary
settings or the complete original letter list at one
slot, since enumerating those trials is polynomial.
This tests whether an apparent uncertainty can simply
be dropped before charging any of it. It is not valid
to assume a sequence of LP ties retains an integral
witness. At a binary pivot where both branches lose,
every maximizing lift uses an interior common marginal
for that cell (with the stated common-bit constraints).

## 5. Scope

Everything can start from the raw table. Run both exits,
keep the highest actual score with public ties and apply
(183.1). On a fixed flat the original program is a
simultaneous integral lift with zero projection loss.
In contrast to an aggregate graph question, no assumption
is needed to put **all** the correct pair paths in this
search. With one layer, or whenever all layers keep an
integral optimizer by the pivot rule, the fit is exact.
With no queries the independent law acts trivially.

The original path does not prove that the *chosen* flow
has low d_u, nor that the losses in (S3) are small.
The remaining problem is to derive sufficient common
response agreement or compensating refits on probability
at least p of the flat law. In particular with r about
pB the loss budget is r-p^2 B, not r. The pair inclusion
variance in Q183 guarantees r>=pB/4 with probability
1-o(1), but not that projection succeeds. Subject to
the missing score bound Q183 gives comparison B with
epsilon=g/(200*10^6), identical words on the table-only
successful construction, exact same-wire action on all
tapes with the stated verification and fallback. The
general claim remains open.
