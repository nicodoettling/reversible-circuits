# Q78 audit and reference packing checkpoint

20 December 2026. **Keep, conditional.** [Q78](../hamming-pairs.md)
implements its change of predicate for [Q77](../twin-sums.md),
with [Q76](../independent-batches.md) pricing. No new premise,
no certification of the unresolved reader. December B as in
[plan](../plan.md), not a uniform word law.

* Undoing t0 is in Z/p **after** scaling. The forced w identifies
  the side from its own z if needed. In a block the second 2p
  positions contribute p to the pattern distance and 2p(1-X)
  to the inter-key distance. The first 2p contribute p-a+2av_b[j]
  and 2pX respectively, even at X=0 or a=0. Thus the balancing
  does not need the other key.
* R/2 = U/2-B/2-P/2 = P/2 mod P. The common run of ones
  cancels this and the negative coefficients. Flipping a prefix
  against 0101... adds one exactly on odd prefixes and never
  subtracts. In (78.2), even 2V=P-2 stays below P with that
  extra one, and 2V=P/2-2 stays below P/2. The margin has
  slack since P>64.
* B/2+P <= U/4 follows from 2p(k+1)<=p^2. The clamped law
  costs at most 2 exp(-U/8) versus a binomial weight; ties add
  at most U^2 2^(-n^2). Couple the sort to a uniform permutation
  using random order within ties. Conditional on W and the old
  data the unclamped in-range difference is uniform on the
  appropriate shell after that permutation. Use a fresh uniform
  shell on out-of-range W in the ideal law. The common mask
  makes the first key uniform independently of the difference.
  Neither iid given the patterns nor iid across addresses follows.
* The supplied one-key side and public data suffice for every
  unused-copy change. The mixed test can receive the rest.
  Thus (77.4) uses no TV idealization. Prepare the permutation,
  mask and counts offline; row data, W and the options for every
  literal query bit remain priced. The additional logic costs
  O(log n) depth, hence no change in subpower overhead.

Next question: can a batch share reference values while the
single-target reduction can prepare all other programs? Simply
summing references and inserting complementary sums of masters in
each program would still call for the target master in companions.
The construction needs a different conditioning or schedule.
