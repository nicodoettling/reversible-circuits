# Q175. Price the logarithm, not the second moment

21 December 2026 on 146675c with the direct drafts.
[Q170](biased-tangent.md), [Q171](mixed-tangent.md),
[Q172](log-projection.md), [Q174](zero-fold.md),
[contract](plan.md). **Unconditional enlarged search rule,
not a uniform success theorem.** A passing trial may increase
the expected squared norm. There is also no requirement that
the average be available by an exact tensor contraction.
This permits correlated trial choices with many reused phases.
A sufficient negative drift is still needed. This is a
calculation on proposed *search amplitudes* using the public
endpoint P, not a test of any cryptographic premise.

## 1. Conditional one-step requirements

Keep the positive-price algorithm of Q170 Section 2 for
every fixed polynomial source bound s, N=2^n, standard
positive distinct-wire NCT words, execution order in the
diagram, rightmost gate first in product notation. Use
T=max(1,s(n)) letters with blanks, alphabet size l and
B=T ceil(log2 l). Current amplitude A has squared counting
mass M over all l^T words. Initially it is one everywhere,
so M<=2^B. Use the same signed price z(w), threshold theta
and true exit by maximizing a conditional ratio. All current
programs must admit this calculation, for example use the
orders of Q171. Verify any resulting word directly against
the needed price. The quantity measured in this note is
**not** the signed price.

Use natural logarithms. Put f=1/2, h(x)=log max(f,|x|).
Stop a search attempt as low at M<=1/4. At any other
non-exit state try a polynomial menu of bounded-width
random changes A -> Y, with public polynomial bit and
cost caps. A trial refers to its actual stored output,
including the numerical reset. Require, given the past:

* On every genuine word w with Q_w=P,

      E h(Y(w)) >= h(A(w)) - 1/(32 J).                        (175.1)

  This is a proof obligation, not estimated by sampling.
  The phase lemmas of the preceding notes give sufficient
  ideal statements; Section 3 describes precision.
* For predetermined integers H,c>=1 and inverse-polynomial
  rational 0<gamma<=1/4 put

      L=max(H,c),    R=max(2^(-c), ||Y||^2/M),   G=log R.
      R<=2^H on every tape,         E G <= -gamma.             (175.2)

  The lower clipping charges a *larger* price for very
  small outputs. A zero amplitude causes no logarithm-of-zero
  problem. There is no lower bound on the unmodified ratio.

We give a polynomial procedure with the following outcomes:
a verified word, a reached non-exit state where no tested
plan has E G <= -2 gamma, or a controlled failure probability.
The first or the second occurs except with negligible
probability after repetition. The second can still happen.
No fixed distribution of the reached states is presumed.

## 2. Bounded stopping argument

First take an exact decision rule using only plans satisfying
(175.2), and stopping as expensive only when no plan has
E G<=-2 gamma. Intermediate cases may be resolved arbitrarily
before the fresh update. Define

    D0 = ceil((B+H+c+4)/gamma),     J = 128 D0^5,
    K = B + J H + 2,              t = gamma/(2 L^2).

Thus D0>=8 and log max(f,|A(w)|) is bounded above by K
throughout an attempt of at most J accepted moves. Freeze
the amplitude at a stop. A good stop for this argument is
an exit or an expensive state. Low stops and running to
the cap are *not* good stops. The word in (175.1) need
not be located by the algorithm; any one genuine word
exists by the source promise.

At each accepted move |G|<=L. From exp(x)<=1+x+x^2
for |x|<=1 we get

    E exp(t G) <= 1-t gamma + t^2 L^2
                <= exp(-gamma^2/(4 L^2)).

This bound holds conditionally even when the menu and the
choice of passing trial depend on previous outcomes.
On the paths still active after J updates,
M>1/4 and M<=2^B product R_j. Multiplying the conditional
bounds with the active indicator (discarding stopped
paths can only decrease this nonnegative expectation)
therefore gives

    p_active <= exp(t (B+2) log 2 - J gamma^2/(4 L^2))
              <= exp(-16 D0^3).                               (175.3)

Indeed L/gamma<=D0 and t(B+2) log 2<=D0. The overshoot
when the last move ends low only helps this estimate.

On the other hand (175.1) gives final E h(A(w))>=-1/32
for the fixed genuine word. At a low stop the value is
exactly -log 2; elsewhere it is at most K. Thus

    p_good >= (log 2 - 1/32)/(K+log 2) - p_active
            >= 1/(4(K+1)).                                    (175.4)

For the last inequality use K<=131 D0^6 and
exp(-16 D0^3)<=1/(4(K+1)), for example by the first
five terms of the exponential series at D0>=8.
This proof uses the log of the *unnormalized* amplitude.
Renormalizing after every move and subtracting a clipped
log of the norm from (175.1) need not be valid at the
floor.

Try at most 4(K+1)(n^2+2) independent attempts. Missing
both outcomes then has probability <=exp(-n^2-2).
Use the same true P and current price on restarts,
with independent random decisions. No claim follows
that a good stop is necessarily a verified response.

## 3. Polynomial arithmetic and the decision rule

Fix the public growth parameters H,c,gamma and polynomial
menu and representation bounds in advance. A simple
sufficient way to enforce the upper bound in (175.2)
is to scale by the current norm rounded **up** to the
next power of two in the proof of the trial bound. Require
the ideal product at that scale to have norm <=2^h0 by
a polynomial factor-list bound as in Q172 Section 5.
For M>1/4, returning to original scale and rounding with
absolute norm error <=1/(64J) gives ||Y||<=
(2^(h0+1)+1) sqrt(M). For example take H=2h0+6, h0>=1.
The plan's normalized factor bounds must be fixed
independently of the final reset accuracy. Reject any
plan not meeting them. No choice of H by a circular
self-referential precision estimate is necessary.

The running norm is then <=2^K on every tape. Couple
the evaluated trial and the stored reset each to within
absolute counting norm 1/(128J) of their predecessors.
The 2-Lipschitz clipped log gives (175.1) from any ideal
nondecreasing guarantee. The phase approximations of Q170
and sphere implementation of Q172 use polynomial time
since K is polynomial and the factor product has bounded
log norm. The final orthogonal prefix reset uses the same
deterministic grid with the maximum pre-reset norm bound
2^(K+1). Every diagnostic sample is drawn with the **same**
rounding as the eventual trial. Given a realized program its
mass is computed by one doubled contraction over its actual
layout. There is no need to evaluate the expected mass
over all phase assignments.

For any single diagnostic approximate G to absolute error
<=gamma/8. All arguments of log are positive rational
numbers of polynomial bit length between the stated powers
of two. Divide out a power of two to [1,2], then use
log x=2 sum_(j>=0) y^(2j+1)/(2j+1), y=(x-1)/(x+1),
with |y|<=1/3, and enough guard bits on log 2 to pay
for the integer multiple. This is bounded polynomial
time with an elementary geometric tail bound.

Here is an explicit probability accounting without a
real-valued sampling oracle. Let W be a deterministic
polynomial cap on the number of proposed plan decisions
across the whole search, including retries. Use fresh
independent diagnostic samples per decision. Take groups
of ceil(256 L^2/gamma^2) samples, and the median of an
odd number >= n^2+ceil(log2(W+1))+2 of group means.
Each group mean of the exact G's misses its true mean
by more than gamma/4 with probability <=1/16 by the
variance bound. Since the sample logarithms have error
<=gamma/8, a failed median to tolerance 3 gamma/8 costs
at most 2^g (1/16)^(g/2)=2^(-g) for g groups, by
independence and a union bound. Accept an estimate
<=-3 gamma/2, choosing the first qualifying plan in
a prescribed menu. On simultaneous accuracy every
accepted plan satisfies (175.2); a plan with E G<=
-2 gamma always qualifies when tried.

Crucially use **fresh** independent random coins for the
actual update, never one of the diagnostic outputs. To
justify (175.3)-(175.4) without conditioning on accurate
future samples, couple to an ideal decision rule that
corrects any inaccurate decision before choosing a plan.
Up to the first discrepancy all proposals coincide. The
conditional bound at each decision and a union bound give
an additional failure probability <=2^(-n^2-2). A low
stop or a failed search does not allow printing an
incorrect permutation; the existing verification and
exact fallback obligations of the signed search apply.

## 4. A strict price example

On four formal words protect one, give it amplitude one
before and after, and start with all amplitudes one. On
the three others return 3(1+z)/4 for a common uniform
circle variable z. The witness condition is exact. The
new squared mass is

    1 + (27/16)|1+z|^2 = (35+27 cos(phi))/8.

Its mean is 35/8, larger than 4. But its geometric mean is

    (35+sqrt(35^2-27^2))/16 < 4.

Indeed factor the positive trigonometric polynomial as
a constant times |1+u z|^2, 0<u<1, and apply the circle
log identity. The minimum ratio is 1/4, so c>=2 incurs
no clipping charge. This is strictly favorable at
constant gamma, with slack for sufficiently fine bounded
rounding. It checks the **price rule**, not a construction
of this favorable pattern on a general P. As always no
advantage is claimed for a move whose (175.1) is missing.

## 5. Remaining obligation

At any non-exit it now suffices to find a permitted motion
with a known witness-log guarantee and a sufficiently small
*geometric* mean of the clipped mass ratio. No upper estimate
on its arithmetic mean is needed. A polynomial menu with
this property on general promised tables would give the
price response primitive of signed powers by the preceding
bounded procedure. The all-input guarantee on the menu
remains open, as do the separate proof obligations for
a completed same-wire reversible sampler.

## 6. Finite checks

[Check](check_log_price.py), [output](log-price-results.json).
On a 16,384-point uniform angle grid Section 4 has arithmetic
ratio 35/32 and mean log ratio -0.11108769, consistent with
the closed form. The script also checks the stopping-bound
constants on 360 parameter tuples by rational arithmetic and
the exponential estimate on 2,490 bounded two-point laws by
numerical evaluation. These do not replace the conditional
drift hypothesis.
