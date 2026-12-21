# Issuing a shift check from private accumulator words

Role 2, 146675c with direct drafts. [Checkpoint](adaptive-xor-checkpoint.md),
[Q215](../xor-slice.md), [cover scope](../table-only-scope.md),
[sparse triple](../binary-route/fold.md), [Q134](../component-probes.md),
[contract](../plan.md). **Partial construction.** I give a procedure
and a proved success formula, not a hypothesis on a new distribution.
The guarantee falls short at the actual exponential number of terms.
No table-only reconstruction or comparison from a private witness
alone is claimed.

## 1. Scope and output

Take any fixed polynomial bound s(n) and a supplied positive n-wire
NOT/CNOT/Toffoli word R for P, distinct wires, unordered controls,
rightmost first. N=2^n. Use the Q215 item 1 cover as a resource,
distinguishing two meanings. Write a for its saving, rational
0<a<=1/4, and set

    f=floor(a n/10^7), q=2^(2f), E0=floor(N^(1-a)),
    r0=floor(a n/8), J0=2^r0, H0=N/J0.

The original list has q n-wire words of length <=E0 covering P
except on <=N 2^(-7f) inputs. I also make fresh cover calls on
other n-wire words of **fixed polynomial length**, at the same
parameters, with the same whole-list comparison for equivalent
inputs given both spellings and the same negligible failure.
Thus this uses the reusable polynomial-source cover interpretation,
not just a single list for P. No generation of the covers from a
cryptographic primitive is asserted. For a single P list only
the last step with whatever selection has already been obtained
is available. A call returning a bad cover can be replaced by a
fixed blank after checking; all uses of comparison are for full
lists or blank, not conditioned on a rare good event.

Choose a fixed positive integer A and

    p0=2^(-ceil(A log2(n+2))), D=4f, s0=2f,
    m=ceil(16 D (D+1)/p0), g=1/(4 m p0).

The auxiliary source length needed is O(m(s(n)+(n+1)^6)).
Eventual inequalities are understood throughout. The output
of the selection step is a bitwise readable map P0 taking an
image from the supplied P cover at each x. Except for negligible
failure,

    delta = Pr_x[P0(x)!=P(x)] <= p0 + 2^(-7f).                  (1)

Crucially there is no q multiplying p0. P0 need not be bijective.

For the actual question use Q215 parameters at alpha=a/16,
e=floor(alpha n/10^7), t=e+5, r=floor(alpha n/8), and uniform
independent shifts and matrices of the specified lengths. I print
an n-wire word of length <=floor(N^(1-alpha)) returning a proposed
t-bit label on (u,0) for

    Z_d(u) = XOR_i M_i P(u+b_i,c_i).

For any polynomial-in-N number K of terms with log2 K<=8e+O(log n),
its mean agreement conditional on a successful selection (independent
of d) is **exactly**

    2^(-t) + (1-2^(-t))(1-delta)^K.                           (2)

The full output including d compares under the stated cover usage.
This is the low-label version, not a claim to hit P(u,Z_d(u))
by subsequently applying the private R. In Q215 Sections 2-3 one
can compare a proposed label directly with the current sum instead
of comparing the P-images: replace (215.4) by equality of the
proposed label and C(u)+M_i z. The rank bound is unchanged and no
lookup of the outer P is needed. The comparison for this version
must still include d and all of the proposed word.

## 2. A polynomial private source with a large moving label

The following operations use the **given spelling** at every
step. Split an address as (u,h,z,w), widths n-r0, r0-D-s0, D,
s0. Here u belongs to the auxiliary check, not the final one.
Work first on w=0. Sample m independent steps. A step chooses
a uniform coordinate j in [D], high and low shifts b,c of lengths
n-r0 and r0, and a uniform binary n-bit row a'. On this slice
perform

    z_j += a' P(u+b, c + (h,zero_j(z),0^s0)),                  (3)

with zero_j setting just that bit to zero. This reuses the
other D-1 label bits as **address bits**. It is not a fixed
XOR check. It is reversible since the two members differing
only in z_j use exactly the same argument. The ideal step
fixes all w!=0. A sequence of m such steps has the same
endpoint on any two equivalent R's for fixed choices.

There is an actual polynomial-size approximate implementation
per step. The context outside (z_j,w) is unchanged, and the
argument is an affine injection of it with the other s0+1 bits
pinned. Use (F3) of the sparse triple note with these s0+1
bits as the local register, after the shift and an output
basis change putting a' first (skip a zero row). This realizes
a designated conditional triple up to O(N/2^(2(s0+1))) full
point disagreements by choosing the partner direction minimizing
contacts on the actual table. The choice and **all** effects
even away from the desired points are functions of P and the
step data: the source occurs through conjugation, not a
choice of how a circuit is parsed. Use a second swap at a
fixed nonzero w as parity compensation, decomposing the double
swap into two triples. Conjugate the local labels of each copy
by fixed affine maps sending the three specified labels of
(F3) to the required ones. There is no separate copy for
each value of the D-1 other bits. The ideal extension used
for this estimate includes the second swap and still preserves
w. Only the w=0 action was prescribed for the computation.

Bi-invariance of full permutation disagreement gives at most
O(m N 2^(-2s0)) wrong points for the whole auxiliary word
relative to this extension. No repair table is added to its
private spelling. Its ordinary q cover is the only use of this
new source. Choose (h,z_initial) uniformly **independently of
the cover**, with w=0. For a uniform u, the ideal final label
belongs to the list of z projections of the q outputs on this
input with probability at least

    1 - O(m 2^(-s0)) - 2^(s0-7f) - Pr[bad cover].             (4)

Indeed the sample is uniform on the entire w=0 slice of size
N 2^(-s0). Taking a single fixed initial label in advance
and charging the same bound would not follow. No independence
of hits at different u is used. Even the approximate words
for equivalent R are exactly equivalent to one another,
including on inactive inputs.

## 3. Smoothing with arbitrary capped rivals

For analysis and selection let D0 be a distribution on (x,y),
y!=P(x), with D0_X(x)<=1/(p0 N). At each step and fixed u,h,
assign independent extra coins to **pairs** of labels differing
at the chosen j, using the common x of that pair in (3).
Accept with probability p0 N D0_X(x), reject zero mass, and
on acceptance draw y conditionally at x. Replace P(x) by y on
a fair coin. The publication and all ordinary cover words stay
unchanged. This is a calculation with fresh coins, not another
source call. All these probabilities are used by the generator
on known public tables.

Fix u,h,z_initial. Conditional on the step data, acceptances
and rivals but not the fair coins, write mu for the current
probability vector on the 2^D labels. On each pair a step
either permutes the two masses or averages them. Averaging
occurs if the pair accepts and a'(P(x)+y)=1. Given the previous
data and j, each pair has averaging probability p0/2: its
argument is uniform by the fresh shifts, and the fresh linear
form splits each nonzero difference. Different pairs need not
average independently. We may analyze the evolution without
conditioning on the issued menu, which can depend on all the
steps.

Let U be uniform and B_j average the j-pairs. The conditional
expected squared Euclidean distance to U after the step equals

    ||mu-U||^2 - (p0/2) E_j ||(I-B_j)mu||^2
       <= (1-p0/(2D)) ||mu-U||^2.                             (5)

Indeed orthogonal binary characters diagonalize B_j, killing
the characters containing j. Every nonconstant one is killed
for at least one j. This proof includes deterministic swaps
on unaveraged pairs because they preserve squared norm.
At the end even a set of q labels selected using all step
data and cover coins catches probability at most

    q 2^(-D) + sqrt(q) exp(-m p0/(4D))

in expectation. For each realized vector use Cauchy-Schwarz,
then (5) and Jensen. The extra fair coins are not in the
menu. Together with (4) this gives a drop of >=1/2 eventually,
uniform over all such D0. No claim about the list being uniform
or about the supplied spelling law enters this calculation.

## 4. One live address and the actual vote

Telescope from all true to all modified starting with the
**last** step. Choose the active index i uniformly, and all
step data except its low shift c. For every possible c request
a fresh compared cover of the corresponding actual auxiliary
word. Fix an initial h,z_initial as above for this whole trial.
The earlier ideal steps are true, so the state z^-(u) just
before i is a common table in u. Write

    d0(u)=(h,zero_j(z^-(u)),0^s0).

For each u and each choice a0=0,1 for the increment at i,
form the final label F_(a0)(u) starting from z^-(u) plus
that increment and following the later modified steps,
with their fair coins. Those later computations do **not**
refer to c. They can be drawn as full pair tables on
(u,z) or queried with lazy sampling and reuse. In particular
the generator can do all this without knowing the proposed
rival at i.

At x=(u+b,v), proposal y', the vote is the membership bit

    V(x,y') = [ F_(a' y')(u) is in the z projections of the
                q outputs at (u,h,z_initial,0^s0) from
                the cover indexed by c=v+d0(u) ].             (6)

A blank yields zero. The lookup index in (6) is not v alone.
There is just one active query and only two final labels
per high row, despite a D-bit accumulator.

Conditional on the earlier choices, x is uniform for uniform
u and fresh c (and b); in the reverse sampling, for fixed x
take b uniform, put u=x_high+b and c=x_low+d0(u). More
explicitly, conditional on any prefix and initial h,z, for
each fixed b this is a bijection from (u,c) to x. Hence
acceptance has probability p0 and gives the law D0, with
no further bias of the prefix or b. All other steps, the
two continuations, and the menu at this c have the required
joint law. The pre-switch state does not use any of the later
coins. The fair coin therefore gives

    E_V E_D0 [V(x,P(x))-V(x,y)] >= 1/(m p0) = 4g.              (7)

This uses the signed sum of the drops divided by m, not
monotonicity of individual steps. The probability of a trial
with actual gain >=g is at least g. Compute the gain exactly
using P and the known votes. Only compared covers, tables and
new coins are used after the auxiliary words are submitted.

## 5. Selecting from exponentially many ordinary options

Start with the actual P cover. Use risks (x,i) for wrong
proposals of its q words, allowing repeated wrong values.
If fewer than p0 N rows have risks, use the first word.
Otherwise start uniformly on nonempty rows, then uniformly
on risks in each. Cap the **sum in a row** by 1/(p0 N).
Project to D0 on pairs via the proposal. Take

    S=ceil(128(n+1)/g^2)

rounds, keeping the first verified vote of gain >=g among
ceil(16(n+1)^2/g) independent trials each round. Abort to
blank on exhaustion; conditional failure at an honest
history is negligible. For G the difference of the two votes
in (7), multiply by 1-(g/4)G. Scale the row totals in common
proportion up to their cap, redistributing each row by its
new conditional proportions. Equivalently first normalize
all masses then clip the row marginal.

For any comparator B0 under the same row cap, the relative
entropy from B0 to the weights changes by at most

    (g/4) E_(B0) G + g^2/16 - g^2/4.

Indeed -ln(1-z)<=z+z^2 here, and normalization uses the
verified advantage g. Clipping is favorable since the
log ratio of clipped to normalized masses is constant
within each row and among all unsaturated rows, lower on
saturated rows; its B0-average is at least its clipped
average, which is nonnegative. If p0 N rows each had
one risk with nonpositive cumulative gain, compare to
uniform on one such risk per row. Summation contradicts
nonnegativity from initial entropy at most ln(Nq).
Choose the first largest total vote among the P proposals.
At covered points outside those rows the winner is correct,
proving (1).

For bit complexity, keep one integer denominator for the
row masses, and a **separate** one for the conditional
distribution in each row. Within a row update the integer
numerators by the bounded common-denominator factors and
normalize by their sum. Their bit lengths grow by
O(log(1/g)+log(q+2)) per step. The new row factors are the
ratios of these sums to the old sums times a common rational
scale. Clear the product of the <=N local denominators only
in the row-mass update, never feeding that denominator back
into the conditional distributions. Clip using p0 N and
the sum of the free row numerators. This adds polynomial
bit lengths per update rather than multiplying the previous
global bit length by N. Initial masses and all gains thus
use polynomial bit work. Sample bounded rational and uniform
choices by next-power-of-two rejection with (n+1)^2 trials;
charge negligible total exhaustion. Equations (4)-(7) use
the ideal draws up to that exhaustion.

## 6. Physical word, comparison and remaining price

At any affine injection of a context into the n-bit argument
x, return a specified local triple controlled by any one bit
of P0(x), on >=3 remaining local wires. Here is an explicit
price. For a fixed value of zero_j(z^-(u)) (at most 2^D
options) the desired menu index is v plus a **fixed** offset.
For each fixed v translate the actual x by the high shift
b and the low offset v+(h,z_initial,0^s0) before the menu
word. This is a permutation on all n coordinates, hence the
injection for [Q134](../component-probes.md) is valid. Gate
by the original low value v after the probe. XOR all J0
mutually exclusive terms. Now gate the resulting bit by the
fixed accumulator guess via one table of H0 high addresses
and XOR all guesses. This order costs only

    2^o(n) 2^D (J0(E0+1)+H0)

per menu bit, including constant-cycle conversions and
physical controls. The high table is not replicated J0
times. Convert a triple to a common double swap for XOR;
a double swap commuted with a triple meeting just one
of its points gives a conditional triple again. Both
F tables cost H0 poly(n) by high equalities. Obtain a'
times a P proposal by its ordinary bit probes. These
operations supply (6) without any private lookup.

Above these bits, equality, membership, scores on S trials,
comparison and first winners use depth <=1024 log2(S+q+2)+
O(log n) over binary AND and unary NOT, as in Q215 Section 5:
carry-save reduction of the S votes for each score takes
O(log S) layers of constant-depth adders, then ripple on
O(log S) bits; balanced comparisons and the first-index test
are parallel over options. One selected image bit adds
another balanced selection within this allowance. The
commutator cost for a bit of P0 is therefore at most

    2^o(n) (S+q+2)^2048 2^D (J0(E0+1)+H0)
       <= N^(1-a/10).                                          (8)

Indeed S=poly(n), log2 q=2f, and (4096+4)/10^7 < 1/8-1/10.
Word copies, including those used backwards, are charged.
The procedure need not realize P0 as a permutation.

For the final d, form the sum using P0 in place of P on the
K affine injections from its high rows. Read linear forms
by parity, then XOR into the t data bits on just the 2^t
data labels, fixing all others. Pair swaps for a bit flip
and implement by conditional triples as in Q215 Section 6.
This is a genuine positive n-wire word for the proposed
shift, every tape. At startup or failure return blank.
The price with all controls and padding is at most

    O(K n t 2^t) N^(1-a/10) <= floor(N^(1-alpha))

eventually at alpha=a/16. Pad short words by NOT pairs
and the positive five-letter identity with six spare
slots. Compare with d included. For any fixed P0 chosen
before d and any u, the K addresses are iid uniform.
If all P0 images there are correct the shift is exact.
Otherwise condition on the addresses and all matrices
except one at a wrong image. That independent matrix
applied to the nonzero difference yields an exactly
uniform t-bit vector. This proves (2), even for repeated
addresses. This is a **utility** calculation; none of
the matrices need be kept secret in the comparison.

At each cover call fix the public history and the two
original spellings as advice. The approximate private
sources of Section 2 are equivalent with the full actions
just proved, even at unequal lengths, for that fixed call.
Use the ordinary whole-cover comparison then run the
remaining schedule with the other spelling. There are
only poly(N) calls: even the J0-way bundles and a separate
vote on every candidate are within that bound. The
comparison uses the uniform guarantee on equivalent
inputs, not a conditioning argument for a fixed random
seed supplied by an outside challenger. After the calls,
orientations, gain checks, path tables, all word printing,
padding, the actual d and any released data are common
processing of P, the covers and independent coins. Thus
the final gap is negligible for nonuniform poly(N) tests
given both originals, also telescoping poly(N) fresh calls.
An actual comparison-B compiler built using these votes
would still require final verification and the original
fallback on the two honest failures as in Q215.

**Boundary and gap.** With no errors (2) is one, with
delta=1 it is exactly blind. For any fixed polynomial K
take A sufficiently large to get agreement 1-o(1).
For twice blind at t>=2 the exact condition in this
analysis is (1-delta)^K >= 1/(2^t-1). For Q215's actual
K this requires delta=O(t/K). The original menu miss
2^(-7f) would suffice at the reduced alpha, but (1)'s
other term p0 is only inverse polynomial in n. Taking
p0 of order 2^(-8e) raises m beyond polynomial in n;
the private queries of Section 2 would no longer be
licensed by the reusable polynomial cover. The same
problem persists for the stronger (215.2) label rate.
I have no proof of the required advantage in this regime
and no proof from the original P list alone. The described
issuer is a positive partial use of the spelling, not an
extra comparison assumption or a claim that Q215 is solved.
