# Q187. A table-only search over all word trajectories

21 December, direct drafts on 146675c. [Q186](uniform-word.md),
[contract](plan.md). **Unconditional algorithm and quantitative
alternative; the all-source utility bound remains open.** No new
assumption, no inference about the difficulty of any premise.
The bounded procedure searches over a set that includes every
possible input word, using the target table only. It can be
combined with other table-only searches by returning the best
actual score. It does not publish an analogue of an amplitude,
a real-valued circuit or a history. The only successful output
is one ordinary word.

## 1. Statement

Use exactly the Q186 constants, in particular p=2^(-d),
H=2^(3r), L=2^(floor(n/2)-5r), N=2^n, for large n with d>=16.
Let f be the sign of the desired last output on the N inputs.
Let G consist of the distinct allowed positive n-wire NOT, CNOT
and two-control Toffoli symbols (unordered controls, distinct
wires) plus a no-op deleted before printing. For clarity write
words in chronological order internally; the printed product
has rightmost applied first. Use length h=H, or any public
H<=h<=L. Let Omega=G^h and M=|Omega|. Use counting measure in
all norms on Omega. The scalar

    S(w) = (1/N) sum_x f(x) (-1)^(last bit of w(x))

is in [-1,1]. For **every** promised input there is a w with
S(w)=1 by padding. Neither choice of h nor any other search
decision may depend on the input spelling. Use

    T = h ceil(log2 |G|) + n^2,   J=8T.

There is a randomized bounded poly(N) algorithm for this problem.
It either prints a word with |S|>=4p or gives blank. Its entire
law is identical given equivalent inputs. In each unsuccessful
round t it computes a real function A_t over Omega, starting
with A_0=1, and a compressed attempt B_t at S A_t; the
representation, actual computation and price are below.
Outside an event of probability <=2^(-T) eventually, the
following implication holds **simultaneously for all paths**:

    If the search finishes blank, every w has A_t(w) != 0
    at all t and

      sum_{t<T} log2 max(1, |B_t(w)|/(4p |A_t(w)|)) < 20T.       (187.1)

Consequently at *every* exact spelling, not just at a prescribed
one, the compression must have

    |B_t(w)| < sqrt(p) |(S A_t)(w)|                               (187.2)

except in <64 T/d rounds. Thus even preservation at an exponentially
small relative level on a small fraction of steps at **one**
such path would suffice. The algorithm is not given that path.
In a proof one may specialize (187.2) to the actual input
spelling, to any other spelling or to all members of a family
with an arbitrary placement of no-ops.

This is a loss diagnostic, not yet a guarantee ruling the loss
out. It is relative to the *current* input to each compression,
not the initial amplitude divided by the number of rounds.
Section 5 gives more uses of the same criterion, including
a version without randomized damping for exact low ranks.

## 2. A score oracle and search without enumerating Omega

Represent a rational function on words by a row, a sequence of
h letter-dependent matrices (one per position, widths may vary)
and a terminal column, contracted in that order. The score S
has width N: start with row f/N, at each letter use the
permutation matrix with a one from x to its image, terminate
with the sign of the last coordinate. The start and end can
be absorbed into the first and last matrices. Sums are direct
sums with the obvious boundary scaling and products are
Kronecker products. To sum over paths, replace each matrix by
the sum of its local letter matrices. To restrict to any prefix,
use the specified matrices in that prefix. Thus inner products
and norms squared are exact polynomial work at polynomial
width and bit sizes. In particular S squared tracks two
addresses under the **same** letter, not independent ones.

At round t test

    ||S A_t||^2 >= (4p)^2 ||A_t||^2,    ||A_t|| > 0.             (187.3)

If true, fix each successive letter to maximize the ratio
of the two corresponding restricted sums of squares, ignoring
zero denominators. Their weighted mean is the old ratio, so
the final ratio is S(w)^2 >= (4p)^2. Only that literal w,
without no-ops, is printed, with the last output designated.
All maximizations use deterministic first ties. The test
includes a separate nonzero condition even when the ratio
cross-multiplies to zero.

On failure set C=S A_t. Compute B_t from C as in Section 4,
or by any table-only bounded procedure of the stated size
with the same norm bound. **After B_t is fixed**, draw a
fresh uniform integer l_t in [0,2^J), lambda_t=1+l_t/2^J,
and set

    A_(t+1) = (B_t + p lambda_t A_t)/(6p).                      (187.4)

This is addition of descriptions, not replacement of every
leaf of B_t by a copy of A_t. The compressor must give a
new bounded-width description. The bound required is

    ||B_t|| <= 4p sqrt(M).

By induction ||A_t||<=sqrt(M); on a failed test C already
meets the displayed bound. Stop with blank after T failed
rounds. There is no assumption of independence between
compressions at different rounds.

## 3. The simultaneous alternative

Fix a path w only for the analysis. Work while A_t(w) is
nonzero and the search has not stopped. Write

    z_t=B_t(w)/(p A_t(w)),  D_t=log2 max(1,|z_t|/4),
    Z_t=max(0,-log2 |z_t+lambda_t|).

A zero in the logarithm gives Z_t=+infinity. If |z_t|>=4
then |z_t+lambda_t|>=|z_t|/2. For all z_t, (187.4) gives

    log2 |A_(t+1)(w)/A_t(w)| >= D_t - log2 6 - Z_t.              (187.5)

Regardless of the adaptive history, for 0<=u<=J the fresh
grid gives Pr[Z_t>u | past]<=2^(1-u)+2^(-J)<=3*2^(-u)
by interval length. Pad stopped histories with Z_t=0.
Put Y_t=min(J,Z_t). Integration of the tail gives

    E[2^(Y_t/2) | past] <= 1 + (ln 2)/2 int_0^J 3*2^(-u/2) du
                          <= 4.

Iterate conditional expectations: the chance that the sum of
Y_t exceeds 16T is <=4^T / 2^(8T) = 2^(-6T).
The chance that any Z_t exceeds J is <=3T 2^(-J).
Union over M<=2^T paths, so the combined exceptional
probability is <=2^(-T) eventually. This also covers any
exact cancellations causing zeros. On a run ending blank
outside that event, telescope (187.5), using
|A_T(w)|<=sqrt(M) and A_0(w)=1. The sum of D_t is at most
(1/2+log2 6+16)T<20T. This proves (187.1). On a path with
|S|=1, a violation of the strict inequality (187.2) contributes
at least d/2-2 to that sum, proving the 64T/d bound.

## 4. A concrete bounded compressor

Here is one rule. It has no parameters derived from the
spelling. Fix a positive integer kappa, K=N^kappa. Use
precision P=32(T+1)^2(kappa+1) bits after the point. Keep a
list of prefixes at each cut, starting with just the empty one.
At each successive cut j=1,...,h-1 form the list of **all**
one-letter extensions of the previous retained list. For each
extension v the row vector is (C(vs)) indexed by remaining
suffixes s. Form the Gram matrix of these <=K |G| rows using
the inner product operation of Section 2; never enumerate s.

Choose an independent sublist of size min(K,rank) by the
first independent rows, then make the following exchanges.
For each row, calculate its least squares projection onto the
current sublist. If a coefficient has absolute value >2, replace
the corresponding selected row by that row, in first-violation
order, and repeat. If rank zero, return B_t=0. When stable,
use the projection coefficients for the transition from
each old prefix and letter to the retained new prefixes.
Round each coefficient to the nearest multiple of 2^(-P),
ties down. At the final letter simply use C(vs) for the
retained (h-1)-prefix v and last symbol s, rounded the same
way. A one-letter tensor needs only that last step.

All Gram calculations, including the final values, are for
the original C of this round. An exchange increases the
determinant of the selected Gram matrix by a factor >4:
take squared volume, and project perpendicular to the span
of the other selected rows. The new perpendicular part has
the specified coefficient times the old one plus an orthogonal
remainder. All positive Gram determinants are between
2^(-poly(N)) and 2^poly(N) by clearing common denominators
and using determinant expansion. This bounds the number
of exchanges and the size of each temporary rational solve.

Call the resulting product Z. Divide Z by the smallest
power of two >=1 for which the quotient B_t has norm
<=4p sqrt(M), checking by exact sums of squares. This
normalization is part of the measured retention. Before
normalization the rounded entries are bounded by 3 on
internal transitions, and by sqrt(M)+1 at the end.
Therefore the scaling exponent is
O(h log(K+2) + log M + d + 1), including zero tensors
with no scaling. The rounded entries stored in B_t have
bit length bounded independently of input denominator
growth. This rule can be run for any fixed K polynomial
in N, with the corresponding precision increase.

For clarity, A_t is stored as the sum of the initial
constant and at most t compressed chains, each with its
current rational multiplier from (187.4). Each multiplier
has O(T(J+d+1)) bits by direct multiplication. Width is
<=1+tK before taking the product with S. For a common
denominator in a contraction, clear the finitely many
rational entries at each position, then multiply these
denominators over h positions. The bit bound adds, not
multiplies, and the number of paths contributes O(log M)
plus the logarithm of the number of internal index sequences.
These are polynomial in N. The searches over rows, columns,
letters and positions are polynomial too. In particular
there is no recurrent exact inversion of a Gram matrix
whose unrounded output becomes the next input. The large
precision and gate counts in this construction are not
claims of practicality.

## 5. Exact and approximate interpretations

For an exact variant omit damping, normalization and rounding,
and at step j use the tensor S^j (entrywise power). Start
from 1 and multiply by S, compressing by Section 4 *without*
loss only if the extension rank never exceeds K. Otherwise
leave this variant, retaining any successful scores. When the
rows really span, induction over cuts shows that the compressed
chain gives the exact tensor: each prefix row is a linear
combination of retained prefix rows, and extension preserves
that expression. Conversely, if the full prefix versus suffix
matrices at every cut have rank <=K, this procedure never
needs to discard a dimension. Exact coefficient sizes here
are polynomial: the retained rows are the true S^j rows, of
denominator dividing N^j and magnitude <=1; inner products
sum <=M such products. Apply the same determinant bound
to these entries at every cut and power.

If all powers through T fit this exact variant, it succeeds.
Otherwise (187.3) failing on each consecutive power would
give ||S^T|| < (4p)^T sqrt(M) < 1, impossible on the promised
word. In the approximate variant, a small *total relative
squared error* at typical words is not sufficient by itself:
a correct path could have extremely small mass. The point
of (187.1) is that the relevant comparison is with the
amplitude on that same path **immediately before** each
compression. The search is free to retain other words instead.

One can also try multiple compressors in a round. A cheap
way to protect different directions is to form a linear
combination of their outputs before (187.4). Section 3
applies verbatim whenever the total norm bound and additive
width budget hold, and the current lambda is sampled last.
No use of the input spelling to choose the retained rows
or to choose between policies is allowed.

**Remaining obligation for B.** The Q186 average requirement
is met, for example, if on its actual query distribution for
each source the chance of either printing or retaining at
least sqrt(p) relative amplitude on an exact path in at least
64T/d rounds on a blank run is >=3/4. The second alternative
then costs at most 2^(-T) by Section 3; the utility is
>=4p(3/4-2^(-T))>=2p. This is not a proposed assumption or an
estimate of that chance. In particular, feasibility of some
exact source word proves neither the rank nor the retention
condition. Try to preserve the value on a correct trajectory
using an identity in the underlying color process, not merely
a small mean squared approximation error.

## 6. Reference implementation and unit checks

[Reference implementation](word_filter.py), [finite checks](
check_word_filter.py), [record](word-filter-results.json).
From the repository root at 146675c with direct drafts, Python
3.14.4, standard library and deterministic inputs:

```sh
python3 -B experiments/20261219-xio-direct/check_word_filter.py
```

All 16 Boolean controls on two bits were used as the true
three-wire last-bit flip. First score all 35,152 (table,
three-letter path) pairs on the full three-wire alphabet
including no-op, independently checking the two-address
contractions and the conditional ratio exit. Second, use
four chronological slots, each with a no-op or one of four
targeting letters (NOT, either CNOT or Toffoli on the last
bit). These span every truth table by the four binary
monomials. Each of the exact and rank-one representations
was checked at all 10,000 (table,path) pairs. The exact
one agrees, the lossy one respects its energy cap. The
script also checks the exchange rule and 1,746 grid tails.

With |S|>=4/5 as a finite exit threshold the exact variant
with cap 16 returns on 16/16 controls. The damped version
with four rounds and 12 fractional bits at each of the two
fixed grid fractions 0 and 3/4 returns respectively on 8
and 8 controls at cap one, 12 and 10 at cap two. These
are unit cases with small dimensions and different d,
not evidence for the asymptotic utility bound. They are
not security tests. The default reference precision uses
a conservative larger exponent derived from the cap's bit
length. Both explicit test tapes are deterministic, not
random samples from the theorem's grid experiment.
