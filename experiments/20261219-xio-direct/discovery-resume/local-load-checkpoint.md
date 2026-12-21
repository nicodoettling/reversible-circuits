# Local-load checkpoint

21 December 2026 on 146675c with the experiment delta.
Unconditional [comparison B](../plan.md). Aim: use whole-image
directions as in [Q142](../frequency-transport.md) without
requiring one global normalized law on actual permutations.

The candidate is a weighted collection of partially active
short words. Both input and output degrees are bounded in
weight, not in number. Different pieces can overlap on both
sides. Price the square of the required inverse signal times
the **first** power of total weight. Ordinary normalization
of a large collection would square that total weight too.

Use independent activations at odds proportional to weight;
retain a reading when just one piece at the input is active.
The multiplier relating signed unconditional scores to these
new scores is then the same for every image of the input.
An output conflict only matters for the selected occurrence.
Realize all active pieces as a temporary permutation with
protected helper labels. Conjugate the expensive occurrence
test by this one permutation, not once per piece. Need to
drop helper-hitting trajectories *before* letting unselected
pieces participate, and derandomize the conflict charge.

Discovery target: solve the signed price on endpoints using
compiler-generated hypotheses, rather than enumerate all
gate strings of a given polynomial length. A hidden true
word is feasible with one piece but does not provide the
price oracle.

## Results

* [Local load](local-load.md) proves the B W^2 transfer
  for signed overlapping pieces, with both comparison
  charges in Z and the joint factor two in Z0 **before**
  fixing any activation. It retains the output cap.
  [Q158 audit](q158-audit.md) checks the subsequent
  average-only and square-root improvement in the
  coordinator's draft; no blocking issue found.
* [Endpoint search](endpoint-search.md) optimizes an
  adaptive signed permutation tree, then certifies
  lower bounds on attainable continuation prices by
  games. A true arbitrary-length witness gives slack
  at least 1/36 in every required nontrivial pricing
  round for W>=2. No hidden prefix is used online.
* [Interval search](interval-search.md) can start a
  replacement in the middle and grow at both ends.
  All previous longer-interval low prices must be
  consistent on a single lifted history. If the
  addition cap is reached the retained data certify
  the separation in that search, not impossibility.
* [Cap compression](cap-compression.md) replaces
  individual candidates by whole families optimized
  at the actual price. It includes a test over the
  full history relaxation, implicit-family extensions,
  an error budget at growth, and a check for spurious
  correlation of the selected member and the history.
  There is an exponential packing absorbed by one
  family even on genuine histories.

**First remaining gap:** show that affordable priceable
families can be found and propagated in polynomially
many operations for all promised endpoints, or exploit
the residual price and correlation certificates to
produce the full replacement directly. Unrestricted B
is open. The notes are proofs and algebraic boundary
checks only, without experiments.
