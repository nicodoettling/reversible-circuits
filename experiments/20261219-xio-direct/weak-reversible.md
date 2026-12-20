# Q109. From one weak full-register prediction to comparison B

20 December 2026. **Author proof of a general transfer. Missing
predictor.** [December B](plan.md), [Q108](exact-probes.md). No
external security or mixing theorem in the transfer. The supplied
input itself is a perfect short predictor if one ignores comparison.
The new feature relative to [Q70](abstaining-votes.md) is that
the predictor is an **ordinary reversible circuit using all n
wires**, including all its intermediate gates, with just one
designated output bit. There is no depth or read bound. We do not
require even one prescribed value of the remaining n-1 outputs.
This is not a reduction to a private scalar branching program
followed by a separate array assumption.

## 1. Sufficient task, not a premise

Let N=2^n and fix any polynomial size bound s(n) for positive
NOT/CNOT/Toffoli words (distinct wires, rightmost acts first).
Use a rational constant 0<alpha<=1/4, and put

    d=floor(alpha n/10000),  rho=2^(-d),  E=rho N,
    L=2^floor((1/2-alpha)n).

For either orientation of the input permutation P and any one of
its output bits f, give the generator the actual input spelling and
an explicit set T of E distinct n-bit inputs. It may inspect all
input and output records. In bounded poly(N,s) work seek a proposal
Z: a positive reversible word on n wires of length <=L, a designated
bit of its output and optional polarity. A blank is allowed. Keep
the candidate only when, writing g(x)=1 on a correct prediction,
-1 otherwise,

    |sum_{x in T} g(x)| >= rho E.                                (109.1)

Orient it with positive sign. Require success with probability
>=N^(-C) for some fixed positive integer C, for every such query.
Every success can be checked. For comparison require negligible
gap in N for the **whole word, bit designation and final polarity,
or blank**,
given both equivalent inputs, orientation, bit and T, at all
nonuniform poly(N) sizes. This gap is uniform over all these choices,
including unequal-length descriptions. Statistical distance suffices;
a rule using only the table automatically gives zero gap. No
comparison of raw discarded information or conditioning on success
is required. This is an algorithm still to construct. It is not a
new hardness assumption.

**Conclusion if supplied.** A bounded poly(N,s) compiler giving
exact positive words on the same wires for every tape, eventual
common length

    2^floor((1-alpha/1000000)n),

and negligible-in-N gap for the complete words with both inputs
given and polynomially many independent calls. With deterministic
table-only proposals for capped weights directly, the transfer
also permits identical words.

## 2. Selecting candidates

Use [Q70 Sections 2-3](abstaining-votes.md) at the full dimension,
without abstentions. Here are the details to check the changed
candidate alphabet. For a distribution w capped by 1/E, round the
fractional entries E w_x in pairs to obtain a set T of size E.
Transfer in opposite directions to either endpoint, choosing
probabilities preserving the means. At least one new entry is
integral each time. For a fixed subset U, the exponential moment
of its final size inside T is bounded by the initial product

    product_{x in U} (1+E w_x (exp(t)-1)).

Indeed it is a supermartingale during rounding by concavity in
the transfer. At |t|<=1 subtract the mean in the exponent and
bound the result by exp(E t^2). Apply this to the agreement set
of each candidate; except with probability exp(-Omega(rho^2 E))
its signed average differs from sum w_x g(x) by <=rho/2.
The logarithm of the number of oriented candidates is
O((L+1) log(n+2)), negligible relative to rho^2 E. Thus the same
T works for **all** candidates with overwhelming probability.

Start uniform. In each of H=ceil(256(n+1)/rho^2) rounds use a
fresh T, try J=ceil(16 n^2 N^C) proposals, and take the first
oriented success with w-mean >=rho/2. Abort to fallback on failure.
The chance of failure in any round conditional on an honest
history is negligible. Update w with lambda=rho/8 by multiplying
w_x by 1-lambda g(x), then scale to mass one subject to the cap,
saturating largest entries first. For any comparator v with the
same cap the relative entropy change is at most

    lambda sum v_x g(x) + lambda^2 - lambda rho/2.

For the cap step, the log ratio of new mass to normalized uncapped
mass is constant off saturation and lower on saturation. Its
v-average is thus at least the new law's average, which is
nonnegative. The rest is -log(1-z)<=z+z^2 for |z|<=1/4 and
log(1-z)<=-z. If E points finished tied or wrong, use v uniform
there and sum: the decrease exceeds log N, impossible. Take
majority (ties go to zero) and list the <E actual mistakes by
the common endpoint table.

All probability and arithmetic operations of the algorithm use
bounded work: integer numerators under one denominator grow by
O(n+d+1) bits per update after clearing dyadic factors and
rescaling the unsaturated mass. Pair rounding preserves the
denominator. Use at most n^2 uniform integer rejection attempts
per rational coin, each with success probability at least 1/2;
an exhaustion is charged as failure. For table-only proposals
the law before fallback is table-only as well. A purely deterministic
variant requires a deterministic table-only predictor for capped w
directly, with w-mean >=rho/2 after orientation. The probabilistic
argument alone would not justify an efficient deterministic search
through rounding tapes.

## 3. Routing a word, not a Boolean formula

Use the deterministic full affine charts of P7 Sections 3-6 at
b=floor(d/16), M=2^b, m=n-b, l=b+ceil(b/2), fixed d_tag large
enough, K=2^d_tag. The source and convention are recorded in
[Q106 Section 2](bank-charts.md). Here the affine changes mix the
**whole** side, not parts. For precision, under unconditioned
affine maps and biases, two distinct records have independent
images on each side. Thus the expected sum of squared dyadic
discrepancies is <=(m+1)(b+1)N. At a transition the number of
specified bits is m-1+l. Count tuples with d_tag differences
independent on each side; their expected number over all steps
is <=m N 2^(-(ceil(b/2)-1)d_tag)=o(1) with
d_tag=ceil(10^7/alpha). Use the singularity indicator and
conditional expectations of [Q32 Section 2](fixed-subcubes.md)
without constrained columns. The maps are invertible, with
constant load per query and total discrepancy plus deletions
<=poly(n) N/sqrt(M). All choices use only P.

In a query let the more specified side be the input of the
orientation being read (forward or inverse), breaking ties
deterministically. There are e_x>=n/2 specified bits on that
side, counting the tag constants. At an end specify one complete
side. Enumerate the n-e_x missing bits. Within a proposal slot
let u be the externally varying main bits of this side, and v
those of the other side. There is a subtlety: x must be an
affine injection of **all** the varying bits in order to call
Q108 with no further copies. If x simply ignores v the conclusion
does not follow. Instead, for each enumerated value w on the
missing bits, use as completion

    w XOR (v padded with zeros).

Indeed if l_x is the fixed tag length on this side, then
n-e_x-|v|=b+1-l_x>=0. For a fixed slot w the inverse side chart
now produces an affine injection of (u,v). For a fixed address
(u,v) the list of x values is merely permuted, with no omission
or duplication. At an end there is no v, and fixing three more
external bits to a pattern simply specializes the injection.

The physical local register consists of the slot wires plus the
distinguishing wire in a transition, or the slot wires and the
three temporarily pinned wires in the endpoint counter. It has
at least five available patterns and at least three wires eventually.
For each selected Z read the designated bit there using Q108
with eta=alpha/8. This yields a conditional triple on specified
local labels with no initialized bits. Convert to a 5-cycle and
combine predicates by the P7 whole-product rules. A depth-h
fan-in-two AND/NOT circuit above such leaves costs O(4^h) leaf
copies by commutation, with a final constant conversion cost.

## 4. Repair the counts, not the individual bits

A majority of H bits costs depth <=100 log2(H+2)+O(1) over that
basis: use carry-save reduction of triples of binary rows to two
(XOR of three and the majority carry, at most 16 levels per step),
then ripple-add the last two and compare to the threshold. The row
count minus two falls by a factor at most 2/3 at each step. The
final word lengths in bits for arithmetic are <=ceil(log2(H+1))+1.
The constant 100 covers these stages as in Q70 Section 4. All
chart and literal filters above these predictions cost another
O(log n) levels, since K is fixed. With Q108 the cost of the
**uncorrected** parity of selected records in one query is at most

    poly(n) 2^(n/2) (H+2)^200 2^(alpha n/8) (L+1)
        <= 2^(n-7 alpha n/8 + 400d + o(n)).                     (109.2)

The XOR across exponentially many candidates costs linear in their
total price by converting conditional cycles to a common double
swap. This gives a parity on all local states, which can again
be turned into a conditional cycle. The uncorrected graph may
have high load or even be many-to-one.

For clarity fix an orientation and let F denote the whole map
of n predicted bits. It differs from the true oriented map on
<n E inputs. Consider one parity needed by the P7 decoder,
including a tag, projection filter, deletion conditions and
possible individual bit test. By the bijective slot reordering
above, before repair this parity is exactly the sum over records
(x,F(x)) satisfying the specified tests. For each erroneous x,
XOR out its predicted record and XOR in its actual record.
A **fixed** record has one prescribed full external address,
including the bits on the other side. The cost of this correction
is therefore <=poly(n) E for the entire query. Include tag
and filter tests on that particular record. In the inverse
orientation the original-input projection is on the other side
of the oriented record; apply it to the correct coordinate there.
The same correction applies at the ends before deciding retention.
It is essential to correct **after** summing over all w. A given
erroneous x need not occupy the same slot at different values of v.

Now each count is exact. Apply the P7 singleton isolation, ranking,
endpoint comparisons and transitions as in [Q106 Sections 4-5](
bank-charts.md), using binary counts. Only the true counts face
the K-record promise. By (109.2) the corrected price B per
Boolean query, including the polynomial isolation overhead, is
<=poly(n) N 2^(-d). The total price is at most

    poly(n)(N/sqrt(M) + M^5 B + M 2^l B)
         <= 2^(n-d/32+o(n)).

This allows the length in Section 1 with spare gates. Evaluate and
repair the sparse even residual, verify the full permutation, and
pad as in Q32. On any failure use the supplied original padded.
For n>=2 the public length is the maximum of the announced one
and s(n)+6, using deterministic NOT pairs and the five-letter
identity for odd surplus. At finitely many startup sizes use
canonical shortest enumeration through s(n), empty at n=0,
respect the two different length parities at n=1.

## 5. Whole-word comparison

Preallocate 2n H J proposal positions. Switch one at a time in
the complete pre-fallback computation, using a fixed dummy upon
any failure. For a fixed history the set T and other public fields
are fixed before the proposal. A nonuniform test may hardwire
them and both sources, simulate subsequent steps including future
choices of the weights, and apply the final test. Only retained
data, the public table and common computations enter the printer.
In particular Q108 choices and the two lists of graph errors are
generated from that information. Unused positions cost nothing.
With per-query gap beta at the enlarged polynomial size, the total
gap is at most 2n H J beta plus negligible honest failure charges.
All generation, verification, exact arithmetic and intermediate
tables have polynomial cost in N and s for fixed constants.
For q independent fresh words use q times this bound with the
test size enlarged to cover the other generations. The same
calculation works in total variation without restricting tests.
On honest failure the actual fallback is always correct, even if
the supplied word differs in length or spelling.

**What is still missing.** A procedure meeting (109.1) and the
marked comparison for all short sources. No condition is asked
of a solver for an external problem. Taking Z equal to the
oriented source proves utility alone; publishing that spelling
has no justified comparison. Conversely a common truth-table
lookup does not meet the price. This transfer does not require
that the hypothesis achieve any global permutation agreement,
that both endpoints admit the same short spelling as input, or
that the other n-1 answers be private independently of the
complete-word requirement.
