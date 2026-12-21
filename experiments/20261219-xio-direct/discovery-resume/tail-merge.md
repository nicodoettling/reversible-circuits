# Recycling bond space: a uniform allowance and a two-phase tail merge

21 December 2026 on 146675c with the direct drafts.
[Checkpoint](tail-merge-checkpoint.md), [Q172](
../log-projection.md), [Q171](../mixed-tangent.md),
[mixed motion](mixed-motion.md), [phase sweep](phase-sweep.md),
[contract](../plan.md). **Unconditional polynomial move rules
and sufficient budgets. The unrestricted construction is open.**
Use the Q170 search from the public endpoint P only, N=2^n,
T=max(1,s(n)) choices of positive distinct-wire NCT gates
or blanks, any fixed polynomial bound s, execution order in
the product diagram, rightmost gate first in functional
notation. Norms on words are unnormalized. Width below
is search storage, not wires or printed symbols.

## 1. Guaranteed spare capacity after every accepted update

Let D>=2 be the permanent bond cap and A the present
amplitude, M=||A||^2>0. At a missed price exit try a
plan with the Q170 clipped-log guarantee on every genuine
history, and with ideal expected mass <=(1-gamma)M,
0<gamma<=1/4 inverse polynomial. It may use any one of
the individually legal orders of Q171. Allow a larger
temporary width D+h_t at each bond t. Assume on **each**
realization of the motion

    sum_t h_t / D <= gamma/16.                                (B1)

The conclusion is a motion of width D with the same ideal
log guarantee and expected mass <=(1-gamma/2)M, conditional
on the incoming amplitude. This includes the possibility
that **every** old bond already has rank D.

At one oversized bond of actual rank d>D, use the whole
bond as the tail of Q172, keep k=D and put h=d-k.
For orthonormal left columns the mass multiplier is exactly

    phi = (k/d) product_(j=k)^(d-1) (1+2/j+4/j^2)
        = (d/k) product_(j=k)^(d-1) (1+3/(j+1)^2).             (B2)

Indeed the uniform projection has mean (k/d) Id
and equals its square, and is independent of the scalar.
Equivalently substitute ||L||^2 ||R||^2=d ||L R||^2
in (172.3). Now

    log phi <= h/k + 3 h/(k+1)^2 <= 2 h/k

since 3k<=(k+1)^2. An actual rational factorization
can have orthogonal left columns of norms in
[1,1+1/(8d)] by relative dyadic scaling and exact
inverse scaling on the right. Then the norm multiplier
is at most (1+1/(8d))^2 phi <= exp(3 h/k), using h>=1.
Only triangular Gram solves and comparisons of squares
are needed. There is no cost at d<=D.

Process each bond once. A change obtained by inserting
a matrix between the two original factors at one cut
does not increase any other bond dimension. This includes
the use of reduced factors: choose a column basis of
the current product as in Q169 Section 3, with linear
maps on its bond into and out of the reduced coordinates.
All the resulting coefficient changes act at just
that interface. Thus the original h_t upper bounds
are still valid later, regardless of earlier choices.
The conditional costs multiply by the tower law, giving

    E M_new <= exp(3 gamma/16) (1-gamma) M
             <= (1-gamma/2) M.                                (B3)

Use the elementary log inequalities or
exp(-13 gamma/16)<=1-gamma/2 on this interval.
The log inequalities also compose conditionally.
There is **no factor J** for the number of update
rounds in (B1). It is paid out of the current
gain, and the same reserve is available next time.

For example h=floor(D gamma/(16 T)) extra dimensions
at every bond can be used, spent and restored. A local
change can instead spend the whole allowance on a
short part of the order. The ranks are upper bounds
on **realized** evaluated diagrams, not on all
coefficient functions stored together during planning.

### A consequence for mixed motions

At each failed price let a polynomial menu contain
functions D_i of individual width <=h in layouts in
which A fits D, with

    F=sum_i D_i vanishing on genuine histories,
    Re <A,F> >= b M,       sum_i ||D_i||^2 <= R M.

Use m alternatives after padding with zero directions
to a power of two. By (M6) the linear motion using
**one** direct sum A+t r D_i at a time has gain at least

    gamma = min(1/4, b^2/(16 m^3 R)).

It suffices here that the sum be certified, not each
D_i, and that the constants b,R be uniform bounds.
Use individual Grams and the joint rank test of
Q171. The resulting program is stored again at D if

    D >= 16 T h / gamma.                                      (B4)

In particular there is no storage problem for such
an adaptive supply with h,m,R,1/b bounded by fixed
polynomials **independent of D**. This does not
give that supply. For example, simply tensoring the
current A with one trajectory uses N D dimensions;
enlarging D in (B4) does not make that example fit.

## 2. Two phases: a small tail with no small head direction

For a single cut, let the current function have matrix

    X = C + L R + U V = C + H + E,                             (B5)

where C is an arbitrary protected offset, the head
has k>=1 bond coordinates, and the excess has r<=k
coordinates padded to k. These are factors at this
cut, in the existing left and right spaces so that
the operations can be absorbed at the cut. In
particular C can use separate protected coordinates.
Do not count those as freed by this operation.

Take independent uniform circle variables z,w.
Let a,b>0 with p=a b and replace X by

    Y = (1+1/p) [ C + (L + a z U)(R + b w V) ].              (B6)

The two unprotected parts now use **one** k-bond.
For h_f(v)=log max(f,|v|), f>0, at every entry

    E h_f(Y_ij) >= h_f(X_ij).                                (B7)

Indeed before the outer scaling the constant
coefficient of this bidegree-(1,1) polynomial
is (C+H)_ij. The opposite corner is p E_ij.
Successive circle means give the log lower bound
from the first coefficient. Reversing both powers
by multiplying the polynomial at (1/z,1/w) by
z w gives the same distribution of absolute values
and the bound from the second. Use both after
including the positive outer scaling. Finally

    |X_ij| <= (1+1/p) max(|(C+H)_ij|, p |E_ij|).

This holds with arbitrary cancellation and no
disjointness of suffixes or rows. In particular
it covers a two-dimensional block reduced to one,
which is not the k>=2 rule of Q172. The price is
that (B6) is **not matrix unbiased** and also
scales C. Never use (172.3) to cost it.

The exact cost from orthogonality of the four
monomials is

    E ||Y||^2 = (1+1/p)^2 [ ||C+H||^2 + p^2 ||E||^2
                         + a^2 ||U R||^2 + b^2 ||L V||^2 ].  (B8)

For fixed p balance the last two terms by fourth
powers, or simply test rational positive pairs.
Zero terms cause no division requirement. In the
real infimum the cross price is
2 p ||U R|| ||L V||. These are norms of mixed
products, not norms of the individual operands.
Even severe cancellation in C+H is harmless in
this formula.

### Aligning the factors

An inexpensive additional optimization is to put
the same permutation of the k coordinates on the
columns of U and rows of V. Suppose the head
columns of L are orthogonal with squared norms
l_j, and its right rows have squared norms r_j.
Likewise write u_i,v_i for U,V with U's columns
orthogonal. The price of assigning i to j is

    a^2 u_i r_j + b^2 v_i l_j .

Orthogonality on the **left** proves both formulas;
no right-row orthogonality is needed. A minimum
assignment minimizes (B8) for these factors. Or
try the k cyclic shifts: their mean cross price is

    (a^2 ||U||^2 ||R||^2 + b^2 ||V||^2 ||L||^2) / k.         (B9)

Thus a single explicit shift suffices for the
mean bound. With nearly normalized orthogonal
columns in [1,2) on both sides' left factors
(L and U), we have ||L||^2,||U||^2<=4k and
||R||<=||H||, ||V||<=||E||. Balancing the
coefficients by trying dyadic a with b=p/a gives
cross price <=16 p ||H|| ||E|| when both terms
are nonzero. The relevant dyadic exponents are
polynomially bounded from the Gram values. Use
zero factors on both sides of any null block.

In particular take C+H and E orthogonal with
||H||<=||X||, put e=||E||^2/||X||^2 and suppose
0<e<=1. With p a dyadic in [e^(-1/4),2 e^(-1/4)]
we get

    E ||Y||^2 <= (1+160 e^(1/4)) ||X||^2.                    (B10)

Indeed for u=e^(1/4) the factor is bounded by
(1+u)^2 (1+4u^2+32u), whose nonconstant
coefficients sum to 147. Take no operation at
zero excess. In contrast with deleting within a
fixed small subspace containing large directions,
this cost approaches one even for fixed k and an
arbitrarily small nonzero tail. One can try (B8)
directly without the orthogonality hypotheses.

## 3. Scheduling and finite precision

The allowance (B1) follows as well from the whole
schedule bound (172.8) in the updated Q172. In
using (B2) across cuts, either use that simultaneous
gauge proof or re-evaluate the **current** factors
and charge conditional costs. Do not multiply
estimates for single moves from the original
matrix in isolation. For a larger excess one can
first apply Q172 **only to E** until its dimension
is at most k>=2, leaving C+H protected. Apply
(B8) to the resulting factors. For a sequential
menu one can require a ratio <=1+c_t at bond t
and sum c_t<=gamma/4, using (B2) as a guaranteed
alternative under (B1). Count a failed local
test as an expensive stop; it is not permission
to condition the earlier phase draws on the
success of the later tests. The joint option in
[path slots](path-slots.md) instead costs the
whole two-phase trial before drawing any phases.

For all these search steps use polynomial caps on
trial descriptions and dyadic exponents. For the
single-cut numerical update approximate the two
angles with independent fair-bit prefixes and
rational circle approximations exactly as for
the phase sweep, then reset the resulting chain
at the reached ranks. Products have polynomial log
Lipschitz bound in the phases by telescoping.
Apply Q172's finite one-step rule for its sphere
and biased-angle draws. All coefficient changes
before rounding use exact rational identities.
For (B1) it is simplest to take (172.8) on the
fixed rational output after the first motion;
its width bounds hold without a spectral decision.
The original motion can use half its tolerance,
and the compression half adjusted for its <=2
expected multiplier. No continuity of the choice
of gauge across neighboring outputs is needed.

In detail take f,J of phase sweep Section 7 using
gamma/2. For the extra at most T compression
steps per update require per-step conditional
expected mass error <=f/(8 J(T+1)) and expected
clipped squared-log loss <=1/(2 J(T+1)). These
are polynomial-bit tolerances there; the initial
motion can use these same tolerances. Multiplying
by subsequent expected budget factors <=2 still
gives total mass error <=f/J and log loss <=1/J.
For a data-dependent expensive stop, in the
mass recurrence on still-active paths set its
contribution to zero. To apply the frozen log
estimate, freeze the **actual** last diagram,
including any temporary width. Within each full
update maintain the expected mass on both frozen
and active paths together with a fixed budget
per compression bond. Propagate the mass entering
the compression schedule through all
remaining factors even for paths halting within
the step. All factors are >=1; this bounds the
actual frozen contributions as well. This gives
the same bounded stopping alternative as phase
sweep. The usual finite fallback and table-only
comparison conventions of signed powers apply.

**First gap.** There is no global bound here on
the existence of the motions in (B4), or on the
size of the small-tail charges after the preceding
random changes. The projection prices and spare
allowances prove no complete comparison B result.
The coordinator's proposed random-radius refinement
of (B10) is separate.
