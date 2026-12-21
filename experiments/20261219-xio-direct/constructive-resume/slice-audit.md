# Q183 transfer audit, Sections 1-6

Role 2, 146675c with direct drafts. [Checkpoint](slice-checkpoint.md),
[Q183](../slice-pairs.md), [plan](../plan.md). **No blocking
issue found.** This is an audit of the transfer, not proof of
existence of the issuer. No comparison premise used beyond the
hypothetical output guarantee of that task itself.

Use the December B convention throughout: for each fixed polynomial
source bound, positive distinct-wire NCT, unordered controls,
rightmost first, same n wires, N=2^n, exact on all inputs and tapes,
bounded poly(N) generation, one eventual common length of order
N^(1-eps). Comparison concerns all public data and words given
both equivalent inputs even at unequal lengths, uniformly at
nonuniform poly(N) size and poly(N) fresh calls, negligible in N.
Use Q183's fixed rational alpha,g, with 0<alpha<1 and
0<2g<min(alpha,1-alpha). Use its m,M,z,B,h,p,E,L,d exactly.
Here h=floor(gn/10^6), so p^-1 and B are powers of N up to
constant factors; inequalities involving h below are eventual.

## 1. Scores, caps and arithmetic

* For the converse use any rational parameters with alpha-g >
  1-eps and the stated constraints. The big-Theta constant
  fits by strict slack. The affine-flat points have the
  indicated negatively correlated membership indicators:
  translations give the one-point law and invertible linear
  changes are transitive on nonzero differences. For a true
  word the score is the count, of expectation mu>=pB/2 and
  variance <=mu. Eventually p^2 B<=mu/2, so the loss is at
  most 4/mu. Retention uses just the common table and output.
  This does not certify comparison for the raw spelling.

* There are M(binomial(N,2)-1) constraints, equally many per
  row, so the uniform initial row law is feasible. A draw at u
  picks rival y with unconditional probability E w(u,y). The
  size bound follows from Bernoulli concentration at mean E
  before replacement. The sum has B terms of range at most two,
  so the given two-sided exponent p^4 B/8 is valid. There are
  at most 2^O(n^2) flat descriptions needed, and <=(1+n^3)^(L+1)
  words; (L+1) log n/(p^4 B) tends to zero exponentially.
  Thus, except with negligible probability, for every retained
  word and flat the observed score implies
  E sum_{u in F,y} w(u,y)a(u,y) >= p^2 B/2 (E the scalar Mp).
  Multiplying the *sum* by M/B yields p/2. Uniform inclusion
  B/M converts the expectation with blanks counted as zero
  to <w,G>, and retention probability >=p gives (183.2).
  There is no missing extra B/M after this normalization.

* Unconditional estimation has summand range 2M/B, and error
  p^2/32 with the specified trial count costs at most
  2 exp(-128 n^2) per coordinate. Clipping is harmless. For
  the cap step, let r be normalized before capping, w' after.
  The log ratio log(w'/r) is a constant off saturated rows
  with only nonpositive deviations on saturated rows. Thus
  its v-average is >= its w'-average since v has each of
  those row masses <=1/E. The latter average is nonnegative.
  All rows stay positive; cap projection does not add KL to
  the initial multiplicative-weights estimate. Even at ties
  proportionally splitting the remaining mass is well defined.
  Adding the update bounds gives two losses p^2/32, one
  p^2/16 and at most 48 n log(2) p^2/(4096(n+1)) from
  initial divergence. The remainder exceeds p^2/4. The
  comparator on E distinct rows giving each one rival mass
  1/E is feasible, hence the strict-below-threshold exception
  count is <E, not a simultaneous per-flat condition.

* A common denominator for the estimates is the trial count
  (M/B integral), including clipped values. Conditional on a
  row, capping cancels entirely. Hence per-coordinate weights
  within a row can be formed from products of at most H integer
  update numerators with the same denominator, then normalized
  by one row sum. The resulting row-mean factors cost
  O((H+1)(n+log(n+2))) bits each. Multiplying all these
  denominators into the common marginal denominator **adds**
  their bit lengths. The new denominator is bounded by E
  times the sum of the updated integer numerators (plus
  harmless common factors); saturated rows use denominator E.
  Thus no exponential-in-H growth of bit lengths. Bounds and
  concentration union over all rounds, directions and fresh
  calls, since they are uniform conditionally on the past.

## 2. Space averaging and votes

For each fixed u the flat through u is determined by its
direction. On the finite uniform spaces of directions, the
two walks in Section 3 have a return and one other orbit of
ordered pairs. Down then up picks among 2^(m-j+1)-1
extensions of the smaller space. Up then down picks among
2^(j+1)-1 hyperplanes. This gives exactly t_j and r_j in
the order stated. For a mean-zero unit vector f the squared
norm of U_j f equals

    a_j + (1-a_j) ||D_j f||^2.

Even when a_j<0 the coefficient of the norm is positive and
D_j on the centered space has norm sqrt(c_(j-1)); D_1
annihilates it. The product of 1-r_i telescopes to
2^j/(2^(j+1)-1). Composing s=16h contractions squares to
at most 2^-s. Summing over labels costs only initial mean
squared norm <=1; omitting the blank is correct. The expected
exception count divided by E is <=256*2^(-11h); Markov
suffices. This calculation permits l=z+16h below 2z.
The margin loses at most twice p^2/16 due to conditioning.

In a fixed good space and coset, each trial covers a specified
u with probability 2^-s. Condition on exactly the indices that
cover, **not** on which words pass. Their true-minus-one-rival
votes in [-1,1] are independent with common mean >=p^2/8
outside the two exceptional sets. For at least K 2^-s/2
such indices the probability of a nonpositive sum is at most
exp(-K 2^-s p^4/256). The probability of fewer indices is
at most exp(-K 2^-s/8). This tolerates the union over all
constraints, with no union over candidate labels inside a
single sample required beyond those constraints. Strict
plurality implies at least one active index. The test on the
completed table should count abstentions as wrong. Conditional
on a good learned mixture, n^2 independent attempts suffice.
The random coset order is needed for comparison, not for
these tail bounds.

## 3. From assigned pairs to words

Use [Q108](../exact-probes.md) Section 1 as the earlier
deterministic probe lemma, [Q109](../weak-reversible.md)
Section 3's Boolean compilation, and [Q24](../orbit-copies.md)
Sections 1-2, not a purported normalizing word for a given
matching. Here are the interface checks.

1. Choose a basis of S extended to the full u space, using
   one affine convention to name cosets, and leave t separate.
   With a=32h, l-a=z-16h>0, m-l>=0, and a+1>=3 eventually.
   For a fixed coset, v and t the map from the remaining x
   into n bits is injective affine, so Q108 applies without
   requiring an extra wire for controlling W. Inside the
   local register the coset pattern alone leaves 2^(a+1)
   available labels. A Boolean result controlling a triple
   can be relabeled within these, and any final double swap
   is two triples. This localization has to be true for the
   **net** instructions, not for individual gates of W.
2. Flat membership is a conjunction of affine parity tests.
   Equality takes an OR over the two matchings of two ordered
   pairs, each a conjunction of bit equalities. Blanks are
   inactive, also when a placeholder word has the right
   output. Count for each eligible i by reducing triples of
   binary rows to two (carry shifted one position) until
   two remain. If the count is r, its next value is
   r-floor(r/3); the excess over two shrinks by a factor
   <=2/3. Width ceil(log2(K+1)) suffices because the
   nonnegative total never exceeds K. XOR of two inputs
   and a majority of three each have depth <=8 over AND,
   NOT, so a full adder fits 16 levels. Even a serial
   final carry and a comparison per rival, followed by
   balanced AND over all rivals, fit the 1024 coefficient
   with room. Use strict comparison to any earlier active
   rival index, non-strict to later ones. This selects the
   first occurrence of the winning label. Q109's fourfold
   AND price gives poly(n)(K+2)^2048 leaf copies. All
   comparisons are on the original arguments.
3. For each i the swaps for v!=0 also toggle its reserve
   at v=0, possibly many times. Regardless of their parity,
   comparing to the ideal i action on the whole coset costs
   at most two points per x. The ideal permutation for i
   need not have an even word. Conjugation by W_i preserves
   this count. In comparing ideal W_i and P conjugations,
   even reversed orientation within a correct output pair
   gives the very same transposition. An incorrect one costs
   at most four points. Only the P-conjugated comparison
   family needs to partition the target swaps, with missing
   swaps for abstentions. Subadditivity follows by inserting
   intermediate products and left/right invariance of the
   disagreement count. The resulting bound is indeed
   8E+2MK/2^a, where K/2^a<=2^(-11h) eventually. The residual
   is even: each double swap is even and C_b has N/2 pairs.
4. K<=2^(21h) eventually since the defining exponential
   is 2^(20h) times a polynomial. Absorb the +2 into an
   absolute constant for the fixed exponent. The synthesis
   exponent over M from the main term is at most
   (2049*21+32)h + gn/16 - gn - 16h, up to polynomial
   factors. Since gn>=10^6 h this is well below -h.
   Q24 sparse correction and every subset product thus have
   price poly_g(n) N/2^h. The argument includes every copy
   of W, not merely the stored samples.

I checked the recovery interface also against the two earlier
direct files at the path of the plan (orbits-v1.md Sections
3-5 and orbits-v2.md, 'Recovering from any such short words').
With tau=P^-1, C_b=tau^-1 T_b tau acts freely in the chosen d
directions. The least-image phase shifts additively. The
pinned-bit cost there with k=h is poly(n)N/2^floor(h/2).
Write D=2^d and J=D^6 for that assembly, not Q183's mixture
parameters. The phase sort costs poly(n) J^4 D^3 times
N/2^floor(h/2), and the completed block error is at most
DN/sqrt(J)+6N/J<=7N/D^2. The controlled suffix tables
have a second prefix bit spare. For the ideal blocks Q_a,
conjugating a reference exchange by the shifted-block word
and following the product in rightmost-first order gives
F_(i,a) F_(i,0)^(-1) on the destination, where
F_(i,a)=Q_(a+e_i) Q_a^(-1). It corrects the replicated
F_(i,0), charging only block zero and at most four times
the completion error per adjustment. Thus O(dD) repeated
uses still cost poly(n)(N/D + D^28 N/2^floor(h/2)),
bounded by poly(n) N/D since floor(h/2)>=50d. No B_i
normalizers, prior cryptographic step or source parsing
are used here. Deterministic **canonical** C_i in the
older zero-gap result are not needed for this part: we
only use the common polynomial-time map on supplied exact
words and their common target table, not a zero-gap claim
about their generation. Invert the compiled tau.

There is strict eventual room to pad to
2^floor((1-g/(200*10^6))n). For example an identity
of length five comes from the commutator of a NOT on
a control and the CNOT it controls, times the resulting
target NOT; lengths two and five permit any gap >=4.
Use table verification and Q183's spelling fallback with
the same padding. Keep the finite conventions of the earlier
chain, notably no common target length for both one-wire
parities.

## 4. Joint comparison

For a deployment switch condition only on the already
learned questions, the chosen mixture index and data
independent of this space experiment. Do not fix preceding
trial flats in that experiment, the selected space, the
position of the first good space, or the pass flag.
Sample the posterior of S and the coset order as in the
checkpoint: for every extension S of dir(F) the prior
space mass, chance of assigning the containing coset to
the given position and reciprocal number of z-flats there
are the same. There is a bijection between extensions and
(s-dimensional) subspaces of the quotient by dir(F).
Now regenerate peers at either prescribed spelling with
fresh coins. Shared spaces do not make a sequential
conditional-uniform argument valid, but this resimulation
works for every intermediate hybrid.

Learning trials need only fresh F, with later questions
recomputed. Every history question including the fixed-size
replacement is valid for both spellings because they give
the same table. Comparison does not rely on any intermediate
hybrid meeting the honest utility guarantee. Uniformity over
polynomial-size advice covers fixing independent histories
and both spellings; ideal rational sampling can be simulated
to negligible error by the n^2-attempt prescription (trivial
choices made directly). The total number of switches and
random choices is poly(N) for fixed parameters, including
polynomially many fresh complete outputs. Take a common dummy
instead of failure in the comparison and restore the literal
fallback at the two honest endpoints only. Each is charged
by negligible total failure, without any conditional security
claim. Thus Sections 1-6 give the stated equivalence subject
to the cited deterministic compilation inputs; they do not
construct the weak issuer.
