# Team A: from an identity sampler to arbitrary endpoints

Read the [shared contract](README.md) first. This is a proposed five-hour
research goal for four total Astra 6.3 Ultra agents. No launch authorization.

**Goal.** Over the fixed NCT alphabet, turn length-controlled computational
identity sampling into an exactly correct sampler for U(L;eval(R)) for
every short R, with polynomial cost and loss in N. Seek a construction or
a reduction to a strictly more elementary sampling premise. Do not assume
an oracle for arbitrary endpoints, nor infer full-word security from endpoint
mixing. The nonlinear control below is an independent deliverable, not the
primary theorem.

## Coordinator: quantitative composition

Own the full-word theorem and budget. Collect explicit interfaces from A1-A3.
For a strongest positive result give the algorithm, validity on every tape,
ideal counting proof, source assumption with exact lengths, sample complexity,
loss for q outputs and compiled size. Separate the three questions:

1. What happens with perfect source bridges?
2. Which efficient transformation(s) let us replace them by computational
   ones, even if the perfect law cannot be generated efficiently?
3. Is there a source meeting those hypotheses at the required parameter
   scale and on the **same** literal alphabet?

The goal is not met by a tautological assumption in step 3. If an implication
is all that survives, label it conditional and identify the first unsupplied
operation. Keep a second ledger of which endpoints, lengths and bases each
theorem really covers. An assumption used only to save memory is not a
general solution here.

## A1: prefix conditioning and its quantitative extension

**Check this seed argument, then improve on it.** Put g = eval(R). Let R'
be R padded, if needed, by the length-five identity to have length r of
the same parity as L. Assume r <= L. Write D for the alphabet size and
C_t(h) for the number of literal t-letter words with product h.

Draw a uniform identity word of length L+r. When its first r symbols are
exactly the inverse list of R', print the remaining L symbols. On a match
the suffix is exactly uniform over the target fiber by bijection. The
matching probability has the proposed lower bound

    p = C_L(g) / C_(L+r)(id) >= D^(-2r).

To audit: appending an identity word of length L-r to R' is injective.
For a symmetric alphabet, the identity maximizes the count at each even
length, by splitting into equal halves and applying Cauchy-Schwarz.
Use that bound on the final L-r letters after any initial 2r letters.
Check empty halves, orientation and all parity conventions.

Take T = ceil(n^2 D^(2r)) independent trials per output and use an exactly
correct padded R on exhaustion. Bound exhaustion in the ideal experiment.
For a computational source use one batch of qT words, postprocess the
whole batch and bound the advantage; do not assume efficient sampling
from the ideal law to fill a hybrid. Account for the fallback without
assuming a statistical tail under the real source. The starting reduction
is affordable at r log D = O(n). In this range even enumerating descriptions
can be affordable for **pairwise** hiding. The prefix bound alone is
therefore not the main result and is not a lower bound for longer R.

**Extension.** Replace one prescribed prefix by many legal ways to remove
a correction, or by a weighted map from a source word and extra coins to
a shorter word. Give an actual rule. For each desired output count the
mass of all preimages, including conflicting locations and multiplicity.
Require near-constant incoming mass, a computable reweighting, or a proved
computational comparison. Target a genuinely longer R, first r = n and
then r = n^2. The letters of a moved block can leave the NCT alphabet;
a formal conjugation is not a literal output rule. Bound both success
and bias. Do not equate polynomially many eligible sites with independence.

## A2: sample once, then change the endpoint in place

Start at a length-L identity sample, not a fresh batch for every prefix.
For successive factors a of R design an efficient randomized map K that
takes a word of product g to a same-length word of product ga. The
intermediate target is the product of the already processed factors, in
the printed order. Require exact endpoints for all tapes, using the known
short representative if a fallback is needed.

An initial sufficient condition is

    TV(K_(g,a) U(L;g), U(L;ga)) <= delta_(g,a).

Sum the errors by contraction, and separately charge one computational
source replacement for the composed transform. A computational one-step
version must budget all later transformations and batch side inputs.
No conditioning on a rare real-world event for free. Avoid multiplying
the number of source samples at every gate.

**Concrete starting rule.** Keep L-w letters, and replace the suffix of
length w uniformly conditional on the required new endpoint. For prefix
product h, compare prefix weights proportional to C_w(h^-1 g) and
C_w(h^-1 ga), each with its own normalization. Give the exact common
mass and deal explicitly with infeasible suffixes. At w log D = O(n)
literal enumeration is allowed. At larger w seek a structured conditional
solver. Try randomized cut locations or two interacting windows with
the intervening product retained. Prove what changes in the formula.
If this approach only works in a subgroup, quantify its extent and state a
specific additional local operation sufficient for generalization.

A second route is to transport letters by intermediate permutations:
replace t_i by h_(i-1)^(-1) t_i h_i with h_0=id, h_L=a. The product
telescopes, but admissibility and the number of choices of the h_i have
to be proved. Find a length-preserving example in a noncommuting basis
and test whether the same mechanism can accommodate a Toffoli with
controls outside the preserved block.

## A3: nonlinear last-update benchmark

**Investigate this proposed construction; no theorem is assumed.**
Use a distinct public alphabet on n=h+b bits (z,x), for instance h=floor(n/2),
b=n-h >= 2. A letter chooses i and adds to x_i a nonzero Boolean expression

    sum_{j != i} a_j x_j + f(z)       over F_2,

where f ranges over all multilinear polynomials of degree at most two,
including constants. The coefficients and i are the entire symbol; z is
unchanged. Let d=1+h+binom(h,2), M=2^(b-1+d)-1. There are bM distinct
involutions. Candidate group: x -> A x + F(z) for A invertible and each
coordinate of F in this polynomial space. This allows nonlinear controls,
but not arbitrary R. The large alphabet and the restricted endpoint class
must be explicit. A macro can be expanded into ordinary NCT; expansion
does not transfer uniformity to the NCT alphabet.

1. For a requested group element read updates in execution order. Choose
   a uniform row schedule. If it visits every row, choose all but the last
   update of each row freely. At each last visit solve for its unique
   legal expression forcing the required final row. Check invertibility,
   the forbidden zero expression and all dependencies on earlier choices.
   Reject and restart the entire trial on an illegal choice or incomplete
   schedule. Return the printed word in the correct order.
2. With a uniform iid word W on the macro alphabet, audit the candidate
   per-trial success formula
   `M^b Pr[eval(W)=g and every row visited]`. Prove equal probability of
   every covered word. Bound the omitted mass **after** conditioning,
   not just the iid schedule probability. Construct a valid fallback for
   each feasible g, including exceptional dimensions.
3. At exponential L, seek a uniform lower bound of order 2^(-b) on the
   success probability, enough for poly(N) trials. A possible proof uses
   the average over the entire update subgroup of a fixed row as a
   projection, then removes the zero update. Compare variation under a
   single row addition to that projection and use a polynomial-length
   elimination path to any group element. Track the smallest eigenvalue
   too. Require pointwise relative error compared to 1/|G|, where the
   proposed order is |GL_b(2)| 2^(bd). Do not pay a factor M for the
   least likely individual generator. Verify the final trial cap and TV.
4. If successful, try moving the selector z, adding a second level of
   controls or replacing one macro by a literal local-gate law. Name the
   first step at which unique completion or equal weights cease to follow.
   Investigate application to arbitrary R **promised** to lie in this
   family by recovering its endpoint coefficients from its truth table.

Compare the triangular CNOT row argument at
`campaign/triangular-cnot-bridges-20261201`, revision `f647387`,
`experiments/20261201-triangular-cnot-bridges/report.md`. Its triangular
structure and alphabet are different. Do not import its threshold.

## Review and completion

A2 reviews A1's probability and batch argument; A3 reviews A2's count
identities; A1 reviews A3's conditioned law and resource bound. The
coordinator reruns the smallest decisive finite checks. Useful cases:
n=2,3 NCT with order-sensitive words and nonidentity endpoints; h=1,
b=2 with every feasible short endpoint in the macro model. Compare counts
by a direct word or group recurrence with the proposed transition, not just
a histogram. Include a small n>=4 parity check.

A complete submission contains the strongest actual reduction, a separately
adjudicated nonlinear benchmark, and a decision whether polynomially many
input gates can be handled without a product of conditioning costs. If open,
give the smallest unresolved instance of that **method** and a standalone
sufficient lemma with budgets. No padding-only construction, control case
or group-generation theorem counts as general success.
