# Decomposable endpoints for local hiding

Start 2026-12-18 at f6918c46e048339aa330fb67e978da69df5bcb6e.
The target is the joint distribution of a public short identity and the
whole executable output of the cubic walk, with no history. Let n be even
at least 26, kappa = n^4, M = 2 kappa. Products act rightmost first.
All gates are positive ordinary Toffolis. Append kappa copies of a fixed
gate. Of M³ attempted updates each holds with probability 1/2, otherwise
resamples one of M−3 nonwrapping windows uniformly at the old product,
including the current block. The walk uses every wire.

Test a restriction to conjugates of one fixed Toffoli with the target bit
untouched by the conjugator. For the more structured challenge split a
public eight-gate identity across a central conjugation, then secretly
resample just one of its two four-gate halves at the same product. Check
the exact hybrid cost, the indexed decomposition, and the Boolean readout.
Try to falsify the reduction using nonmatching products, an unused update
side, an intermediate odd permutation and wrong Boolean output. Separate
the existence of decompositions from the security of an implementation.

Use deterministic Python integer and truth-table checks with no seeds or
Markov trajectories. Exhaust the small block pair game on three data wires,
test larger conjugators and all prefixes of a decomposition, and compare
two different Boolean evaluators on dirty states. The asymptotic iO result
must be conditional on the previous compiled path theorem and the new game.
No sampler or manuscript edits.

## Additional diagnostic declared before simulation

Test the split challenge at a reduced scale using the previously audited
exact sampler from 20261218-113701-public-identity-test. n=26, kappa=26,
M=52, T=M³. Use four mt19937_64 seeds 8201 through 8204. For each, use
256 trials per selected arm and 512 uniform H draws. Fix z=0, i=7, h=2.
Q is empty and P is a length-seven controlled path on data wires.
For U=ACAC, V=EDED as in the earlier finite challenge, compare diagonal
UU, mixed UV, and diagonal VV in the new conjugated format. As before,
accept on occurrence of A or C anywhere. In the actual uniform game
test whether a uniform member of the public H occurs anywhere, and
whether a uniform one of its letters matches its original slot.
Use paired differences via reversibility. No burn-in, thinning or fitted
classifier. These guarded endpoints do not imply security. The sample
length differs from the intended n^4. These trials test a new game, not
a change to the original sampler.
