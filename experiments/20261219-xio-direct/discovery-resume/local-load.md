# Local signed loads instead of a law on permutations

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](local-load-checkpoint.md), [Q142](../frequency-transport.md),
[Q134](../component-probes.md), [Q141](../prefix-laws.md),
[Q24](../orbit-copies.md). **Unconditional transfer and
discovery in priced families. Unrestricted coverage open.**
No premise and no experiments.

## 1. Statement

Use the [December B](../plan.md) contract: N=2^n, any fixed
polynomial source bound s, positive n-wire NOT/CNOT/Toffoli
words on distinct wires with unordered controls, rightmost
gate acting first. Write P for the common permutation.
Fix rational 0<eta<=1/32 and take

    m=floor(eta n), D=2^m, rho=1/D, L=2^floor(eta n/4).

Use a polynomial-in-N,s public list of pieces j. Piece j
has domain A_j, a sign s_j(x) in {+1,-1} on that domain,
and maps x to Q_j(x), where Q_j is any positive word of
length <=L. Blanks are allowed and removed before use.
Membership and sign must be available as conditional
triples on any specified m-bit prefix labels under the
substitution x=(c,z) for fixed c, with price <=L 2^o(n).
Ordinary shallow formulas of polylog(n) depth over bits of
public length-L words meet this via Q134; charge actual
duplication. All program production and evaluation must
be deterministic table-only and bounded polynomial in N,s.

For dyadic powers of two B,W>=1 seek nonnegative rational
weights w_j satisfying

    sum_j w_j <= B,                 B W^2 <= N^(1-6 eta),
    sum_(j:x in A_j) w_j <= 1      for each x,
    sum_(j:y in Q_j(A_j)) w_j <= 1 for each y.                  (1)

Set

    F_xy = sum_(j:x in A_j,Q_j(x)=y) w_j s_j(x).

Require

    F_(x,P(x)) >= 1/W,       F_xy <= 1/(16W) if y!=P(x).        (2)

Allow arbitrary overlap and opposite votes at exactly
the same edge. In particular a full signed operator can
be divided into local input pieces with different signs,
or assembled by different hypotheses on different sets.
Neither a coloring into disjoint trees nor an efficient
global map implementing any one color is required.

**Theorem.** A passing public construction gives deterministic
poly(N,s) compilation with eventual common length
2^floor((1-eta/400)n) and zero full-word comparison gap,
also given both spellings of unequal lengths and under
polynomially many fresh calls. On failure retain exactness
and public length only. The weights can be discovered
given an exact linear pricing procedure, with slack below.
In particular there is no condition on the frequency of
any witness among words. A hidden source spelling itself
would give B=W=1; this is not a public construction.

Compared to treating every partial word as a separate
global trial, the dependence is B W^2, not B^2 W^2.
E.g. B can approach N^(1-6 eta) for constant W even
when no convenient tree groups the pieces. The signed
signal need not determine which occurrences to trust.

## 2. Fractional search

Use a pricing oracle for the maximum over single pieces
and the empty piece of

    sum_(x in A_j) (s_j(x) C_(x,Q_j(x)) - a_x - b_(Q_j(x)))    (3)

for rational C and nonnegative a,b. It must return a
maximizing piece with its implementation, not just the
value. A finite explicit menu suffices. More generally
the following search only prints polynomially many
pieces, even for an implicit class.

Use one question per inequality of (1) on vertices
and of (2) on pairs. Write each one as an expected
gain >=0 under a distribution on single pieces: divide
w by B and fill to probability one with empty, target
gain equal to signed contribution minus the target
divided by B, wrong-pair gain the opposite with its
own bound, and vertex gain 1/B minus its incidence.
The empty piece has zero contributions and incidences
before adding constants. All gains have magnitude <=2.
Let delta=1/(32 B W), lambda=delta/16. Initialize unit
question weights. At each round use (3) to maximize
weighted gain, stopping on strictly negative maximum.
For feasible (1)-(2) the maximum is nonnegative by
averaging. Multiply each question weight by
(1 - lambda g) for its gain g.

Take R=ceil(256(n+1)/delta^2) rounds. Total weight never
increases; a gain average below -delta would give that
question final log weight at least
R(lambda delta-4 lambda^2)>ln(N^2+2N), using
ln(1-v)>=-v-v^2 for |v|<=1/2. Thus either a trial
fails or the empirical law times B gives total <=B,
loads <=1+1/(32W), true entries >=31/(32W) and
wrong entries <=3/(32W). Divide the returned weights
by two. Below we use just

    loads <=1, total <=B, true >=31/(64W), wrong <=3/(64W).

All weights and prices have polynomial bit length
by the common dyadic factors and polynomial round bound.
Try the polynomially many B,W and public family options
with fixed ties. An approximate search returning any
nonnegative weighted gain each round works too, without
a guarantee it will always find one.

## 3. Simultaneous activation and frequency selection

One draw independently activates each piece j with odds
rho w_j, i.e. probability rho w_j/(1+rho w_j). On x
output a signed image **only if exactly one active piece
covers x**. Otherwise abstain. The probabilities of unique
hits are

    Pr[j unique at x] = rho w_j h_x,    x in A_j,
    h_x = product_(k:x in A_k) (1+rho w_k)^(-1) >= 1-rho.

The last bound is a union bound. Hence p_xy, the probability
of reporting y on x, and u_xy, the signed probability,
are rho h_x times the corresponding absolute and signed
sums. The multiplier is common across a row even for
large cancellations. With W0=4 D W,

    u_(x,P(x)) >= 1/W0,       u_xy <= 1/(4W0) otherwise,

eventually. The draw is not a permutation and can
have no single global sign. Nevertheless for each pair
its signed random variable is still in {-1,0,1},
with second moment p_xy. Different draws are independent.

Use exactly Q142 Sections 2-3 with W0 in place of its W:
K=4096(n+1), K W0^2 draws, H0=K W0, scales
r=1/W0,2/W0,...,1 and

    q_r=K/r,                t_r=K r W0^2.

For clarity, impose Q142's requirements on reported
images only: frequency f through H0 within p/2 of p
for p>=1/W0, occurrence through q_r for p>=r/2,
and signed mean through t_r within 1/(4W0) of u for
p<=4r. Its elementary exponential estimates bound the
expected number of violations by o(1) even for this
list (W0=poly(N)). Require candidate i<=q_r to report
y, be first to do so, have r the dyadic scale rounded
down from f with floor 1/W0, and have signed mean
strictly above 1/(2W0). As there p<=4r at this scale;
the true image also has p>=r/2. Exactly one occurrence
is selected at each input, with the right image.

## 4. Paying only for selected output conflicts

Call a reported (x,y) conflicted if **any other active
piece in that draw** has y in its image of its domain.
This intentionally includes pieces that would abstain
at their own inputs. Conditional on j being unique at
x, all pieces through x have fixed activation and the
remaining coins are unchanged. By the output load,
the conflict probability is at most rho. There is
no second input in j itself mapping to y.

Count conflicts only on the **first report of P(x)**
at each x in the entire list, if any. This event of
being first requires only absences in earlier independent
draws; the expectation of the count U is <=rho N.
When the frequency requirements hold this is exactly
the occurrence selected by the program as far as
conflict charges are concerned. We do not condition
the expectation on those requirements.

Let J_i be the number of active pieces in draw i. Write
S_h=sum_(i<=h) (1+J_i). Before fixing any activations put

    Z=sum_r (q_r S_(t_r) + t_r S_(q_r)),
    Z0=2 (1+log2 W0) K^2 W0^2 (1+rho B).

The two summands charge the list and the repeated candidate,
respectively, in each of the q_r times t_r comparisons.
Since E S_h<=h(1+rho B) and q_r t_r=K^2 W0^2, E Z<=Z0
including both charges, even where the prefixes overlap.
Use **one joint objective** throughout. Fix the activations
one bit at a time by minimizing conditional expectations of

    #frequency violations + U/(4 rho N) + Z/(4 Z0).

This begins at most o(1)+1/4+1/4<1, with the factor
two already in Z0, and yields no frequency violations,
U<=4 rho N and Z<=4 Z0. Every computation is rational
and polynomial: for each pair in each partly fixed draw,
sum the probabilities of individual unique reporters
using independent remaining coins. For the probability
of a conflicted report with given reporter j, hold all
its required activations fixed and subtract the event
with every other piece covering y also off. The first
report probabilities use the product of earlier absences.
For the frequency events convolve the individual distributions
on -1,0,1 over the required prefix (or 0,1 for counts).
Z uses marginal activations only. Products of all coin
denominators have polynomial bit length; no sampling
algorithm or confidence bound on compiler tapes is needed.

## 5. One conjugation for the entire draw

Fix an m-bit prefix c, with remaining context z. Take
four other distinct prefixes a,b,f,g. Use conditional
triples on these labels as in Q134. For a fixed draw i
its reporting flag at x=(c,z) is the exactly-one test
on the active domain bits. Its candidate bits and sign,
when reporting, are XORs of the corresponding active
values gated on their domains. Use the Q141 Section 3
small-modulus tests and the common double swap for XOR.
This costs (1+J_i)(L+1) 2^o(n) per bit including validity.
For comparing candidate i to many other reports, repeated
copies of the candidate could be expensive. The following
detail avoids charging t_r J_i for every candidate.

At each scale the sum of those repeated copies is
bounded by t_r S_(q_r), the second term already included
in Section 4. The list side costs q_r S_(t_r). Thus the
total per c of all acceptance triples is <=(L+1) Z 2^o(n).
Indeed each comparison uses both reporting flags and a
balanced AND of n bit equalities, with signs at the
counted occurrence, followed by a constant number of
threshold tests on at most t_r comparisons. An abstention
does not count even if the arbitrary output bits coincide.
Internal thresholds in the flags add only a fixed number
of levels of Q141's 2^o(n) overhead. The order used for
frequencies, first hits and selection is unchanged.

For each trial i that is a candidate at a scale construct
a permutation V_i on the real n wires as follows. In each
active Q_j modify each gate to omit its transpositions
touching **any** of a,b,f,g as prefixes. This is the
Q142 Section 4 implementation with four strings in the
trie instead of two. It uses no test of the target bit,
at most m+2 controls and a spare eventually. Write Z_j
for this modified word. For that piece take the triple

    ((a,z),(c,z),(b,z))

conditioned on x in A_j and on its **original entire
trajectory** avoiding the four helper regions. Conjugate
by Z_j on the left and its inverse on the right. The
condition can be implemented by Q134 on all prefixes of
Q_j and the original affine injection, using a balanced
AND for avoidance. A fan-in-two AND of O(n(L+1)) flags
by the triple commutator uses O((n(L+1))^2) copies of
its largest input program. Hence <=(L+1)^3 2^o(n)
per piece including the literal conjugation. This
explicitly pays even for L exponential in n. The result
acts just by triples

    ((a,z), Q_j(c,z), (b,z))

on the indicated inputs. In particular an unsafe
*unselected* piece cannot introduce an unexpected
collision by its modified trajectory. Let V_i be the
ordered product of these completed programs. It fixes
both f,g regions pointwise. It is not asserted to
realize a partial map on all the primary inputs.

Now conjugate **one** acceptance triple for (r,i),

    ((f,z),(a,z),(g,z)),

by V_i. On a selected, safe and unconflicted input
the triple containing (a,z) inside V_i was disjoint
from all other inner triples: uniqueness at x,
injectivity inside the piece, output nonconflict and
avoidance of all helpers give these disjointnesses.
Thus the new accepted triple is

    ((f,z), P(c,z), (g,z)).

Even when inner conflicts elsewhere are arbitrary,
V_i is a permutation, so deleting a bad accepted
triple **after** conjugation costs at most three points
of Hamming discrepancy. No copy of the large selection
program was made per active piece.

For each c choose the four helpers minimizing selected
trajectory violations, by exhaustive scans after fixing
all draws. A uniform distinct tuple costs at most
4(L+1)/(D-1) per selected input. Thus summed over c
there are at most

    e <= 4 rho N + 4(L+1)N/(D-1)

bad accepted triples including conflicts. Let V_c be
the product of the outer conjugates and V_c* the same
product with the bad triples omitted. The remaining
triples are mutually disjoint by true bijectivity and
selection uniqueness. Therefore V_c* maps (f,z) to
P(c,z) on every good input. The total discrepancy
between actual and ideal products is <=3e by
bi-invariance. Inner unselected triples are not
counted in this last bound.

## 6. Price, assembly and boundaries

As in Q142 Section 5, conjugate a suffix flip on the
f region by V_c, and multiply over c. For V_c* each
pair with both inputs good has the desired image pair.
At most e bad pairs cost four points each. Restoring
the actual conjugators costs <=6e more. This implements
each needed P T_j P^(-1) up to <=10e points, repaired
exactly by Q24 Section 1 since both products are even.
The price per conjugate including every copy is

    2^o(n) [ D (L+1)^3 W0^2 (1+rho B) + e ]
       <= N^(1-3 eta/4+o(1)).

Indeed the first term is at most
2^o(n) D^3 (L+1)^3 B W^2 times a constant,
<=N^(1-9 eta/4+o(1)). The linear dependence on B
is used here. Take k=floor(eta n/2), d0=floor(k/100)
and use Q24 Section 2 on P^(-1) then invert, exactly
as in Q142. Its poly(n)(N/2^d0 + 2^(28d0) N/2^floor(k/2))
fits the asserted length with slack. Verify all images
and use Q142 padding by lengths two and five, public
maximum with s(n)+6 for n>=2, canonical finite startup,
empty n=0 and the n=1 parity convention. Fallback on
failed search or verification is the verified padded
source without comparison claim.

At W=1 equality in (1)-(2) forces every covering
positive-weight occurrence to report the true image
with positive sign and every row saturated. In general
several opposite copies must remain separate for
activation, and a first hit may carry negative sign.
The signed count, not the sign of that first hit,
determines acceptance. Empty draws abstain everywhere.
If two reports in a draw meet at one output, an
arbitrary product of their triples need not transport
either correctly; the conflict term cannot just be
discarded.

**First gap.** Provide a price oracle or successful
nonnegative-gain responses for all the needed rounds
under the full short-source promise. See
[endpoint search](endpoint-search.md) for what can
be optimized and what remains unproved.
