# An occasion bank with simultaneous but different private choices

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Checkpoint](occasion-checkpoint.md), [plan](../plan.md),
[Q160](../fair-tiles.md), [Q163](../pool-energy.md),
[polarized issuer](polarized-publisher.md).
**Positive partial result.** The ternary vote below has a complete
literal comparison with both inputs included and every nonblank
answer correct. A local trigger occurs only with inverse-polynomial
probability. The payment for unsuccessful synchronization is
negligible, not proportional to the probability of choosing two
different successful witnesses. **The scored fraction is below
(163.1)**. The full-domain variant has enough signal but only a
partial comparison. Neither gives unrestricted B.

## 1. Parameters

Target as in the December plan: every fixed polynomial source bound
s(n), positive n-wire NOT/CNOT/Toffoli on distinct wires with
unordered controls, rightmost acts first, N=2^n, exact on every
bounded fair tape, poly(N,s(n)) time, no setup. Count all printed
labels, gates and padding at common length Theta(N^(1-eps)).
Require negligible-in-N gap uniformly over equivalent spellings
including unequal lengths, given both spellings, all public fields
and poly(N) fresh whole words to nonuniform poly(N) tests. This is
not uniform word sampling.

Use the actual expanded law of Q163, with n/4<=h<=n-3,
b=ceil(h/2), M1=2^(b+o(n)) the expanded M of [Q162](
../scatter-cycle.md), W=2^floor(b/64), m=M1/W^2,
k_b=2^(2 floor(b/8)), h0=n^2, v=floor(b/65536), T=2^v,
C=2^100. Write

    K0=2^(2 ceil(log2(log2(n+4)))+1)-1,
    m0=ceil(log2(12n)), R2=(14+K0-1+2(m0-1)) n,
    d=T(R2+2h0).

Use the two *full* independent X inputs of Q160 including the
switch bits and all inactive entries, together with the independent
uniform M1 by 2k_b matrix D and uniform 2k_b-vector z. All table
operations below are binary. At a supplied X compute the tile
factors A=[L0 | L1 diag(c)] and B by stacking R0,R1. Thus
F(X)=AB, tilewise with d rank terms. Let

    U=F(X0)+F(X1)+Dz,   H=[D | U],
    Y=P_H(F(X0))=P_H(F(X1)),     P_H(w)=w+H c_H(w)

using the fixed section of [Q159](../balanced-quotient.md).
The issuer has only D,U and **one** X. It computes the
normalizing coefficient on its own forward product. There
is no access to z, the other private input, or any of its
errors. All claimed gaps include D,U,z,X0,X1. The proof
actually permits fixed pairs satisfying the displayed identity.

For the additional mask bank set

    w0=floor(v/64), k=2^(2 w0), p=2^(-w0),
    L=2^ceil(v/64), ell=floor(v 2^w0/512),
    P=W / 2^ceil(25v/16).

Work eventually so these are positive integers and P ell<W.
Take P disjoint fixed intervals I_j of ell rows of [W] and P
such intervals J_j of columns. Use the same sets on all tiles.
For example take consecutive intervals starting at zero. Let

    S_j = {(x,y): x in I_j or y in J_j},    S=union_j S_j,
    f= P ell / W,          theta = |S| / W^2 = 2f-f^2.         (O1)

These are sets of addresses inside a tile, not labels chosen
according to where a hidden error happened. We use both axes.
First use the unique matching row interval, otherwise the unique
matching column interval. Thus intersections always take the
row choice, regardless of the ordering of the interval indices.

## 2. One actual K

Draw a uniform bit choosing the position of a populated bank.
Publish the two banks in order, never that bit. A bank has L
left arrays and L right arrays. At left index l use a uniform
m W d by k matrix G_l and one array P_l with m W d entries.
At the populated position use

    P_l=A+G_l s_l+e_l

in fixed vectorization, with independent uniform k-bit s_l
and independent rate-p error bits. Define a_l=P_l+G_l s_l.
Likewise at right index i use independent J'_i, Q_i, t_i, f_i
and b_i=Q_i+J'_i t_i=B+f_i. All these are independently
generated except for the common private factors being added.
At the unused position every matrix and response array is
independently uniform. None of the private columns, sampled
errors, selected indices or designation are output. All
sampling is bounded dyadic. The issuer knows its own sampled
mask coins and uses them only in the forward direction.

For **each tile, term q<=d and interval j**, accept a left
index if e_l[:,q] vanishes at all ell positions of I_j in
that tile. Choose the first such index. Independently of this
choice, choose the first right index with f_i[q,:] zero on
J_j. Do this for every tile/term/interval, using the *same*
bank. These are private local selections, not published
scores. If any selection is impossible emit a single fixed
all-blank program, including fixed fillers. In particular
the unused bank is not consulted in making a selection.

Otherwise for each tile and j form a coefficient vector
for the following table, using the selected indices l,i
separately for each term:

    H c_H(F(X)) + sum_q
        [ a_l[:,q] (B[q,:]+b_i[q,:]) + A[:,q] b_i[q,:] ].    (O2)

The H term denotes the restriction of one global term.
The q-th bracket is exactly

    A[:,q] B[q,:] + e_l[:,q] f_i[q,:].

Consequently (O2) equals Y everywhere on S_j, with no density
or cancellation argument. A mask may have hits arbitrarily
often in the unscored interior of a tile. The same choice
of l need not work at another q or another j. In particular
a single all-rank or all-tile success is never required.

### The critical publication step

For each tile take the public column list of all P_l vectors
and every reshaped column of G_l, split by rank term, in
**both banks**. Call the resulting W by a matrix Lpub, with
a=2 L d(k+1). Take the analogous a by W row matrix Rpub.
An arbitrary coefficient vector denotes the table

    Bpub(w) = Lpub Lc + Rc Rpub + H c',                       (O3)

with separate a by W and W by a coefficient tables per tile
and one shared c'. For each j, the vector w_j for (O2) is
given directly by the private inputs: for a selected left
P_l[:,q] put B[q,:]+b_i[q,:] on its coefficient row and the
s_l multiples thereof on its k matrix rows. For the selected
right Q_i[q,:] put A[:,q] on its coefficient column and
the t_i multiples on its k columns. Add contributions by XOR,
zero elsewhere. Use c_H(F(X)) in the H part. This never
calls for a representation of the missing input.

Let B_j be the public map (O3) **restricted to S_j on each
tile**, before normalizing the coefficients. Take the first
independent generating columns of B_j in a fixed order.
Precompute the expressions of all formal public generators
on these columns, padded by zeros. Their linear action N_j
on the private, already constructed coefficient vector gives

    B_j N_j=B_j,         ker N_j=ker B_j.

Indeed equality on the formal generators gives the first
identity; independence on the retained indices gives the
second. This preprocessing uses public generator columns
alone, not an observed table of answers or any hidden tape.
Only the **forward** vector N_j w_j is issued. Do not output
w_j or the unused-region evaluation of (O2). The map N_j
is private polynomial work. It need not appear in the reader.

Issue all public bank fields and the resulting P arrays of
coefficients. In the scored branch compute (O3) with N_j w_j
on the assigned part of S_j and output sign (-1)^bit. Outside
S output zero. In the all-blank branch always output zero.
This is one fixed deterministic compilation from the literal
fields, a ternary score needing no calibration by a private
witness. Equality on the selected regions suffices for
equality of **all** the printed coefficients, even those
used at many addresses or disabled. Restricting the read
only after normalizing on the whole grid would not have
this property.

## 3. Complete comparison and energy

Fix the two full inputs. Allow any nonuniform polynomial
test with the specified side information. Assign the two
inputs to the two positions by a fair permutation for the proof.
At the X0 end populate only the X0 position as above. Change
the unused bank to a populated X1 bank, one left or right
array at a time. Use the independent binary decision input
of [omission Section 1](omission.md) at dimension k, m W d
samples and noise p=k^(-1/2), at the enlarged sizes; write
eps_L for its Boolean gap. Translate the ordinary response by
the appropriate given factor of X1. The fresh matrix supplies
its own public columns. The algorithm making all choices
and abstentions uses X0 and its independently generated coins.
The new array enters only as a public field and in the public
linear map. In particular no condition is placed on any
challenged error event. Even on the blank branch run the
whole bounded computation. The cost is <=2 L eps_L.

In the fully populated middle couple by identical random
draws. On each success-success pair (O2) has exactly the
same restriction for every j. By (O3) and the kernel identity
all the emitted coefficient vectors are identical. This
includes cases in which the first choices in the two banks
differ on every successful subproblem. Both failure branches
are identical as well. Finally undo the changes on the other
bank using X1 to issue. The gap for the **whole literal** is

    beta <= 4 L eps_L + 2 a0(1-a0),                            (O4)

where a0 is one bank's success probability. Indeed the two
success events are independent given the input pair and have
identical probability. The reverse endpoint has the required
distribution by the symmetric position assignment. All
K work, including postprocessing and both inputs, is polynomial
in N, hence polynomial in k=N^Omega(1). No change is made to
the Q160 edge comparison.

The elementary opportunity probability is alpha=(1-p)^ell.
All the involved error coordinates are independent across
tiles, rank terms, axes and disjoint intervals, even when a
matrix column or a mask secret is reused. Thus

    a0 = [1-(1-alpha)^L]^(2 m d P).
    T^(-1/128) <= alpha <= exp(-v/512+p)     eventually,
    1-a0 <= 2 m d P exp(-T^(1/128)) = negligible in N.         (O5)

For the lower bound use log(1-p)>=-2p; for the upper bound
use log(1-p)<=-p and the floor in ell. L>=T^(1/64).
The rare local successes can therefore be used simultaneously
without paying the probability of a shared winning index.
There is no selection of a good ordinary sample by a reduction.

With y_m=(-1)^Y(m), on the actual vote the correlation and
second moment on the Q163 law are exactly

    mu=E[y_m Z_m]=a0 theta,     s=E[Z_m^2]=a0 theta,
    mu^2/s=a0 theta = Theta(v T^(-99/64)).                    (O6)

Indeed every nonblank score is right. The exponent is
25/16 - 1/64 = 99/64. For the attained u, e.g. u=theta/2,
(O4)-(O5) give beta<=u/(2^24 C) eventually under the ordinary
input, since u is inverse polynomial in N. **But this u is
smaller than T^(-1/1024).** The comparison part is achieved,
not the joint target. Direct disclosure of sufficiently few
values of Y is also possible and is more economical for just
those values. The point of the construction is the simultaneous
private choice argument, not a better price for sparse raw bits.

## 4. Physical accounting

Bank data take 4 m W d L(k+1) bits. One unnormalized or
normalized coefficient array has

    4 m W d L(k+1) + 2 k_b + 1

bits. For one j and one public list entry scan a vector on
(tile,x) and its coefficient on (tile,y), or conversely.
These scans use equality to public indices and row bit
actions. An AND combines two selected bits, followed by
the long parity via the fixed five-state product rule.
Thus the total global options, including the P copies
and membership selectors, are at most

    poly(n) P [ (M1/W) d L(k+1) + 2k_b+1 ]
       <= poly(n) M1 T^(-33/64).

Here d=poly(n) T, L<=2 T^(1/64), k<=T^(2/64), and the
matrix term fits because P<=W, k_b<=2^(b/4). No arbitrary
address column per private choice is assumed. The interval
selectors are fixed per position and use poly(n) tests for
an interval; avoid double counting by giving priority to
the row intervals over the column intervals. The single U
coefficient in each normalized array can be different. Sum
the disjoint enabled coefficient bits first and multiply by
U **once**. Thus only poly(n) group options are required,
not P distinct copies of a common group control. Sign and
activity bits are included. All address maps are fixed
before the Q162 outer scatter and the representative
restriction. All unused fields can be padded to the same
layout. There are no extra public tapes.

The algorithm takes at most polynomial time even forming
all public maps explicitly and processing each j separately.
The dominance of the stated k over powers of n is asymptotic;
no numerical claim at modest widths is intended. At a blank
or empty interval the syntactic default is always available.
When d contains disabled columns, the corresponding held-out
errors are still sampled. No assumption of independence on
adjacent vertices or of other expanded votes enters (O4).

## 5. What can be carried to a larger vote?

Here is a precise comparison lemma beyond literal strips.
Use one public coefficient map for each output region,
possibly shared on many tiles. For the forward procedure
the following two properties suffice:

* The active private tapes determine success and the actual
  coefficients. The other bank is used only via its public
  fields, including in normalization.
* For every pair of successful active choices, their images
  under the same public coefficient map agree on the required
  region. It is enough for the resulting **readings** to agree,
  not for the two choices to agree. Failures use fixed defaults.

Normalize by the full map on that region, as above. With
independent populated tapes the charge in the middle is at
most the probability of one-sided failure plus that of any
exception to simultaneous agreement. This argument also
works at a single global occasion of small probability
provided it is **common** to the two sides. Specifically let
C0 be a common event of probability a evaluated using D,U,Y
and independent public coins before making the choices. Off
it return fixed blanks. If both sides have conditional
exhaustion <=eta on the event, the charge is <=2a eta plus
the disagreement mass there. For right nonblank answers
on a fixed fraction theta on success, u>=a(1-eta)theta.
The ordinary changes still run unconditionally. These are
calculations for procedures, not an assumption that such
a large region exists.

For contrast the same hardware gives a full-domain candidate.
Use one fixed j in (O2), keep the selection and abstention,
normalize on all cells, and vote on the entire tile. Off its
two selected strips the sampled residual bits in that tile
still have their original product law, because the choices
use disjoint coordinates. For the single-j version test
exhaustion only for j. On success the mean correlation
is >=1-2d/k by the two-axis calculation; in the parameters
of Sections 1-4 d/k is not small. Use instead, for this
version only, k=T^32, p=T^(-16), L=T^8,
ell=floor(v T^16), P=1. Now alpha>=exp(-2v)>=T^(-3),
so exhaustion is negligible, d/k=poly(n) T^(-31), and
the single map costs poly(n)(M1 T^41/W+k_b), within the
budget. The same two ordinary changes go through; the
crossing on the two strips is eliminated. But the
unscored interior of the first algorithm is now scored.
The paired coefficient difference there is the **remaining
interior double error**. Neither its small weight nor the
existence of many successful choices implies a small
literal gap. Conditional success only on j matters here;
conditioning on further strips would change the residual
law there.

**First gap.** Achieve simultaneous agreement on enough
addresses while keeping the score confidence and every
coefficient in the literal comparison. With the present
screen one pays for separate coefficient layouts for each
pair of strips; blindly extending them to the interior does
not prove agreement. I have no unrestricted vote attaining
both thresholds, and no new assumption is made. The separate
Q163, Q162, frame, array and outer transfers for B have
therefore not been activated.
