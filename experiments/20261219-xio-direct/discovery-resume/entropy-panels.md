# Entropy-sensitive sampling for hidden signs

21 December 2026 on 146675c with direct drafts.
[Q202](../sample-selectors.md), [Q199](../selector-chains.md),
[Q201](../linear-advice.md), [common game](common-parity-game.md),
[checkpoint](panels-checkpoint.md). **Independent audit and
unconditional selector result. Not unrestricted coverage.**

## 1. Check of Q202

**No blocking error found in Sections 1-3.** Use N=2^n
and chronological paths on positive distinct-wire n-wire
NCT words with internal blank, rightmost gate first in
products. All quantities below refer to the public price
history on the common input table. Sampling in this note
is a proof device; the deterministic compiler enumerates
rules, not the hidden permutation.

* Q199 permits fixed rules maximizing on graph tuples.
  At a fixed cut one has the entire loss sequence of
  each such rule on the actual history. The minimum
  of their means is at most the mean under any one law
  on tuples. Only this implication, not a small maximum
  loss over trials, follows. Repeated entries are fine.
  In Q201 the coordinate features on all tuples and the
  hidden tensor of probabilities have the requisite
  normalization, including nonnegativity. The tensor
  argument here is for nonnegative graph samples.
* The parity game can use signed entries by the two
  columns per coordinate in the common game. For its
  field panels every ordered pair of distinct sites is
  uniform, because the two distinct images specify the
  field multiplier and offset. For test vector v the
  conditional means of two scaled summands are draws
  without replacement from the population N s(x)v(x);
  their covariance is minus its population variance
  divided by N-1. The conditional quantization errors
  have zero cross term. The single second moment is
  L^2 ||v||^2/N, giving (202.1), also for k=1 with no
  off-diagonal terms. The compiler does not need the
  hidden probabilities. For k=N and uniform weights
  the empirical vector is exact although the stated
  upper bound is positive.
* Subtracting m before applying the common PSD envelope
  is valid because the two price scores are differenced.
  Jensen on the square root gives (202.2); summing, then
  applying Cauchy over cuts to (C4), gives the constant
  9/256 in (202.3). The gap bound uses z* a maximizer
  at s; the strict gaps pay at most variance divided by
  gap, and ties cost zero. Per-trial minima of bounds are
  valid for the **same** estimator law. One cannot take
  that minimum over estimators with different panel laws
  trial by trial without another argument. The duplicate
  Section 4 number is only editorial.

## 2. A public list independent of the weight cap

For any signed argument s of l1 norm one at a cut put

    p_x=|s(x)|,     D=sum_x p_x log2(N p_x),     0 log 0=0.

Thus D=n-H(p). In the common game it depends only on
the current account weights, not the unknown cut. For
any fixed positive integer C there is a public list of
poly(N) deterministic rules which works for every s at
once. For any one integer

    1<=k<=C n,       k(1+D)<=2C n,                              (E1)

the best fixed rule on the entire price history has
mean loss at most

    4 mean_t sqrt( sum_x p_x G_t(x,x) / k ).                   (E2)

Here G_t is any Q202 centered price envelope at this cut;
it can depend on t and the actual history. More generally
the factor four can be replaced by 2/(1-eta) for any
fixed rational 0<eta<1 by increasing the fixed exponent
of the rule count. One can choose k comparable to
n/(1+D), at least one, since D<=n. The estimates below
also yield a gap-sensitive form. This does not require
the locations of large weights to be known before pricing.

### Proposal addresses and one law for every trial

Index kN positions by (i,j), 1<=i<=k, 1<=j<=N.
Use pairwise independent uniform public addresses X_ij.
For example encode the positions by distinct field elements
in GF(2^(2n)), apply a uniform affine map allowing zero
multiplier, and take n coordinates. This works since k<=N
eventually. The field implementation and its enumeration
are poly(N) by the same construction as Q191 with 2n
in place of n. There are N^4 seeds. Pairwise independence
here includes the possibility of repeated addresses.

For x of positive mass set l_x=ceil(N p_x), in [1,N].
Whenever X_ij=x, include this position with probability

    [j<=l_x] N p_x / l_x,

independently conditional on all addresses, and give it
the sign of s(x). Never include a zero-mass address.
Put

    s_hat=(1/k) sum_included sign(s(X_ij)) e_(X_ij).

Its expected total number of positions is k; its l1
norm need not be exactly one. This has no effect on
the maximizing selector. Each x contributes expected
p_x in absolute mass on a single row i. For every v
the different positions' contributions have zero
covariance by pairwise independence and separate coins,
and their summed second moments on one row are
sum_x p_x v(x)^2. Consequently

    E s_hat=s,       Cov(s_hat) <= diag(p)/k.                  (E3)

The proof samples neither a hidden prefix nor a price.
The vector s stays the same on every trial of the cut.

### Encode only occupied positions

Give the seed, then the included j's in each row. Use
one continuation bit and a sign, then the code for j
consisting of floor(log2 j) zeros and its binary digits.
End each row by a zero continuation bit. An included j
costs <=3+2 log2 j bits. Including row delimiters the
expected length **besides the fixed public seed** is at
most

    k (4+2 sum_x p_x log2 l_x) <= k(8+2D).

Indeed log2 l_x<=1+log2^+(N p_x), and the negative
part of the weighted log sum has magnitude at most
1/(e ln 2)<1 by maximizing -v log2 v on [0,1] and
averaging over N entries. The bit bound depends on
the mass of heavy coordinates, not only their height.

Enumerate the field seeds, k and every string of length
<=ceil(16 C n/eta), ignoring invalid encodings. Include
the rule maximizing the signed sum on the decoded list
with fixed ties, including the empty list. By (E1) and
Markov the proof law fits with probability >=1-eta.
Conditional on fitting it need **not** be unbiased.
Instead, take the expectation of the nonnegative loss
under the original untruncated law. Conditional mean
loss on fitting is at most that bound divided by
1-eta. Apply (E3) as in Q202, average over the trials
and take the best one fixed decoded rule. This proves
(E2) at eta=1/2. All enumerations have fixed polynomial
size in N. The rule list is public before any prices
and includes all sign choices independently of the
weights and the source. It can coexist with the original
Q202 rules, but (C4) then concerns their joint history.

## 3. Consequences and limits

For a true path write p_(i,u)=|s_(i,u)| and D_u its
entropy deficit. All misses imply simultaneously for
every account u and every k satisfying (E1),

    sum_(i=1 to h-2) mean_t sum_x p_(i,u)(x) G_(t,i)(x,x)
         > 9 (1-eta)^2 k / (256 (h-2)).                        (E4)

Indeed (C4) and Cauchy give this directly. Even though
the locations of the weights at an internal cut are
unknown, one can upper bound the left hand side for
any fixed account by pairing the sorted weights with
the sorted **time-averaged** diagonals per cut. For a
mixture pi of accounts the same sorting bound uses the
one vector sum_u pi_u |f_u| before transport, because
the permutation at the cut is common. For (E4) average
the right sides with the same pi, choosing k separately
for each account. These are computable checks or can
be weakened by using the integer condition based on
log2 L instead of D.

For each trial the unconditional expected loss is also
at most

    r0 + sum_(d_z>r0) sum_x p_x (z(x)-z*(x))^2 / (k d_z)

for every r0>=0 using Q202's gaps. Take a per-trial
minimum with the unconditional envelope and two, **then**
divide the mean by 1-eta. No conditional covariance bound
is presumed. With L=N max p_x, D<=log2 L and
sum p_x G_xx <= L trace(G)/N. Even that crude envelope
changes the squared cap L^2 at k of order n in Q202 to
order L(1+log L) at the same polynomial-work scale.
For a diagonal bounded uniformly by b0 the variance
term is at most b0/k regardless of the location of the
large weights. A mass of 1/n on one coordinate and the
rest uniform elsewhere has D=O(1) but exponential L.

At the opposite boundary a point mass has D=n and
the sample rule naming that one point directly is
exact, though the generic bound need not be tight.
At uniform weights Q202 may have better constants.
The new rule does **not** turn the sampling budget
into an arbitrarily high polynomial in n. In particular
the loss over h cuts is not bounded just from the
source length promise. See also [capped parity](capped-parity.md)
for a route changing the required calls themselves.
