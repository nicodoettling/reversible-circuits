# Intrinsic midpoints from a source sweep

20 December 2026. **Proved, unconditional, restricted.** [December
B](../plan.md), N=2^n, any fixed polynomial source bound s(n), positive
n-wire NOT/CNOT/Toffoli with distinct wires, rightmost acts first.
This is a direct synthesis, not a transfer to another predictor.
I do not obtain a general compiler for arbitrary polynomial-size words.

## 1. Gate-level results

In chronological order use any invertible affine map, then one pass
over distinct targets in arbitrary order, then any invertible affine
map. In coordinates indexed in that order the pass has the form

    y_i = x_i + Q_i(y_1,...,y_(i-1),x_(i+1),...,x_n),           (1)

over the binary field. Each Q_i is an arbitrary squarefree polynomial
of degree at most two on the other current wires. These are literal
positive words: a target addition uses a NOT for the constant, CNOTs
for linear terms and Toffolis for pairs, in any order at that step.
No preparations of ancillary wires. The compiler does not receive
the affine maps, order, polynomials, pass boundaries or a promise
that the *given* spelling has this shape.

Here are two guarantees for **one deterministic algorithm**.

* **Full n targets, dense updates.** Mark at each target i the
  quadratic coefficients whose unordered pair of control indices
  (a) is consecutive in the order, or (b) contains either immediate
  neighbor of i. Use only legal pairs, and count overlaps only once.
  Fix all other coefficients arbitrarily, including all constant and
  linear terms, before varying the marked bits. Among the settings of
  these O(n^2) marked coefficients at least a fraction
  1-2^(-Omega(n)) yield endpoints handled by the compiler. This
  holds uniformly for each such fixing. Equivalently a random XOR of
  the indicated elementary gates at their designated steps has this
  guarantee for any fixed sweep. This is a counting result on actual
  sources, not a permission to change the requested endpoint.
* **A deterministic family.** Keep wires 1,n unchanged during the pass.
  For i=2,...,n-1 use

      Q_i = y_(i-1) x_(i+1) +
                arbitrary quadratic on y_1,...,y_(i-2),x_(i+2),...,x_n. (2)

  All choices of the other terms work, including affine terms on
  those indicated wires. Here y_1=x_1 and y_n=x_n. No random setting
  is needed.

Both allow order n^3 elementary gates, unbounded rank within the
earlier wires and within the later wires at the same steps, arbitrary
mixing between those sides away from the specified coefficients,
and unlisted affine changes at both ends. In particular the
bounded same-side rank condition of [sweep-parity](sweep-parity.md)
is not needed. This is not a separation from other endpoint tests.

On every endpoint admitted above, **all** its spellings in the source
bound yield identical words. The construction uses O(n^3) gates before
padding, deterministic bounded poly(N,s) compilation, exact action on
the same wires and eventual common length 2^floor(n/2). Thus comparison
B has zero gap on this class for arbitrarily many complete outputs.
The all-tapes exactness and length conventions apply outside it as well,
without the comparison assertion. All probability below is in the
first gate-count statement, not in the compiler.

## 2. A table procedure for cutting and printing

Call a frame the span of 1 and the n coordinate columns of a
bijection of the N records. Name a frame by a deterministic basis
modulo 1, e.g. reduced binary row echelon form on the evaluation
vectors including 1 first, with fixed choices of representatives.
It gives a bijection differing from any witnessing coordinates by
an affine bijection. Test independence and bijectivity explicitly.
Use the actual input and output coordinates at the two ends.
All computations here are on records in original input order.

For frames A,B and integer d>=1 write

    low_d(B | A) = { f in B : degree as a function of A <= d }.

Algebraic degree is squarefree Boolean degree. This subspace does not
depend on either naming: affine substitution preserves the bound in
both directions. Compute it by testing vanishing of the high-degree
coefficients of linear combinations of the B columns in A coordinates.
The coefficients are given by the subset XOR transform of a truth
table; the tests are linear, with at most N rows. This and all other
choices below use only the table, with fixed ties.

In (1) write H_i for the actual intermediate frame

    span(1,y_1,...,y_i,x_(i+1),...,x_n).

It has dimension n+1 and labels all records bijectively. H_0,H_n
are the endpoint frames even with the two unknown affine maps.
Let h=floor(n/2). Try the following middle, accepting it as a
candidate frame only after the elementary checks above:

    low_(h+1)(H_n | H_0) + low_(n-h+1)(H_0 | H_n).               (3)

For each of the intervals [l,r]=[0,h],[h,n] use its two resulting
end frames. At any interior cut j use

    low_(j-l+1)(H_r | H_l) + low_(r-j+1)(H_l | H_r).             (4)

No claim is made that every pair of frames admits this cut rule.
Sections 3-5 prove that in the first family, except for the stated
fraction, these are exactly the actual frames. For (2) try instead

    low_i(H_n | H_0) + low_(n-i)(H_0 | H_n),    1<=i<n.          (5)

Try the two procedures in fixed order; verify each entire result.

**Printing consecutive frames.** Tabulate the change between two
successive named frames. In the successful construction it is an
affine map, a single quadratic target update, and another affine map.
No factorization data are needed: all vector coefficients of nonlinear
monomials are multiples of one vector, and the degree is <=2, by direct
substitution in that description. Check both properties. If affine,
print directly. Otherwise carry the common direction to the last
output axis by an invertible linear change. The first n-1 outputs
are now independent affine coordinates by surjectivity. Complete them
on the input side to affine coordinates (z,t). For each z the last
output must be t+q(z) by bijectivity, with q of degree <=2 by affine
substitution and restriction to t=0. Read q from that table. Print
the input change, this target update, then undo the output change.
Affine elimination, including swaps by three CNOTs, and at most
one gate per monomial cost O(n^2) per step. This works even if the
chosen affine representatives of adjacent frames are unrelated.
Composition telescopes on the same wires. Verify on all records.

## 3. Forward leading terms: a useful finite counting lemma

Here and in Section 4 consider a uniform independent choice of the
marked coefficients of Section 1. These proofs hold for each fixed
choice of all unmarked bits. We use both orientations; the marked rule
is preserved by reversing the order and reversing the updates.
For any contiguous interval of steps, take its actual incoming wires
as **independent formal input bits**. This is legitimate since every
prefix is bijective. Wires not targeted in the interval are static
in its coordinates. List its targets first in their local order,
then the static wires. Denote local inputs by X and updated coordinates
by Y. In these coordinates the j-th update is a quadratic as in (1)
on earlier Y's and untouched X's in addition to its target bit X_j.

The degree of Y_j is at most j+1. Substitute earlier updates backwards,
starting at degree two and increasing degree by at most one for each
earlier bit since its exponent is at most one after squarefree
reduction. Similarly Y_j Y_(j-1) has degree at most j+2: start with
the product of those two coordinate symbols and substitute j updates.
These bounds do not assume formula-size or fan-out restrictions.

Let L0=floor(n/100), d0=floor(n/1000), r0=floor(4n/5).
For a pass or interval of length m0 between floor(n/2) and n, the
following holds except with probability 2^(-Omega(n)):

    For 1<=j<=min(r0,m0), Y_j has degree j+1, with a witnessing
    monomial entirely in the first floor(.94 n) local inputs.       (6)

Here are details, including the reason the estimate goes beyond
halfway. Set M_s=2 L0+s(L0+d0), for s=0,...,81. Eventually
81 L0>=r0 and M_81<floor(.94 n). For j=1, use disjoint adjacent
control pairs from positions 2 through M_0. These are consecutive
in the actual target interval. Some such coefficient is one except
with probability 2^(-Omega(n)); hence there is a quadratic monomial
in the first M_0 variables.

Divide steps j into blocks (s-1)L0<j<=s L0. For the leading monomial
of Y_j require its support to lie in the first M_s variables with
at most j-(s-1)L0 variables beyond M_(s-1). The base fits. Given
success up to step j-1, j>=2, fix one previous witnessing support
S, of size j. At the start of a new block it lies in the first
M_(s-1); inside a block at most j-1-(s-1)L0 of its variables are
beyond M_(s-1). Hence there are at least d0 fresh indices v in

    (M_(s-1),M_s] minus S.

All are still unupdated, since M_(s-1)>=s L0. The coefficient of
Y_(j-1) X_v at step j is an independent fair marked bit for each
of these v: the preceding target is an immediate neighbor, and the
other control may be any such wire, static ones included. Its effect
on the degree-(j+1) coefficient indexed by S union {v} is one.
The other designated bits v' do not affect that coefficient, since
v' is not in this union and multiplication by X_(v') cannot remove
that variable. This includes squarefree reduction. Condition on
the earlier gates and all remaining coefficients of this gate.
The chance that all these coefficients vanish is <=2^(-d0).
Every successful new support satisfies the block requirement.
A union bound proves (6). In particular we did not condition earlier
gates on a chosen endpoint or try to deduce typicality from it.

## 4. Excluding later cancellations at the midpoint

For the full pass put h0=ceil(n/2). It is not enough just to have
large degrees for individual coordinates: a later linear combination
could drop into the low space. We prove that, with the same exponential
exception order, simultaneously for d=h+1 and d=n-h+1,

    low_d(H_n | H_0) = span(1,y_1,...,y_(d-1)).                  (7)

For i=h0,...,r0-1 consider P_i=y_i y_(i-1). We first show that its
degree-(i+2) vector is nonzero and different from that of y_(i+1),
simultaneously for all i in this range. Condition on earlier steps
with the Section 3 witness S of size i for y_(i-1). At step i use
disjoint adjacent pairs (v,v+1) beyond floor(.94 n) as new random
controls. They are all still untouched in the full pass and avoid S.
The coefficient of x_v x_(v+1) at this step affects the coefficient
at S union {v,v+1} in P_i by exactly one. Other designated pairs do
not affect it, by disjointness. Thus the probability of a zero top
vector is exponentially small. After step i is fixed, if it has the
witness in (6), the fresh-bit argument at i+1 bounds the probability
of *any prescribed* top vector of y_(i+1) by 2^(-d0), in particular
that of P_i. These estimates are made only on past success, then
union bounded with (6), not conditioned on its future successes.

Modulo degree <=h0+1 the following family is therefore independent:

    P_i, y_(i+1)       for i=h0,...,r0-1.

At each degree there are two nonzero different leading vectors over
the binary field, and taking the highest participating degree proves
independence. For j>r0, condition on steps through j-1 satisfying
these earlier conclusions. Modulo degree <=h0+1 and all the earlier
outputs, the span of the P_i has dimension at least

    r0-h0 - (j-1-r0) >= 2 r0-h0-n+1 = n/10-O(1).

Indeed the outputs through h0 already have low degree, the next ones
through r0 cost no dimension by independence, and each later one
costs at most one. At step j the coefficients of exactly these pairs
of earlier outputs are fresh independent fair bits: the controls
i-1 and i are adjacent, and neither is the target j. Holding all
other coefficients fixed, the chance that y_j is in the low space
plus the previous outputs is at most 2^(-n/10+O(1)). Union bound.
This prevents every cancellation involving a late output by taking
the last one present. Among outputs through r0 the strictly increasing
degrees in (6) suffice for either cutoff. This proves (7).

Apply the same argument to the reversed pass on y inputs. It uses
the same random bits in a different order; we need only a union
bound on these two marginal claims. The two spaces of (3) are now
the true output prefix through h and input suffix after h, with 1.
Their sum is H_h. For the two half intervals in either orientation,
(6) alone applies to their **entire** lengths. Compute their degrees
in actual incoming coordinates, regardless of how (3) names them;
affine renaming preserves the degree filtration. In each interval
all static wires are common degree-one columns and the active
outputs have strictly increasing degrees 2,...,m0+1. Thus (4)
gives the static wires and exactly the required updated prefix
and unupdated suffix. This proof uses only a union bound over
the six oriented intervals and the full-pass checks, so there is
no conditioning on the output of the midpoint procedure. It also
applies for odd n by the two different middle thresholds.

## 5. Deterministic chain and scope

For (2), y_2 has the monomial x_1 x_3. Inductively y_i has degree
exactly i with monomial indexed by {1,3,4,...,i+1}. The specified
product carries that term forward and no other term of its factor
can produce that degree-i monomial. For i>=3 the remaining quadratic
has degree <=2+(i-3)=i-1 after substituting just the updates
2,...,i-2. At i=2 it omits both indicated variables. Reversing the
order exchanges the roles of the already updated and yet untouched
neighbors, giving the same argument. Thus the interior y_i have
degrees 2,...,n-1 and the interior x_j have degrees n-j+1 in
reverse. Only the two static wires give common affine directions
modulo constants. Formula (5) follows, including the end cuts
where one side has only the static wires. This proof works for all
choices of the unconstrained coefficients, not only typical ones.

All construction steps are in bounded poly(N,s) for fixed parameters.
Use the public length max(2^floor(n/2),s(n)+6) for n>=2, verifying
and using deterministic NOT pairs and the five-letter identity for
odd surplus as in [Q109 Section 4](../weak-reversible.md). At startup
before the O(n^3) construction fits with six gates spare, enumerate
canonically through the known source bound; this is a finite
exception for fixed s. Use empty at n=0 and the shortest spelling
at n=1, where identity and flip have different feasible parities.
On an unhandled table outside the claimed class use the padded
original. No decision between two passing candidates uses the
actual source beyond its permutation.

**Limit.** An arbitrary short word can overwrite a target many
times. Its actual intermediate coordinates need not be expressible
as mixed endpoint coordinates, and even for a single sweep arbitrary
coefficients can invalidate a degree flag (all affine updates give
degree one throughout). The algorithm does not infer a general
trajectory from those tests. A remaining route would need to
supply cheap intermediate names even when they lie outside the
two endpoint spans, or avoid such names; I have no general solution
to that step.
