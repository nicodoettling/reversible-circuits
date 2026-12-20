# Test of the public eight-gate assumption

Start 2026-12-18 at f6918c46e048339aa330fb67e978da69df5bcb6e.
The primary target is the joint law of public H and the full ordered output
word after the explicitly proposed Scr. Use all positive Toffolis, rightmost
first, any public P,Q with |P|+|Q|=k−8, k=n^4 even. H is uniform on the
eight-gate identity words. Compare PHQ and PH'Q, where H' is one uniform
nonwrapping four-window same-product draw from H. Scr appends k identical
T(0,1→2) letters then takes M³ attempted moves at M=2k. Hold with probability
1/2, else resample one of M−3 windows uniformly at fixed product, self included.
No wrap, thinning or burn-in. Uniform draws use rejection of excess random bits.
The cap in the note has TV cost at most 2M³ 2^(−k²).

Try to falsify hiding via first-letter, local membership and other public H
matches, exact-window alternatives and contexts with rigid ordered Toffoli
paths. Compare selected legal edges and more widely separated path-connected
starts as auxiliary diagnostics. Seek analytic bounds at the real scale.
Separate the actual duration at reduced dimension or reduced k from early
checkpoints on the specified scale. n=26 already requires over 7e17 attempts.
Short-time and finite results do not settle the premise. Use fixed disjoint
seed streams, fresh replication and a frozen test for any reported effect.
Record commands, seeds, compiler versions and machine-readable data in this
directory. Validate the full four-window kernel and eight-letter seed law
on small exhaustive cases. No transposition source logic is changed.

Failure risks include using uniform four-letter halves instead of weighting
by fiber size, distinguishing selected edges without a reduction to the public
game, sampling one unconditioned proposal, choosing tests on validation data,
and treating frozen unpadded words as frozen under Scr.

## Selected edges before running the targeted test

Use the controlled-swap braid ABA vs BAB and a four-letter commutator
that changes its middle wire. Both are legal equal-product edits. Embed in
two contexts, a gate repeated for all spare slots, or a full cycle path on
spare slots before the deterministic padding. Also test the commutator inside
an eight-letter identity. Test the final word for the parity of the number
of exact A gates in the braid, or the presence of either gate from the first
relay. Use fresh validation if any effect looks promising. Use n=k=26,
M=52, T=M³ initially. These dimensions test the broader game with variable
length, outside the suggested k=n⁴ scale.

## Replication decision

The exploratory relay in the cycle context produced 45 versus 7 hits out
of 256 per arm at the full cubic duration. Freeze this test before using
seeds 7601–7604. Test for either of the two literal first-relay gates in
the entire output, 512 fresh samples per arm per seed at n=k=26. Also
check k=40 with 64 samples per arm per seed as a length diagnostic. Keep
the eight reserved gates positions identical on the two starts.

## Length extrapolation check

Repeat only the frozen relaycycle test at n=26 and k=52, 128 trials per
arm for each seed 7701 through 7704. This doubles the length of the
primary reduced instance. The result is a sensitivity check, not a basis
for extrapolating to n^4. No fit or tuned threshold.
