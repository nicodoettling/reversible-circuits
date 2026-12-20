# Group tags: joint-law checkpoint

20 December 2026. **Keep, scoped constructive proof in progress.**
[December B](../plan.md), N=2^n, complete-publication
comparisons at enlarged nonuniform poly(N) sizes. Audit the
supplied arithmetic publisher only. The prospective short-tag
comparison is not adopted as a new assumption. No decoding,
testing, or evaluation of a cryptographic premise.

* Denote the D base and one pivot rows by Z. With m sacrificial
  rows write S=[-U R | U], where U is d by m uniform and R has
  D+1 independent fair binary columns. The statistical cost of
  generating this S instead of an iid one is at most
  (D+1) sqrt(p^d/2^m)/2, by the conditional-on-U product
  inequality averaged over U. Do not disclose R. Use the same
  pre-tag error draw to form K=A S+E.
* Change the lower rows F to F+R Z before using any group
  comparison. They must be wider by a superpolynomial-in-N
  factor than the aggregate short translations. Now Y=X-U F,
  and [F+R Z] is computable by group operations on [Z], F,R.
  This makes all the tag context available. Programming only
  the pivot column of S would leave the base tags needed in
  the clear in Y for a joint base-and-pivot comparison.
* Once Z has the desired relation, **undo** the sacrificial
  translation and the distributional change to S. In that
  law the ordinary shift in S, compensated in E, is legitimate.
  There is no need to change R under this translation.
* A possible simplification uses a binary t. For uniform field
  base exponents, replace the group matrix by a rank-one outer
  product using ordinary [Q62](../grid-translation.md) DDH.
  The binary inner product of t with the left factor is nearly
  uniform even given that factor by the same collision estimate.
  Increase the rank back on the augmented matrix. This part
  does not need any short-secret DDH statement.

Next: finish the error, width and joint bounds, and try to
remove the separate marginal step while keeping small evaluation
noise. The group identity alone is not a Boolean reader.
