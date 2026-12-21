# Q144. Extracting a matching at different thresholds

21 December 2026. **Author proof of a constructive sufficiency
result. General discovery is open.** [Contract](plan.md),
[frequency transport](frequency-transport.md), [votes](prefix-laws.md),
[probes](component-probes.md), [assembly](orbit-copies.md).

## 1. Statement

Take Q142 Section 1 verbatim (positive n-wire NOT/CNOT/Toffoli,
rightmost first, same N, eta, W, m, D, L and table-only algorithm),
except replace (142.1) as follows. In the signed experiment let

    h_x = u_(x,P(x)),     h_x >= 1/W.
    u_xy <= (1-rho) min(h_x, h_(P^(-1)(y)))   for y != P(x).    (144.1)

Here 0<rho<=1/2 is public rational, inverse polynomial in n or
larger, with polynomial bit description. No absolute upper bound
on wrong entries beyond (144.1) is required. The maximum in each
row and in each column is at the intended matching. The two
endpoints share the *same* score for their matched edge. This is
one signed graph, not separate experiments for the two directions.
Q142 meets this condition with rho=1/2. For example take a block
of rows on which a mixture puts 2/3 on the right answer and 1/3
on a fixed alternative derangement; on another block alternate
the wrong answer among W-1 disjoint shifts, with probabilities
chosen so that the right answer has mass 2/W and each wrong one
at most 1/W. For W>6 no global cutoff can separate all answers.
For powers of two use blocks of W and bit-string translations
within each block (XOR by a fixed offset for each shift). Repeat
the same two choices on successive pairs of blocks. Take the
joint mixture as the product of the two
choices. These are simultaneous permutations, not independent
choices for each point. This example separates score tests on
one supplied law, not the families of compilable endpoints.

**Claim.** The conclusion of Q142 holds with unchanged exponents:
a deterministic bounded poly(N,s) algorithm returns the identical
same-wire positive word of eventual length 2^floor((1-eta/400)n)
on every spelling of a passing table. In particular comparison B
has gap zero given any pair of equivalent sources including unequal
lengths, even for the full words in any number of fresh calls.
The missing step is still producing the experiment from P for all
short source tables. This is not a new security assumption.

## 2. A threshold graph with a locally isolated edge

Use Q142 Section 2 with

    b = rho/32,          K = ceil(256(n+1)/b^2),
    H = K W,             q_r = K/r,           t_r = K r W^2.

Keep (1) and (2) there. Tighten the error in (3) to b/W. For
p<=4r the signed exponential moment bound there at a=+/- b/(8rW)
gives each tail <=exp(-K b^2/16). This and the other two bounds
again give fewer than one failure in expectation. The same
count convolution and conditional expectation calculation fixes
the list publicly, with polynomial bit costs. Use the same first
occurrence and frequency bin r for each x,y as in Q142 Section 3.
Call an edge represented if the first occurrence is within q_r.
Each matched edge is represented, and every represented edge's
signed score v_xy through its own t_r satisfies

    |v_xy - u_xy| <= b/W.

The bin choice and count depend only on x,y and the list, not on
the threshold used below. In particular v_(x,P(x)) >= (1-b)h_x.
For either incident true score h, any represented wrong edge has
observed score <=(1-rho+b)h, which is **strictly** below the
observed true score at that endpoint divided by 1+rho/4, since
(1+rho/4)(1-rho+b)<1-b.

For j>=0 put theta_j=(1+rho/4)^j/(2W) through the first threshold
above one. There are poly(n) terms and their rational descriptions
have poly(n) bits. Let G_j be all represented edges with v>=theta_j.
For a row x define F_j(x) by

    row x meets G_j but does not meet G_(j+1).                   (144.2)

Use only j before the final empty graph. Precisely one flag is
true per x. At that j the edge (x,P(x)) is isolated in G_j at
**both** endpoints: its observed score is <(1+rho/4) theta_j.
This holds even when G_j contains arbitrarily many collisions
away from the selected rows. It would not follow from the
row inequalities alone.

At fixed prefix c, with x=(c,z), each edge test at candidate (r,i)
is the Q142 Section 3 test with this threshold. For the threshold
comparison one need only precompute ceil(theta_j t_r), an integer
of O(n+log K) bits. Both existence tests in (144.2) are thresholds
on sums of candidate tests, by Q141 Section 3. Thus **one** flag
on the entire context, as a conditional triple, costs

    (L+1) 2^o(n) W^2,                                            (144.3)

by sum_r q_r t_r = (1+log2 W) K^2 W^2. The extra threshold layer
adds only a polynomial factor since the CRT sign computation does
not replicate an individual summand more than poly(n) times.
Attaching a whole copy of this flag to every proposal would lose
the claimed bound.

## 3. Filter the completed permutation, not its factors

For each c choose four distinct helper prefixes a,b0,g,h different
from c. Suppress every swap touching these helper regions in every
gate of Q_i, obtaining Z_i as in Q142 Section 4. The trie now has
four forbidden strings, so the same poly(n) overhead suffices.
All helpers are fixed pointwise by every completed Z_i.

For the current j and all candidates print the Q142 product V_j
of conjugated triples, replacing its test with

    edge (x,Q_i(x)) present via (r,i) in G_j
                     AND  Z_i(x) = Q_i(x).                      (144.4)

This last comparison matters: a redirected **wrong** edge could
otherwise hit a selected destination. It costs (L+1) 2^o(n) by
Q134 for both words and balanced bit comparisons. Thus each V_j
costs (144.3), and its actual factors on selected suffixes are

    ((a,z), Q_i(c,z), (b0,z)).

No middle point is in the helper regions because Z_i fixes those
regions. V_j fixes all g,h points. For a suffix with F_j true,
either (144.4) retained its true edge and V_j(a,z)=P(c,z), or
it dropped that edge and V_j(a,z)=(a,z). Indeed no other triple
can touch either of its auxiliary points or its true destination,
by isolation and the equality check. There is no assertion about
the images of unselected a points.

Now print V_j B_j V_j^(-1), where B_j is the triple

    ((a,z), (g,z), (h,z))  conditional on F_j(c,z).

The flag computed here uses the **original** graphs, without the
check against Z_i. The product over j thus consists of precisely
one triple per z. Its first entry is P(c,z) if retained and
(a,z) otherwise, and the other entries are (g,z),(h,z).
These triples are disjoint by bijectivity and the helper guards.
Call the product U_c. It maps (h,z) to the desired destination
on every retained row, regardless of the ordering of the many
other factors in V_j. The total price is still (144.3).

Choose the four helpers by minimizing the number of unretained
true edges over the helper choices. A uniform choice meets the
original trajectory of the unique selected occurrence for an x
with probability <=4(L+1)/(D-1). A missed trajectory implies
retention. Thus the total number E of unretained edges satisfies

    E <= 4(L+1) N/(D-1).

No charge for trajectories of other proposals is necessary.
All choices can be made by polynomial table scans after fixing
the trials. For each low suffix bit conjugate its flip on prefix
h by U_c, and multiply over c. Only pairs containing an unretained
record can be wrong, at most four points per pair by Hamming
bi-invariance. Repair the exact even residual on <=4E points
using Q24 Section 1. Each conjugate therefore costs

    (L+1) 2^o(n) (D W^2 + N/D).

Now use Q142 Section 5 without change, including the inversion
orientation, finite conventions, verification and padding. No
n-wire register is initialized at any point.

## 4. What is still needed

It suffices to find a signed list with incident score separation.
A true edge can now have a smaller score than arbitrarily many
wrong edges elsewhere. It is not enough just to cover every x
once, or to have a sufficiently large number of agreements on
average. The dictionary obstruction of Q143 Section 6 still
applies because the true lower bounds did not change.

## 5. Check

Base 146675c plus the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_local_winners.py

[Script](check_local_winners.py), [raw counts](local-winners-results.json).
At W=16, rho=1/2 use fixed periodic lists with exact empirical
scores, not the asymptotic existence bound. The two classes have
true scores 1/8 and 2/3, a wrong score is 1/3, and the two selected
threshold indices are 11 and 25. On 6 and 7 wires the check tries
all 2,240 helper choices over eight instances and all prefixes.
It checks the selected edges, full overlapping products and
discrepancy on every helper choice, then 27 complete conjugates
with repair. With the equality in (144.4) deliberately omitted
there were 1,448 lost destinations **among retained true edges**
over those trials. The example uses an identity subword whose
high flips can be suppressed while its low flips remain.
No retained true edge was lost with the check in place. These
permutation-level tests do not establish the concentration,
literal gate counts or availability of a general experiment.
