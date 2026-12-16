# Proof checkpoint

The proposed sufficient length is now B N^2/sqrt(log N) for all endpoints.
Keep the dense theorem's better gap above its own threshold. The proof
uses only the inherited endpoint estimate, bounded-window connectivity
and elementary inequalities. Details are being checked before integration.

* For k=floor(min(m,N^2)/16) and q=k/N^2, expose a square from a repeated
  pair or a simple graph cycle of four edges. Its product has distance
  two. A preparatory kernel emits any requested first gate and has column
  sums O(1/q). In the three-cycle case one lost label costs N, paid by
  counting the possible locations of an incident residual edge with a
  degree weight. A weighted fourth trace lower bounds the total available
  cycle weight. Symmetrize with the transpose and a diagonal correction.
* Sweep successive suffixes. At each next gate there is a uniform branch
  of mass at least c q. Allow label-placement holds with probability 1/N.
  The union of possible disagreements loses a point when both endpoints
  of a gate are in it or a hold hits it. Two anchor blocks synchronize all
  decks at cost exp(-O(1/q^2)), inverse polynomial here.
* Erase the holds. For fixed product g close the trajectory by applying
  g inverse at the seam. A variable final interval gives an even (or odd)
  count function with increments 0 or 2. Neighbors differ in count by at
  most two. Moving on a level set and switching at its last step joins
  adjacent codes. Orient a comparison from longer to shorter, so the new
  side has at most one edited real gate. Two reserved physical slots
  suffice, with connector lengths 0 to 4. Each splice uses at most five
  consecutive slots. Count visits by summing Bernoulli mask weights.
* Failure modes to check include conditioning a single fixed core, dropping
  mask weights, high degrees in the insertion block, a label at the twisted
  seam, level sets with several roots at different horizons and the initial
  choice of a particular level member. None can be omitted from the proof.
