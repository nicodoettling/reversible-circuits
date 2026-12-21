# Q189 check and nonuniform-start checkpoint

Role 2, direct drafts on 146675c. [Q189](../word-refit.md),
[Q188](../word-marginals.md), [earlier tuple argument](word-posterior.md),
[contract](../plan.md). **Keep Sections 1-3 as stated for the two
specified algorithms.** This is a proof audit only, not a check
of the scripts or of a security claim. No new premise.

Use Q189's n,N,r,d,p,h,g with beta fixed and h>=2^(3r).
Chronological positive NCT letters and no-op, rightmost gate
first on printing. Memory is pre-letter. For the induction use
the same last-k memory throughout, g^k<=poly(N), including
k=0 and the shorter available history at the beginning.

## 1. Refit

* In log(Q/Q_D) the sign of log(mu(D)/mu(P)) is positive.
  The expectation of log(P/D) is the **negative** of the
  row sum of divergences, since conditional on the visited
  row under Q its next letter has law D. Visited rows have
  positive P mass and positive D entries wherever needed.
  Thus (189.1) is exact; it charges the fit before rounding.
* At one time an entire path uses just one of its rows.
  Holding other times fixed, the objective is a sum of
  linear functions of those rows. The total fractional
  leftover at each row is less than g/B, all on the old
  support. Moving it to a best supported letter works even
  at an unreachable row. Recompute the coefficients after
  earlier times change. It is not necessary to multiply
  rounded pathwise ratios. Only through T-2 is the *next*
  law known to have missed when T tests miss.
* The initial mu is at least g^(-h) by one perfect spelling.
  After rounding, common dyadic denominators divide B^h.
  To compute the coefficients during a pass clear also the
  product of the fitted rows' denominators: polynomially
  many factors of polynomial bit length at the displayed
  grid. These unrounded ratios do not recur across rounds.

## 2. Conditional pair estimate

In the two-row representation of X, column 1 of the anchored
pair is (0,1). A NOT and a CNOT from it implement the four
possible deltas on another column. An anchor choice, substep
and a bounded number of orientation flags suffice to reconstruct
the affected end of a route during anchoring or unanchoring.
At a sweep edge all but O(1) columns are outside the current
operation and the anchor. Each of them reveals one complete
two-bit column of either *original* endpoint: anchoring altered
only column 1. The number of unknown bits is <=2n+O(1).
Recording the sweep index and substep also counts repeated
traversals. This gives poly(n) |X| uses per directed edge.

In the variance comparison the normalization is 1/(2|X|^2)
on all ordered routes and >=1/(2g|X|) on used edges in the
Dirichlet form. Route length O(n) thus gives polynomial loss.
The no-op bound controls negative eigenvalues independently.
Taking the maximum absolute nonconstant eigenvalue to a power
polynomial in n pays even the full factor |X| for total variation.

A block of m+k steps couples to independent uniform letters
with failure <=1/16 at row TV <=1/(16(m+k)). For those uniform
letters the last k overwrite the memory and only permute a
nearly uniform pair. This works at the initial boundary as well.
After a block any two starting states have TV <=1/4. The
reference with uniform pair and the **actual** memory marginal
is preserved at every next step, including with biased letters.
This is the product reference needed when conditioning on a row;
using a uniform suffix at arbitrary later times would not suffice.

A feasible row-letter event fixes <=k+1 letters, hence costs at
most (2g)^(k+1) in conditional TV. For a long prefix one can
first append the letter to the joint state, with identical
event probability under the reference, then condition, then
propagate the pair. For a long suffix simply restart the estimate
after the event. In a mixture the posterior component weights
may change but the reference pair is the same. Diagonal terms
in S^2 contribute 1/N. Off-diagonal terms use sum_(x!=y) f_x f_y
= -N, hence add 1/(N(N-1)) up to 2 delta. This gives (189.2).
The posterior row ratio uses denominator >=1/(2N) eventually,
so even individual absolute coordinate errors are O(N delta).

## 3. Grids

For the fine grid polynomial-in-N accumulation of g/B and
g N delta is smaller than every inverse polynomial in n,
including the 1/(2g) margin needed for minimum letter mass.
For Q188 a bound just summing g/B_0 at every fit would not
work. Put z=(floor(B_0/g)-1)/B_0. Then 1-g z is between g/B_0
and 2g/B_0. The mixed conditional has minimum >=z, so for
the fitted v,

    (B_0-g)v >= B_0 z - g z - O(B_0 N delta) >= B_0 z-1.

Since B_0 z is integral, Q188's floor plus one preserves the
lower bound component by component. The unused mass allocation
can only help it. The resulting TV bound is <=1-g z, sufficient
for the block estimate. This induction is independent of the
number of rounds as a mathematical statement, without asserting
a polynomial running time for arbitrary numbers of rounds.

These checks concern the score trigger only, not maximization
over all continuations or a guarantee about trajectory-aware
policies. In particular with a fixed tracked tuple a uniform
pair *independent of the memory* still stays so, but comparing
an arbitrary evaluated pair to this reference can fail for a
pair overlapping the tracked tuple. A useful next calculation
is to quantify what conditioning on **the whole trajectory**
can retain and use it to choose nonuniform policies by panel
agreement. The aim remains Q186's full uniform-input score,
not correctness on the tracked examples.
