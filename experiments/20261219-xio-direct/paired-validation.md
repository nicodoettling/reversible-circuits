# Q156. Local validation by forgetting which omissions were first

21 December 2026 on 146675c with the direct drafts.
[Contract](plan.md), [group proposals](constructive-resume/group-collisions.md),
[Q155](inactive-groups.md), [activity filter](constructive-resume/activity-filter.md).
**Constructive conditional reduction. No new premise.** This replaces
a bound on a possibly huge number of active groups by an actual
test on small blocks. The required pass probability on the target
inputs is open.

## 1. Trial at fixed keys

Use the single-proposal law of Q155, with g=T^2 groups of l=T
actual keys each. Put all common tapes in w, including the
genuine projections at every slot in the intermediate comparison.
The private omission vector z is independent uniform in [l]^g.
Make a candidate c(w,z) with the restricted information of (G10):
all actual answers, masked fields and helper data, private data
only outside the indicated slots. It must not depend on the
decoys below. It is the **entire literal output**. Check exact
answers and physical format as before. Invalid candidates fail.

Partition the groups into equal blocks B of size m dividing g.
For example choose the smallest power of two >= n^2. In each
block run up to h0 independent validations, each as follows:

* Sample one further uniform symbol b_i in each group i of B,
  allowing repeats. Keep the **unordered pair with multiplicity**
  {z_i,b_i}. Outside B keep the original omissions.
* A list routine sees the keys and private data outside the union
  of omissions and decoys only. It also gets **both** masked fields
  and answers, the unordered pairs and the outside omissions.
  It cannot see the candidate, the pair orientations, or which
  fields were accessible to the candidate. It returns a list of
  at most L literal strings in the candidate format. It can use
  fresh independent coins. No list, score or validation field is
  printed. Test c for membership *after* constructing the list.

Accept a verified candidate if at least a fraction 1-tau of the
blocks have some hit. Use h independent trials and the first
acceptance, with the same clear Real / dummy Sim exhaustion rules.
Sim forces z_i to the designation in its group in every trial
but does **not** condition the decoys. Its missing responses are
fair. Generation remains total on arbitrary fields. In particular
the extra absences inside a list do not require programming a
second ordinary switch.

The list need not certify the utility of any of its strings. For
example run (G10) with both tests dropped in each pair and the
same helpers and public layout as in the actual proposal. In this
calculation the retained system need not be consistent. Compute
its least optimizers anyway. Try every price where the result is
a graph, completing with the same linear section and suffix rule;
list every literal result passing the checks. Skip inconsistent
fits. Use the same price grids, padding and order. The proof does
not assume that two unknown keys can be supplied from one parity
table. There is also no requirement to use this particular list.

## 2. Bound without a factor for the alphabet

Fix the actual keys. All subsequent probabilities are before the
ordinary mask change. Let S be single-trial success and a=Pr[S].
Use d for the average over the uniform designation and w of the
trial total variation as in Q155, including abstention. For a>0
and h0,L>=1 we have

    d <= 2 a (tau + 3 sqrt(log(2 h0 L/a)/m)).                  (156.1)

When a=0, d=0 but there is no useful issuer. All logs are
natural. In particular neither g nor log l occurs in (156.1).
This bound concerns the actual released item, not the systems.

Fix one block, and let E be S and a hit on that block, u=Pr[E].
Ignore zero-mass contributions. For the proof mark the first
hitting trial j on E and take its decoy vector b. Denote by
D all common tapes w, the outside omissions and the validation
coins other than the decoy draws. These coins may be predrawn.
Conditioned on D, the base law of z_B and a **fixed** j's b
is the uniform product on [l]^(2m). In particular c is
deterministic given D,z_B. Write nu for the following reference:
draw D as usual, then draw j uniformly and independently in
[h0], and draw z_B,b independently uniform.

The conditional joint law P of (D,j,z_B,b) on E using the
marked j has density <= h0/u against nu: for each fixed j,
requiring E and this mark can only reduce the original mass.
Consequently

    KL(P || nu) <= log(h0/u).

This argument does not condition independent draws on their
eventual success and then treat them as independent.

First, the sum over i in B of the mean marginal KL of b_i
given D,j,z_B against uniform is <=log(h0/u), by the chain
rule and subadditivity of conditional entropy. Thus the mean
over i of the expected TV of b_i given w,c against uniform
is <=sqrt(log(h0/u)/m), by (155.3)'s elementary TV inequality,
concavity and forgetting conditioning data. All these expectations
are on E.

Second, in nu expose D,j and the unordered pairs. For each
distinct pair one independent fair bit determines its ordering.
Give equal pairs independent dummy bits also in P, without
changing the KL. Under P the *sum* of the marginal orientation
deficits from uniform given D,j,pairs is at most log(h0/u).
After revealing c this sum is at most log(h0 L/u): more
explicitly, use the deficit of the **joint** m-bit entropy
before revealing c, then add at most log L because c is in
the specified list on E, then use subadditivity. For a fixed
pair the variation between the first and second symbol laws
is twice the bias of its orientation bit, or zero at a repeat.
For a coin of bias x from one half the binary relative entropy
is >=2 x^2 by its second derivative. Hence, after forgetting
all but w,c, the mean TV between z_i and b_i is at most
sqrt(2 log(h0 L/u)/m). Triangle inequality with the first
step gives the bound 3 sqrt(log(h0 L/u)/m) on E for z_i
against uniform.

Multiply by u to bound the unnormalized contribution.
For x in (0,1] the function x sqrt(log(2 h0 L/x)) is
increasing: the logarithm is >=log 2>1/2. Thus we can
upper bound the good contribution using a in place of u
after inserting the factor two. In each block charge the
full contribution a-u from successes with no hit. Its mean
over blocks is at most a tau by the acceptance rule. The
calculation may reveal the hit bit before averaging; this
only increases the conditional variation by convexity.
We have bounded a times the mean posterior TV of z_i against
uniform given w,c on success. Bayes' formula in Q155 Section
2, including the failure atom, gives (156.1).

## 3. Application

For example take m as above, tau=1/n, h0,L polynomial in N.
If a>=N^(-A) at the fixed keys for a fixed A, then d/a=o(1).
Take h=ceil(n^2 N^A). By (155.4) the exhaustion and trial
comparison contributions tend to zero at these keys. Pay for
exceptional keys by their probability and add h eps_L at
the enlarged polynomial sizes. During each ordinary change
the candidate and every list omit the target, whether or
not its group lies inside the current block. No other private
information from that slot is used. Thus exceptional key mass
<=1/(64 C0) would suffice for the constant leaf eventually,
using the same ordinary term and subsequent conditional
transfer as Q155. This is not a negligible final gap taken
directly from the trial calculation.

A more local sufficient condition is the following. On a
set of (w,z) of probability at least N^(-A) at each good
input, the candidate is valid, and for all but a tau fraction
of blocks its conditional single-decoy hit probability is
>=N^(-B0) for a fixed B0. This permits small hit probabilities
and **different** corroborating lists in the different blocks.
With h0=ceil(n^2 N^B0) the conditional chance of missing any
of these blocks is <=g exp(-n^2); thus a>=N^(-A)/2 eventually.
This use of fresh independent retries must fix the candidate
first. Include only tapes shared across validations in w here.
The extra h0 and g factors in checking occur only in issuance,
never in the physical price.

This step needs no a priori assertion that all but o(g)
groups are inactive and does not ask two independent full
patterns to collide. For example take a literal response
that records exactly the first floor(sqrt(g)) symbols and
always passes the utility test in an abstract model. Only
the blocks touching these groups can miss for a validator
that otherwise copies that prefix from outside. Their
fraction is <=m/sqrt(g), while the full collision probability
is l^(-floor(sqrt(g))). Conversely one cannot treat choosing
a list after looking at c as a successful validation. That
would allow a singleton list even if c spelled out all of z.
When only one z has a valid proposal, log(1/a)=g log l,
and the bound does not imply small variation.

## 4. Remaining step

Prove the indicated hit and utility bounds for a specific
short publication or another construction. In particular
the extra omissions can make the augmented optimizer
inconsistent, and even a consistent extension can print a
different program. Agreement of evaluated answers alone
does not count. The inequalities above prove a comparison
from an actual validation rate; they do not supply that
rate for general inputs. The target remains unrestricted
comparison B of [the plan](plan.md), not a security claim
about a new distribution.
