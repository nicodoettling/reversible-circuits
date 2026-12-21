# Q202. Responses to the current prices from sampled hidden coordinates

21 December, direct drafts on 146675c. [Contract](plan.md),
[Q198](whole-history.md), [Q199](selector-chains.md),
[Q201](linear-advice.md), [common game](
discovery-resume/common-parity-game.md), [one parity](
discovery-resume/one-parity.md). **Author selector theorem.
No general bound on the loss.** No premise.

The rules here can look at the entire current price list,
estimate its scores on an unknown argument from a few hidden
entries and choose an actual current maximizer on the estimate.
One needs neither the argument nor its entries in the actual
algorithm. The point of the estimate is that the **same**
panel can be used after pricing on every trial. There is
no union bound over possible price histories and no claim
that such a history is independent of the probes.

## 1. Whole-image version

In Q199 use N=2^n, any fixed polynomial source length h,
positive distinct-wire NOT/CNOT/Toffoli words (no-op in the
internal alphabet only), products rightmost first. Use
ordinary dot products on N^2 entries, weighted graph
arguments s_i=[P_i]_w for intermediate permutations P_i.
The source is not given to the search. Choose fixed k>=1.
For every ordered k-tuple of graph entries include one
deterministic rule at every interior cut j<=h-2. Its output
on that trial is the current price of greatest empirical
mean on the tuple, breaking ties by index. This costs
N^(2k) rules. It can equally apply **any** efficient public
decoder of the price list and tuple, including one choosing
a convex combination.

For the proof draw k entries independently from s_j.
Average the inequalities controlling the one-step
discrepancy over these tuples; equivalently take a best
fixed tuple on this actual history. This does not require
the holder of a tuple to know s_j. In particular we may
use expected one-trial losses under fresh samples to bound
the **mean** loss with a single best fixed tuple: sum the
expectations and divide by T. No claim is made about
adapting which tuple is entered on each trial.

The argument also explains a post-price option in Q201:
on tensor coordinates indexed by ordered tuples, use the
unit coordinate features and theta=s_j^(tensor k). Each
tuple can select its reply entirely **after** pricing;
the probabilities are already the tuple weights. Thus
bounded-degree mixtures whose representation is a decoder
on k independent graph samples need not predict the
decoder's score coefficients before the prices appear.
No assertion is made for arbitrary polynomials nonnegative
only after cancellation.

## 2. Parity: many more sites using a small panel

Use the common parity game with all accounts u, separate
current positive weights w_u, and N entries per price.
For each u, s=s_(i,u) is a permutation of the signed entries
of b_u, of l1 norm one. The **same** permutation acts
between accounts at a cut. The deterministic selectors of
the common game allow a signed argument via its two-sided
arrays. Let k be any integer in [1,min(N,C n)] at any
fixed C. Take k different elements of the binary field of
size N in a fixed order (use Q191's field convention).
Form panels by applying all maps x -> a x+b with nonzero
a. Include one deterministic rule per panel and **binary
sign assignment** to its k positions. It selects a price z
maximizing

    sum_(l=1 to k) epsilon_l z(x_l).

This uses at most N(N-1) 2^k rules per cut. Include them
once, not per u. All can be run with the common game and
its T polynomial in n. Full maximization on a current
list costs polynomial time in N. The label count is fixed
independently of the number of price trials and price
labels subsequently produced.

Fix any u, cut and true path for the proof only. Write
L=N max_x w_u(x). For a uniform panel take independent
signs conditional on its points with means N s(x_l)/L.
This is valid because s is a permutation with known
absolute maximum L/N. Define the formal signed vector

    s_hat=(L/k) sum_l epsilon_l e_(x_l).

For uniform weights L=1 and the signs are the actual
signs at the points. In general they are just one-bit
unbiased quantizations. The positive scaling never affects
the rule. For every fixed price history,

    E s_hat=s,    Cov(s_hat) <= L^2 I/(k N)                      (202.1)

in PSD order. To see the second claim test on any vector
v. A single term L epsilon v(x) has second moment
L^2 ||v||_2^2/N. Two different terms have nonpositive
covariance: their conditional means are N s(x)v(x)
sampled at a uniform ordered pair of distinct points,
giving minus the population variance divided by N-1.
This last identity uses that there is exactly one affine
field map for any two prescribed distinct images. Uniform
over panels here means uniform over the maps including
repeated panels if k=1.

## 3. Price-dependent estimate and a local refinement

At a given trial let Z be the actual price list including
zero at the interior cut. Pick any center m and PSD matrix
G so that

    (z-m)(z-m)^T <= G     for every z in Z.

For example, use m=0 and N times the projector onto
the span in the parity game. If z* maximizes at s and
z_hat maximizes at s_hat,

    <z*-z_hat,s> <= <z*-z_hat,s-s_hat>
        <= 2 sqrt((s-s_hat)^T G (s-s_hat)).

The second inequality follows by subtracting m twice.
In the parity case this gives mean loss <=

    2 L sqrt(trace(G)/(k N)).                                    (202.2)

In Section 1 the analogous formula is
2 sqrt(trace(G (diag(s)-s s^T))/k), by the exact
multinomial covariance. The estimates do not require
estimating every score accurately. Each expected loss
can be clipped at two.

In particular, after all misses in the common parity
game, simultaneously for each u,

    sum_(i=1 to h-2) mean_t trace(G_(t,i))/N
                  > 9 k / (256 (h-2) L^2)                       (202.3)

for h>=3. Indeed fix a cheapest retrospective panel
and signs at each cut as in Section 1. Apply (C4) of the
common game, (202.2) and Cauchy. There is no selection
of u before seeing the history. This criterion does
not always improve (C6) of the common game, which may
be much better for many orthogonal accounts. It uses
a *single* account and allows full changes of the
price list from trial to trial.

For a sharper version when spurious prices are far behind,
fix any z* and positive gaps d_z=<z*-z,s>. Let v_z=z-z*.
A wrong strict choice of z requires
<v_z,s_hat-s> >= d_z. Thus its expected cost is at most
v_z^T Cov(s_hat) v_z/d_z. Summing over such z (ties at
zero cost) gives an alternative estimate. More generally
pay a tolerance r>=0 once and use that sum only for
d_z>r. All these estimates concern the *same* random
panel, so their minimum can be taken independently in
each trial before averaging. A small variance for one
price alone is insufficient.

## 4. Gap

What is needed is at least one successful account on
each required call, or the Q198 whole-image alternative.
The bound for a single price pair does not by itself
control the maximum over a polynomial-in-N list, and
the k=O(n) in Section 2 cannot simply be raised to an
arbitrary polynomial in n for that enumeration. Large
weight caps can also worsen (202.2). No conclusion on
unrestricted sources is inferred from this estimate.

## 4. Small arithmetic check

[Check](check_sample_selectors.py), [record](sample-selectors-results.json).
From the root on 146675c plus drafts, Python 3.14.4, standard
library, no randomness:

    python3 -B experiments/20261219-xio-direct/check_sample_selectors.py

On four sites test panel sizes one through four for a
uniform and an unequal signed law, using all ordered samples
without replacement (the calculation of (202.1) uses only
their two-site marginals). Check the mean, the covariance
bound in all 81 ternary directions, the pair bound and
the projector bound. For the six candidate prices, at
four sites the uniform loss is zero while unequal weights
still give 171/1280 because of randomized quantization.
The uniform losses at two and three sites are 1/8 and
3/16: this particular tie rule need not give monotone
actual loss. This checks moment and selection calculations,
not the general guarantee.
