# First checkpoint

Aim for m up to a small constant times sqrt N. Skip free pairs on
disjoint labels. On the active word choose between two routes.

* A random braid folds the list by sending each exposed gate to one
  end. Its literal edge repetitions average to the collision mass W.
  Degrees after folding count decisions of corresponding random wires.
  When W is large we can release by conditioning on any collision.
  Otherwise the suffix estimate (SP.3) bounds the total incident
  mass on labels of degree above 4 log r. The identity witnesses
  force the active average degree to be at least order log r.
* Find cycles among low-degree labels. Either many bounded length ones,
  or delete all short cycles, then concatenate short paths each with
  two rises and two falls in edge times. Pair simple paths with equal
  ends to get many cycles with no fixed point in their product.
  Rewrite only on the chosen slots by a braid conjugating the gaps,
  keeping their graph connected until the final refresh. Total degree
  on the chosen labels stays small. Randomly order path edges spelling
  each cycle of the residual product to cancel factorial multiplicity.

Critical tests are the time-order criterion, the connected intermediate
bound and in-place inverse counts. The first goal is to remove the
exp(O(log r/log log r)) loss on the branch that loses a label.
