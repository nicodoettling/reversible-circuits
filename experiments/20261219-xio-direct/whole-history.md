# Q198. A fixed price at the root and a vote of short permutations

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q110](sorted-mixture.md), [Q196](direction-flow.md),
[Q197](price-history.md), [unit balls](
constructive-resume/direction-checkpoint.md). See separately
[the bit route](constructive-resume/source-stops.md).
**Author construction with an unresolved selector bound.**
No cryptographic assumption. This works at the original polynomial
depth and uses neither an auxiliary mask nor any inverse queries.
The strong requirement is to predict the entire image. The
positive progress is to use that requirement directly in the
price game, including a fixed, known root comparison. The
number of prices may be polynomial in N; the number of price
rounds per game is only polynomial in n.

## 1. The calls and their use

Fix any polynomial size bound s(n), h=max(1,s(n)) (round the
bound up), N=2^n, a positive n-wire NOT/CNOT/Toffoli source
with distinct wires and rightmost-first action, table P. Take
n sufficiently large. Append a no-op to the gate alphabet G.
For an explicit distribution D on pairs (x,y) with y!=P(x),
define

    score_D(W) = E_D [ [W(x)=P(x)] - [W(x)=y] ].

The desired subroutine produces from the table a single **real
word** W on the same wires with <=h letters, score >=1/64.
Allow blank while investigating the success question. A perfect
word always exists by promise, which does not supply a rule
depending only on the table. The D used here have polynomial-bit
positive entries. No single D need compare against all rivals
equally.

Start with uniform D. Put gamma=1/64, eta=gamma/4. Use
q=ceil(64(n+1)/gamma^2) rounds. At each successful round
multiply each weight by 1-eta times the *signed difference*
in brackets (i.e. by 1-eta g for difference g), and renormalize.
If any mandatory call fails, do not report a solution.

On success the true image has strictly more votes than every
rival at **every** x. Indeed the unnormalized total final
mass is <=exp(-eta gamma q). If a rival tied or won, its
unnormalized individual mass would be at least
N^(-2) exp(-eta^2 q), by ln(1-u)>=-u-u^2 for |u|<=1/2.
This is greater. Numerators of the unnormalized weights in
common denominator gain O(1) bits per update; no irrational
numbers are used by the algorithm.

The correct answer occurs in the list and is its unique
plurality image. Select the first index with this winning
image. Q110 Sections 1 and 4 at alpha=1/4 apply: q=O(n),
depth O(log n) by the pairwise count and tie construction,
words of length <=h, zero errors. Thus if the calls all
succeed there is a deterministic table-only word of length
2^floor((1-1/80000)n) eventually, on exactly the original
wires. This invokes the same exact assembly, parity padding,
small-n and one-wire conventions as Q110, not a circuit with
a vote gate at the output. It gives the same complete word
even for unequal equivalent spellings; the gap is zero for
any number of calls, also given both inputs. Work is bounded
poly(N) at a fixed source polynomial and fixed search caps.
The one-hot selector reads only the candidates, not P or D.
This conclusion for the full problem requires success on all
required tables (or a suitable negligible-failure extension);
a blank is not itself a comparable exact fallback.

## 2. A comparison in a weighted space

Write w_x=sum_y D(x,y), d_x(y)=D(x,y)/w_x. Use the real space
of matrices on (x,z) with

    <u,v> = sum_x w_x sum_z u(x,z) v(x,z).

Write [F] for the row indicator matrix of a map F. For g in G
use L_g moving the **second** index forward by g. This is an
isometry irrespective of w. Let

    f=[P],   b=[id],   c=(f-d)/2.

Then ||f||=||b||=1, ||c||^2<=1/2, <c,f>=1/2. For every W,
2<c,[W]>=score_D(W). The reverse of the source, padded to
h chronological letters g_1,...,g_h, gives

    s_0=f,   s_i=L_(g_i) s_(i-1),   s_h=b.                        (198.1)

A path of letters acts by L_(g_h)...L_(g_1). Pulling b
back along it gives the graph of the **inverse** of the
path permutation, a literal answer by reversing the path.
No action moves the original row weights. No second n-bit
register appears in the final circuit.

At every cut choose a polynomial list of rational directions
of norm <=1 as in Q197, just f and b at the endpoints. Use the
local masses and residuals of Q196 Section 2 with L_g instead
of P_g, mass bound **one** at each layer, and **only positive
emissions**. Minimize

    C(lambda)=<c,r_0> + sum_(i=1 to h-1,j) ||r_(i,j)||.           (198.2)

The fixed c is not the price of an unrestricted norm at
the root. The root term is allowed to be negative.
For any masses let Y be the nonnegative combination of actual
word graphs obtained by unfolding, of total weight <=1. Then

    1/2 - <c,Y> <= C(lambda).                                   (198.3)

Indeed the signed scalar contribution of the initial residual
is exactly <c,r_0>. The others are bounded using Cauchy,
isometry and the reached-mass bound of Q196. In particular
if C<=1/2-1/128 some actual path has score >=1/64. It can
be chosen deterministically by successive conditional means.
Compute suffix masses and scores on node and address states:
for each original x start a candidate second coordinate z
with signed coefficient w_x c(x,z), transport z and test
the terminal equality to x. Allow the unused mass as score
zero. A positive conditional mean excludes ending on that
dummy. All path denominators have polynomial bit length
by clearing the edge denominators once per layer. The
selected path is not a signed vote or a real matrix.

## 3. Price alternative

Price all internal residuals by separate unit balls, keep
z_0=c fixed, z_h=0. Set

    sigma_i=max(0, max_(a,g,j)
         [ <L_g z_(i-1,a),v_(i,j)> - <z_(i,j),v_(i,j)> ]).

Against any prices the minimum scalar objective is exactly
1/2-sum_i sigma_i. There is **no absolute value** in sigma.
Use the averaged projected updates of the unit-ball note with
tolerance 1/256 (in place of its p) and M=1; do not update
c. The root scalar cancels in regret. For completeness, with
J>=1 at least the number of interior nodes, gradient norm
<=2h, step eta'=1/(1024 (2h)^2), take
ceil(1024 J/eta') iterations. The exact regret is at most
J/(2 eta' T')+eta' (2h)^2/2 <=1/1024, with T' this count.
The product of balls has radius <=sqrt(J); inward rounding
with product-norm error <=eta'/(2^16(J+1)) per step leaves
total average regret <1/256 by the squared-distance estimate.
Each matrix has N columns and total row weight one. Thus a
coordinate error bound of the prescribed product tolerance
divided by 2 J N suffices for each of bisection and rounding.
Use exact weighted norm comparisons and a fixed dyadic mesh
rounded toward zero. Although some w_x may be tiny, their
inverse has polynomial bit length, so magnitude bounds and
bisection lengths do also. When h=1 the single-letter answer
may instead be found by enumeration.

For the averaged masses and prices this gives
C <= 1/2-sum_i sigma_i + 1/256. On sum_i sigma_i >=1/64
use (198.3). Otherwise the following hold simultaneously:

    z_0=c,  z_h=0,  ||z_(i,j)||<=1,  sum_i sigma_i < 1/64.        (198.4)

This is useful for all the listed directions. No estimate
of the original path was used in solving the game.

## 4. Polynomially many prices in sequence

Use T=(128h)^2 trials. Each trial has polynomially many
nodes in N; **T itself is polynomial in n**. At the root
use Z_(t,0)={c} and its unique selector. For every other
cut use Z_(t,i) consisting of the prices there and zero,
without negative copies. Use their support functions H
and any polynomial collection of public selectors of the
current price after its announcement. Include zero at each
interior cut. Use a separate Q197 accumulator per incoming
selector and letter at each interior cut. On an update
use L_g, and round each entry inward at mesh <=1/(NT),
so the weighted norm error is <=1/T. Insert A normalized
by a power of two as in Q197. Every step applies because

    <L_g u,v> - H_(t,i)(v) <= sigma_(t,i)

for all listed v and all allowed preceding u. For zero
preceding u this uses H>=0 on non-root cuts. The normalized
updates use polynomial precision even if some w_x are very
small: the grid controls the smallest nonzero entry and
every nonzero w_x has polynomial-bit reciprocal.

Define E_i as in Q197. If each trial returns (198.4), apply
(197.4) along any one fixed path (198.1), using the terminal
listed b for the last step. The initial support at f is
exactly 1/2. Hence for **every** genuine path,

    sum_(i=1 to h-1) E_i(s_i)/T
      >= 1/2 - 2/64 - (h-1)(2/sqrt(T)+2/T) > 3/8.              (198.5)

In particular, it suffices to cover one path in each call;
the useful selectors may be different on each transition
and call. No prescribed projection of P is required to be
easy in both directions. The original source itself is **not**
a selector in this procedure.

## 5. More dimensions than a fixed-rank condition

Let k=max(1,floor(C n/log2(n+2))) for any fixed C>0
(use an integer ceiling in the denominator to implement).
Run the moving-span selectors in Q197 Section 4 with this
k, taking weighted inner products. Their count

    (256hk+1)^k = 2^O(n)

uses h polynomial in n. No guesses for the gate history
are included in the labels. To make the bit bound explicit
store the original selected prices in order. Their weighted
Gram matrices are invertible. Compute every orthogonal residual
from this list by solving against the preceding Gram matrix,
then rescale by a power of two. Clearing input denominators
and expanding determinants gives polynomial bit sizes in N.
Use prices from the bounded precision solver only: the
projected updates and final averages lie on a rational grid
whose denominator is fixed by the trial size and accuracy.
Thus enlarging k does not entail an iterated exact arithmetic
recursion through successive prices.

For a fixed path put

    a_(t,i) = max_(u in Z_(t,i)) |<s_i,(I-Pi_(t,i))u>|,

where Pi projects to the span already selected at i, including
the current trial. The retrospective grid guarantee gives
loss <=1/(32h)+2 a_(t,i) per round for one fixed selector
at each cut. A mean tail sum <=1/8 across all cuts is enough.
One may use the stronger check obtained by replacing s_i by
an arbitrary row map: for a residual matrix B,

    |<s_i,B>| <= sum_x w_x max_z |B(x,z)|.

It also suffices to use the maximum over all permutations
instead of all row maps. These inequalities are independent
of a hidden trajectory. They can overestimate the actual loss.

The span criterion does not require the intermediate
permutation matrices to be low rank. The rank here is the
dimension of the span of price matrices **as vectors** over
time at a single cut. There is no general low-dimensionality
claim. Modes introduced by the selector accumulators are
included when assessing the criterion. In particular one
cannot count only the initial menus.

## 6. First missing bound

At a failed game the history in (198.5) gives a concrete
obligation on all spellings, on the very D reached by the
compiler. Need a rule forcing smaller total selector loss
on at least one path (or extracting a good W another way).
Even if all individual queries have some successful history,
the algorithm needs to generate one within its work cap.
The score and all final votes are directly checkable. No
claim is made that the sufficient loss bound follows just
from h=poly(n).

## 7. Small exact check

[Check](check_whole_history.py), [record](whole-history-results.json).
From the root on 146675c plus drafts, Python 3.14.4,
standard library, no randomness:

    python3 -B experiments/20261219-xio-direct/check_whole_history.py

Two noncommuting CNOTs on three wires, nonuniform row and
rival weights. The test checks orientation, 243 choices for
the unfolding inequality including unreachable emissions,
and 144 vertices in nine root-price problems. In a separate
vote example the three candidate permutations all differ
from P; after twelve rounds the minimum margin over the 56
comparisons is four votes. This is a finite arithmetic check,
not evidence for the missing loss bound.
