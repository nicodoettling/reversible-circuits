# Keep the parity accounts jointly bounded throughout fitting

21 December 2026 on 146675c with direct drafts.
[Checkpoint](panels-checkpoint.md), [common game](common-parity-game.md),
[one parity](one-parity.md), [Q202](../sample-selectors.md),
[entropy panels](entropy-panels.md), [Q199](../selector-chains.md),
[Q193](../shared-read.md), [Q185](../sparse-routes.md).
**Unconditional reduction and simultaneous price requirement.
The all-source exit is open.** No premise.

The price argument (C6) is strongest with many nearly
orthogonal targets. Even perfectly normalized independent
changes of density need not preserve that calculation.
Instead, change what is requested on **all** the accounts in
one block when even **one** receives a vote. There are no
boosting weights. The resulting signed game is different
from (P1). It can use the original polynomial length sources.

## 1. Required search and cost

Use the conventions of one-parity: N=2^n, any fixed
polynomial source bound, positive distinct-wire n-wire
NOT/CNOT/Toffoli words (rightmost acts first), and R the
common endpoint table after one of the public output
changes there, in either orientation. Let h be the
polynomial enlarged length bound. Write (v,w) for
sum_x v(x)w(x)/N, ||v|| for the associated norm, and
brackets <,> for **unnormalized** sums in price games.
Use

    alpha=1/64, m=2^floor(n/3), gamma=2^(-ceil(n/32)),
    delta=2^(-ceil(n/512)).

All claims are eventual. Split the N-1 nonzero output
forms into b=ceil((N-1)/m) consecutive blocks of size
at most m. Put a_u(x)=chi_u(R(x)). Maintain a separate
list of actual signs H_i per block, initially empty.
Allow repeats. For each block form

    D = (I + sum_i H_i (H_i, . ))^(-1),     d_u=D a_u.           (R1)

Stop and read out u if any ||d_u||^2<=delta. Otherwise
offer **all N-1 residuals**. Ask for any u and a sign H,
a parity with either polarity on the output of an actual
n-wire word of length <=h, such that

    (H,d_u) >= gamma.                                           (R2)

Append H just to the block of u and repeat. The same
unknown spelling of R supplies a vote for **each** u:

    (a_u,d_u)=||d_u||^2+sum_i (H_i,d_u)^2 > delta.              (R3)

It is not supplied to the public search. No agreement with
sign(d_u) on the original weighted task is being assumed.

**Conditional conclusion.** A bounded poly(N) table-only
solution of (R2) just on these calls gives comparison B
at length 2^floor((1-alpha/20000)n) eventually, exact
on all tapes, same wires, negligible-in-N full-word gap
given both equivalent inputs even at unequal lengths, for
nonuniform poly(N) tests including polynomially many fresh
calls. This uses the one-parity code and Q185 assembly,
not any external premise. Unmet calls may return blank;
this alone would not give the comparison conclusion.

### Progress and literal size

The self-adjoint operator D satisfies 0<D<=I. Adding H
changes it to

    D' = D - (D H)(D H, . ) / (1+(H,D H))

by multiplication. Thus the sum of (a_v,D a_v) in that
block, initially its cardinality, decreases by at least
gamma^2/2 on every addition, using v=u alone. Every
other term is nonincreasing. The total successful call
count is <=2(N-1)/gamma^2, but each block holds at most

    K=ceil(2m/gamma^2)

votes. Compute all fits from the integer matrix
N I + sum_i H_i H_i^T with the indicated factor of N
in its inverse. Entry sizes before inversion are O(n)
bits. The determinant and minors have polynomially many
bits in N by their permutation expansions; rational
elimination with reduced entries is polynomial. Recompute
from the vote list to avoid any precision recursion.

On stopping, the wanted approximation is

    Y=a_u-d_u=sum_i (H_i,d_u) H_i

in **only the winning block**. Each coefficient is at
most one in magnitude. Round to multiples of 2^(-l),
l=ceil(log2(K+1))+4. The uniform additional error is
<1/8. The sign of this rounded sum (fixed ties) is
correct wherever |d_u|<1/2, hence has error fraction
<=4 delta. This is a weighted integer threshold of at
most K vote bits with O(n)-bit total absolute weight
including the conversion from signs to bits.

For any requested original affine injection, use Q193
Section 3's small prime-power counters, residue tests
and threshold recombination, not its one-word extraction.
The number of powers, sums and postprocessing copies is
polynomial in n from the bit bound. Each residue program
uses poly(n) copies **per vote**, not a power of K per
vote. Specialize O(log n) additional context bits when
needed for the alphabet, one copy per pattern, restoring
the other patterns. Q134 applies on each remaining
injection to the actual word followed by a parity and
optional NOT. At no point is a word leaf probed at a
decoded intermediate address. This costs
2^o(n) K(h+1) per observation. The polynomially many
observations and O(log n) depth in the one-parity
decoder still cost

    2^((1/3+1/16)n+o(n)) < N^(1/2-2 alpha)

per requested bit. In that decoder, in each orientation
an error can occur only on the exceptional inputs (P3)
or on the union of the observation error sets. Thus
the two orientations together on the good code event
lose at most 2 N (2^(-n/3)+4 t T delta), where t,T
are the group and observation counts of one-parity.
This is <=N^(1-alpha/50) eventually. No independence
of these errors was used. Apply Q185 with singleton
maps, forward map also V, and the same verification,
finite exceptions, fallback and padding as one-parity.
The code's negligible bad run probability is separate
from the fraction of misread inputs on a good run.

## 2. A joint invariant at every call

For the common game set b_u=d_u/N on inputs and
f_u(y)=b_u(R^(-1)y). These signed vectors have l1 norm
<=1 by Cauchy. Every true reverse spelling of R pads
to h steps by internal no-ops and transports **all**
f_u to b_u under the same successive permutations.
For s_(i,u) the transported vectors at any one cut i,

    N || (1/(N-1)) sum_u s_(i,u) s_(i,u)^T ||_op
        <= b/(N-1) <= 2/m.                                     (R4)

Indeed the a_u/sqrt(N) in ordinary Euclidean norm form
an orthonormal system by bijectivity. The sum of their
outer products within one block is an orthogonal
projector. Sandwich it by that block's D, a contraction,
then sum the bounds I and conjugate by a common
permutation. This works even if every vote and the
reported u were chosen adaptively. Unlike at the
uniform initial call, the full sum need not be bounded
by I: the blocks may have different operators.

There is a second invariant for the individual estimator
of entropy-panels. Put p=|s_(i,u)| without normalizing.
Then

    sum p<=1,    N sum p^2<=1,
    sum p log2^+(Np) <= 1/ln 2.

The last bound uses ln^+ v<=v. The proposal and inclusion
proof there works directly with subprobabilities: expected
hits <=k, (E3) unchanged and mean bit cost per row at
most 1+5 sum p + 2 sum p log2^+(Np) < 9. Thus k=n
with a fixed O(n) cutoff and twice the unconditional loss
bound works at every call. Normalizing tiny residuals
first would not give this proof.

## 3. Price alternative for the changed objective

Use Sections 1-3 and 5 of the common game with gamma
in place of rho, c_v=+/-chi_v/2 as available first
prices, **all** b_u listed at the end. Formula (C1)
now equals (H,d_u). Keep the 1/2 constant in (C2):
it cancels in (C3) and is not required to be the
pairing with f_u. The same box minimization and
unfolding give (R2) or sum_i sigma_i<gamma, since all
terminal l1 norms are <=1. Each first branch can use
a different readout v, not necessarily u.

Include one root process for every positive-polarity
c_u. Use Q199 with signed columns and

    eta=delta/(128h),
    T'=ceil(256 h (B+2n+1)/(eta delta)),

with B=1 sufficient for deterministic rules, or the
specified polynomial-in-n event budget. The horizon is
polynomial in **N**, not necessarily n. Bit lengths
are still polynomial in N with the fixed price grid.
The signed-column averaging proof works for l1 mass
<=1 since its upper bound is nonnegative. At step one
start directly with the root process emitting c_u:
it might **not** maximize on f_u, but

    <c_u,f_u> = (a_u,d_u)/2 > delta/2.

The last step still costs only its listed-direction
slack. Thus on an all-price history every account and
every common true path must satisfy

    sum_(i=1 to h-2) e_i(s_(i,u))
       > delta/2 - gamma - h (4 eta + (B+2n)/(eta T'))
       > kappa=3 delta/8.                                      (R5)

Here e_i can be any eligible loss in (C4), including
the retrospective best mean loss of the joint list
of deterministic rules at that cut. The constants use
gamma<delta/64 eventually. At h<=2 one can enumerate.

For the anchored deviation envelopes G_(t,i) of (C5),
average (R5) over **all** accounts on the one history
and use (R4) in (C6). Every failure requires

    sum_i mean_t trace(G_(t,i))/N
        > kappa^2 (N-1)/(4 (h-2) b)
        >= kappa^2 m/(8 (h-2)).                                (R6)

In particular with the zero selector and N times the
projector onto the price span this is a sum of mean
dimensions of order at least N^(1/3-1/256)/h. It
applies even at the last adaptive fit, not just at the
first weak vote. Larger m is possible: with gamma of
exponent a and delta of exponent e, it suffices that
alpha/50<e<a and log_N(m)+2a stay strictly below
1/2-2 alpha with a fixed margin. The trace exponent
is then log_N(m)-2e for polynomial h.

## 4. Scope

One can also take **constant** delta=2^-22 using the
[capped-parity](capped-parity.md) code Sections 3-4 on
the Q186 shear, h=2*2^(3r), keeping m and gamma as in
Section 1 above. The observation error is <=2^-20.
The exponent calculation becomes

    1/3+1/16+128 H2(2^-16)+8/128 < 1/2

using H2(2^-16)<18/65536. This is a separate weak
problem at longer physical length. The joint bound (R4)
continues to hold and (R6) uses that larger h.

At m=1 progress and readout still work but the joint
bound is weak; at m=N-1 the exact 1/(N-1) bound holds
but the printed K estimate no longer fits. At d_u=0
one must finish, not request a positive vote. These
checks are why the block split and the stopping rule
matter. A large enough price span is still possible
within polynomial work. The first unproved step is a
table-only (R2) exit at every unfinished fit on the
transformed short sources; (R6) is not that exit.
