# All fixed lengths with polylogarithmic work per move

Goal activated at 2026-12-16 22:48:30 UTC, starting local HEAD
08960f3f1381fe5248cd1397e5452f49a66a25e1 with the uncommitted Section 35
working tree. Hard stop 2026-12-17 01:48:30 UTC. No publication.

The target is uniform on the full fiber of ordered length m lists of
all transpositions on N explicit labels whose product is identity.
Rightmost factor acts first. Every even m including 0, N at least 2.
The walk may have auxiliary memory, with polynomial setup and storage,
worst-start polynomial mixing in N,m,log(1/error) and worst-case
polylogarithmic step work in N. Account for arbitrarily large m.
The Section 27 edit obstruction rules out universally bounded changes
of literal slots, so allow prepared buffer switches.

Investigate the gap between the sparse regime and long words by seeking
a polynomial construction for connected words, or a chain on their
representations. Test conditional product counts, support data, literal
code multiplicities, bias and timing, especially at near-minimal lengths.
Start with exhaustive S3 and S4 through length six plus empty, length two,
wrong parity and singleton cases. Extend only to named tests. Fixed random
seeds 71, 991 and 1543 if randomness is used. Record commands, raw outputs,
interpretation and outstanding obligations. No positive inference from finite
mixing alone.

Follow-up obligations following the candidate proof

- Generate marked diagrams directly in chronological order for all
  zero-sum nonzero increments on up to four sites with total positive
  increment at most four. Exhaust both directions, including empty
  lists, infeasible orders and removal in a cycle away from the root.
- Test both code directions including the unused quotient. Check active
  subset indexing, tiny exact codes, and large binary label counts.
- Cross-check counts by actual multiplication on one representative per
  cycle type through degree 14 and length 50. Recover connected counts by
  subtracting contributions from proper support components. Test the
  active-set formula, the genus-zero coefficient and invalid lengths.
- Test physical forward and backward local clock instructions on doubled
  edges. Exhaust small abstract clocks with the physical selector and
  check reachability, uniformity at observation time and rejected codes.
