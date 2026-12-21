# Q161. A weak average vote on the unchanged fair-bit law

21 December 2026 on 146675c with the direct drafts.
[Q160](fair-tiles.md), [Q159](balanced-quotient.md),
[last-cycle absorption](constructive-resume/absorbed-bottom.md),
[rank transfer](constructive-resume/rank-transfer.md),
[contract](plan.md). **Author proof of a conditional reduction.**
No new security premise. This keeps Q160's input distribution
exactly. In place of accurate readings on almost all cells, it
suffices to get a small **expected absolute correlation**, averaged
over complete random inputs and the issuer's coins. This costs a
stronger whole-publication comparison. A constant-correlation
specialization needs only an inverse-polynomial-in-n comparison.

The key is to insert the genuine input at a random position among
independent blocks. A bounded statistic of the resulting data has
little variation in its conditional mean at a random position. We
will apply this separately to the correctness sign at *each*
address. Neither a per-input nor a per-address success property
is required of the original issuer. The proof uses private full
table evaluation only at generation.

## 1. Target and weak task

The goal is comparison B: every fixed polynomial source bound on
positive NOT/CNOT/Toffoli words (distinct wires, n wires, rightmost
first), N=2^n, bounded poly(N) generation, exact same permutation
on every tape, same n wires, public length Theta(N^(1-eps)).
Require negligible-in-N gap of whole publications given both
equivalent spellings including unequal lengths, nonuniform poly(N)
tests and poly(N) fresh calls. Not uniform word sampling.

Fix Q160 Section 4 with the second absorbed parameters:
n/4<=h<=n-3, b=ceil(h/2), I=2^(h-b), J=2^b, M=E L_frame
=2^(b+o(n)), W=2^floor(b/64), k_b=2^(2 floor(b/8)),
v=floor(b/65536), T=2^v, h0=n^2, R2 as in Q159 Section 1.
For large n, write one draw as

    X0,X1 : two independent sets of (160.5) factors on all tiles
             (T R2 always-on, 2T h0 switched, iid fair bits),
    D,z   : independent uniform M by 2k_b and 2k_b by 1 arrays,
    U = F(X0)+F(X1)+Dz,       H=[D | U],
    Y = P_H(F(X0)) = P_H(F(X1)).                               (161.1)

Use Q159's fixed pivot section c_H, so P_H(v)=v+H c_H(v);
its linearity and vanishing on im H are all that is needed.
All table arithmetic is over F2; all averages are ordinary
real averages.

**Sufficient algorithm to construct, not an assumption.** A positive
bounded issuer K on D,U,X (one X only, no z or side marker) in the
Q159 five-state interface. Compare the entire literal outputs given
D,U,z,X0,X1 at every enlarged nonuniform polynomial size. Allow a
bounded deterministic calibration of a literal output using D,U
and the entire **common Y**, producing the actual bit reader V.
It too must fit the price. It must not depend otherwise on the
particular X used. For example, flip its overall sign so agreement
with Y is at least half. One may also choose the best reader from
a supplied list; the whole input to the selection, including the
list, must satisfy the comparison, but only the chosen reader needs
to be printed. The common selection is part of the proof's
postprocessing. Require, on the X0 side,

    E [(1/M) sum_m (-1)^(V(m)+Y(m))] >= mu > 0,                 (161.2)

where E averages all inputs and coins. For the sign flip this is
the expected absolute correlation of the raw reader. No further
accuracy is assumed. Let beta be the Boolean comparison gap.

One concrete set of bounds that suffices is

    B=2^(2 floor(v/8)),    t=T/B,     L=2^floor(v/1024),
    mu >= T^(-1/4096),     beta <= 1/(128 C L),    C=2^100,
    per vote: <=poly(n) M/sqrt(T) global options,
              <=poly(n) T^(1/4) common options per group.      (161.3)

The last count is for shared M-bit control tables; row actions
can depend on individual outputs. Any auxiliary control tables
introduced by K are restricted to common setup from D,U and
common coins, not X or the individual Y. Include setup in the
comparison. For clarity the global option schedule (including
its address functions) must work simultaneously at the shared
D, with group-specific U at group price. Fresh private coins
per individual K call, no private shared state. Include every
common setup coin needed by the test to regenerate other groups
(or provide exact conditional sampling); a marginal of one
group's controls is not enough for this. Count the
entire issued word, not just its seed. A single uniform algorithm
for all large n at the stated scalar widths is required.

## 2. A smaller genuine call inside the very same law

Change **only the honest backend before invoking K**. Use
k_* = k_b/B for the two last-cycle matrices, group size t,
g_*=t^2 groups, r_*=t^3 rows per subbank. These powers divide
the required dimensions eventually and k_* is a power of four.
Q160 is still valid: in the second absorption choice

    log2 k_* >= b/4 - v/4 - 2 > b/5 + o(n),
    W^2 / sqrt(k_*) <= 2^(-Omega(n)).

Thus the padded dictionary fits, and the rank argument with
delta_*=1/sqrt(k_*) uses the same ordinary decision family
at the smaller dimension and M samples, all at the enlarged
polynomial sizes. No change of noise rate at a fixed dimension
and no new comparison involving the rank are needed. The frame,
upper edges, tile rank R2, h0 and seven-cycle constants are
unchanged. The choice of t need not divide the number of tiles.

Apply the Q159 two-list construction at t. At a fixed actual row
i denote its ordered lists by A_i,B_i, with common control U0
from the t-1 extras, and let U_* be the XOR of all 2t packets.
Write D_* for the two concatenated bottom matrices and V_i for
the actual answer. At the designation we have one generic block

    w=(D_*,z_*,X_0*,X_1*),

where X_0*,X_1* are the concatenations of factor lists A_i,B_i,
z_* is the XOR of all 2t private vector pairs, and

    U_* = F_*(X_0*) + F_*(X_1*) + D_* z_*,
    G_i = V_i+U0 = F_*(X_0*) + D_* z_A.

Here z_A is the analogous first-list XOR. The formula uses only
supplied answers for G_i,U_* in Sim. At fixed i all four parts
of w are independent uniform, including all inactive factor
positions. This is a marginal over actual inputs; the proof
does not assert independence of blocks belonging to different
actual rows. At a fixed vertex D_* has the indicated marginal
even for prescribed incoming dictionary by (D1).

## 3. One vote

Choose a uniform block position p among B, common to this vote
in the enlarged batch. Place the genuine block there. For each
other position j generate an independent fresh block of the
same shape. Use D_j once across all rows; the other fresh fields
X_0j,X_1j,z_j may be generated once per group. Keep their two
orders fixed across rows of that group. Independently choose a
uniform XOR translation pi of the binary M-address label, also
common to the enlarged batch. In coordinates (tile,x,y) this is
a tile permutation and a permutation of rows and columns. It
permutes factor entries bijectively and transports their product
exactly. In particular it works for the switched factors, not
just the always-on part.

Concatenate the B matrices, and concatenate all blocks of each
type of factor along its inner dimension, preserving the fixed
order for the two types separately. Apply pi to their address
axes. Use the resulting D' with the common control

    U' = pi(U_* + sum_(j!=p) (F_*(X_0j)+F_*(X_1j)+D_j z_j)).

For K at i, use the first list in every block in Real. Use the
second list in **every** block for the designated i in Sim, not
just at p. All other slots still use the first lists. At p no
Sim operation requires any private packet of i. The new width
is exactly T R2, 2T h0 and 2k_b as in (161.1); the concatenated
z' is uniform but not supplied to K. At each fixed p and pi the
enlarged data for the comparison have exactly law (161.1).

Put H'=[D' | U'] and

    A = pi(sum_(j!=p) F_*(X_0j)),      G' = pi(G_i)+A.

A is one more shared control per group. The answer for calibration
is P_(H')(G'), agreed on both sides, since the discrepancy from
the expanded first product is in im D'. This uses no knowledge
of z_A. Let V be the calibrated bit reader. At the original
address m take the vote

    V(pi(m)) + (H' c_(H')(G'))(pi(m)) + A(pi(m)) + U0(m).      (161.4)

This vote differs from V_i(m) exactly when V differs from
its own requested bit. In particular the correctness sign is
a function of the expanded (161.1) data, its address and K
coins *only*. The external coefficients are computed from G',
not from either private representation of it. A common control
access at the translated address is just a corresponding
permutation of the table before the final restriction to the
public name representatives. No address arithmetic on the
final n wires is needed.

## 4. Conditional mean and accuracy

Let f_m(w_1,...,w_B) be the expected correctness sign on the
X0 side at address m of a normally ordered enlarged challenge.
It includes calibration, averaging over K and common setup coins.
The blocks are iid, |f_m|<=1, and its mean is denoted by a_m.
For any bounded real f of B iid blocks, write

    d_j(w)=E[f | w_j=w] - E f.

The functions d_j(w_j) are pairwise orthogonal and centered;
E[(f-E f) d_j(w_j)]=E d_j(w_j)^2. Expanding the norm after
subtracting their sum gives

    sum_j E d_j(w_j)^2 <= Var(f),
    E_w (B^(-1) sum_j d_j(w))^2 <= Var(f)/B.                 (161.5)

The second inequality is Cauchy-Schwarz, with **the same w** in
every term inside that sum. In particular no permutation symmetry
of K is needed.

At a fixed original address m denote by a(w,m) the conditional
mean of the actual sign in (161.4), given the initial genuine
group and input matrices. It depends only on w at this slot:
the U0 and z_A terms have canceled. For fixed pi and random p it
is the average of the conditional expectations of f_(pi(m))
having one position fixed at the transformed w. All other
transformed blocks are iid fresh. The transformation preserves
the law of w. Thus (161.5), Jensen over pi, and transitivity of
XOR translation give

    E_w (a(w,m)-a)^2 <= 1/B,       a = sum_j a_j / M >= mu.     (161.6)

In (161.6) j is an address. This is a separate inequality for
**every** m; the bound on bunched failures need not be uniform
over all w. The chance a(w,m)<mu/2 is <=4/(B mu^2).

Generate L votes independently given the real packets, common
extras of Q159 and D_*, refreshing the position, translation,
padding blocks, setup and K coins. Use strict majority, ties
to bit zero. Given these base data the votes at a fixed slot
and address are independent across repetitions. For a conditional
correctness mean >=mu/2 the chance of a wrong majority is at
most exp(-L mu^2/8), by the bounded-sign exponential moment
bound. Hence the expected number of wrong addresses at the
designation is at most

    M [4/(B mu^2) + exp(-L mu^2/8)].                           (161.7)

Take repair cap M/2^floor(v/8). The probability of overflow at
this slot is at most 2^floor(v/8) times the bracket, which tends
to zero under (161.3): B>=T^(1/4)/4 and L mu^2>=T^(1/2048)/2.
The expectation and Markov bound need neither independent
addresses nor independence between different actual slots.

## 5. Whole-result comparison

Use one hybrid per designated vote, changing its entire list
choice, padding included. The test for this one vote receives
(161.1), z, both sets of factors and the proposed K output,
including the requisite setup. Draw p and pi independently;
**undo** the permutation on the supplied data and split the
fixed intervals into the B blocks. This is the right conditional
law since for every p,pi the challenge distribution was identical.
At p instantiate the genuine group from the two lists. Use
their exact factors in the prescribed positions, draw all but
one vector pair uniformly and complete the last by the given
z_*. This is uniform conditional completion, not a resampling
of a designated input. Generate the other groups and subbanks
on D_*, and reuse the extracted D_j at every other group for
this vote. Recreate other votes with fresh independent coins
on the same original packets and with their indicated list
choices. Other slots in the challenge vote can use their normal
first lists and public setup. At no point does K get p, pi,
the split into genuine versus padding, the second list as
auxiliary input, z, or any of the extracted hidden data.

Compute the corrections, calibrations, majority and formatted
output from these data. In this calculation use a common dummy
for designated overflow. These steps form a single polynomial
postprocessing of the challenge. One must regenerate *all*
other peer programs, not just the votes at i. The price is
L beta, plus the single designated probability (161.7) times
2^floor(v/8)/M for replacing the Real clear branch by this dummy.
All other overflow branches use the genuine clear procedure.
Thus eventually the Boolean gap is below 1/(16 C). There is
no conditioning on a successful vote, no multiplication by the
number of actual rows, and no loss from guessing p. Sim on an
arbitrary answer is bounded and uses the same syntactic rules.
Real on every tape adds its exact error list or uses the clear
implementation. It always computes the exact value.

This invocation is in the positive bottom algorithm. At a stop
in [rank transfer](constructive-resume/rank-transfer.md) the
joint input data still allow completion. At a completed branch
no changed target edge tape is used by these algorithms except
through target answers. This distinction is unchanged by the
rotation of addresses. Use the same signed recursion only
after obtaining the full positive comparison.

## 6. Explicit price for weak votes

All internal controls are finally restricted to the required
public name representatives for each offset. The coefficients
in (161.4) need <=2k_b global options plus a constant number
of controls per group up to poly(n), which fit the stated
per-vote allowance. This includes the transformed matrices;
we do not count a new D' per individual group or row. The
first-list extra tables need not be printed separately from
their sum A. Any private coins needed just to perform the
comparison are not instructions. The actual controls,
selection flags, restored coefficients and any issued setup
all count.

For explicit conservative constants, strict majority of L
bits has a bounded fan-in Boolean circuit on AND and NOT of
depth <=128 log2 L + O(1). For example reduce triples of
equal-length binary integers to two by bitwise sum and shifted
carry. For each bit use two XORs and the carry
(a AND b) OR ((a XOR b) AND c); depth <=20 including NOTs.
For s>=3 numbers the new count is s-floor(s/3) and its
excess over 2 shrinks by a factor at most 2/3. Use
ceil(log_(3/2) L)+1 layers and retain ceil(log2(L+1))
bits throughout, since all summands are nonnegative and total
at most L. Finish with one ripple addition and comparison with
floor(L/2), using <=30 log2 L+O(1) depth. For a five-cycle
true output, NOT uses an inverse and a constant; AND uses
a commutator with four copies by choosing two five-cycles
whose commutator is a five-cycle. Conjugate by fixed
permutations of five labels (including odd relabelings of the
alphabet if necessary). With rightmost first one choice on
0,...,4 is checked in the accompanying script. Each constant
test of a whole product is converted *once* per leaf by
[two holes Section 7](constructive-resume/report.md).
Consequently a factor O(L^256) times the largest vote cost
suffices including repeated copies. The trivial L=1 case uses
one vote. The majority circuit is fixed; no threshold table
of all possible vote strings is printed.

Since L^256<=T^(1/4), the global cost of voting is
poly(n) M/T^(1/4) and the group cost poly(n) T^(1/2).
The final lists cost poly(n) M/2^floor(v/8) global options,
and the exact clear program fits there by Q160 Section 4.
Thus with g_*/r_*=1/t<=T^(-3/4) and r_*<=J,

    2^o(n) [(I+J) M/T^(1/8) + (I/r_*)(r_*+J) g_* T^(1/2)]
        <= 2^(h-v/8+o(n)).                                   (161.8)

Parsing and all production work are bounded poly(N). The
necessary powers of two divide the relevant dimensions eventually.
The conditional scalar and whole-word conclusions, with the
**separate** frame, two-hole, array, ordinary-input and analytic
shuffle dependencies of Q160 and Q159, have
xi=1/(32*65536), eps=xi/[144(8+xi)]. Use their verification,
positive padding and finite-prefix conventions. Only a final
negligible comparison could be telescoped over fresh calls.

For constant mu>0 one can instead set L=n^2 (or the next power
of two), retaining (161.7)-(161.8); beta<=1/(128 C L) then
suffices. These conditions are alternatives to the accurate,
constant-gap task, not a relaxation of its gap. The contraction
claim would be false with one fixed known position for a
completely asymmetric rule: its output could just depend on
that one block. The independent random position, iid blocks,
actual group sharing and common calibration are essential to
the calculation.

**First open step.** Give a short K attaining (161.2)-(161.3)
with the whole comparison, or the constant-correlation variant.
The proof is not an assumption of security for K. A trivial
iid fair vote independent of the target has expected absolute correlation at most
1/sqrt(M) by the second moment and does not qualify.
