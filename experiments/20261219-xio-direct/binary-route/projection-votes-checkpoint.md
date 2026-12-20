# Q87 checkpoint

20 December 2026. [Q87](../projection-votes.md), direct proof
audit and construction under [December B](../plan.md).

* No blocking error seen. At the comparison fix only the child
  record and its supplied context when averaging the protected
  hits. The TV translation is then applied pointwise on the full
  context, not after hiding the permutation. Uniform-query utility
  uses a different, ordinary iid experiment.
* New fit: replace q times the protected inner products by those
  inner products minus r/c times the whole-table inner products,
  dividing by 1-r/c. No changed locations are used. Conditional
  on the child fields, the coherent part of the change has
  multiplier q w_1/k-r/c instead of q w_1/k. The squared count
  error averaged over k is O_c(n^2 q r/M). The remaining trace
  term is O_c(q r R/M). Thus for the Q87 settings the squared
  translation bound costs O_c(n^2 R q r (n^2+R)/M), up to
  rounding. Rank M^(3/5-epsilon) fits.
* Checking the same argument with Q86's vanishing rate and a
  Q85 utility that may decrease, together with actual printing
  costs. The raw comparison is still a construction obligation.
