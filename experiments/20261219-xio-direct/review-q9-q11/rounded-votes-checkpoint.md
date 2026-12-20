# Rounded votes: midpoint

20 December 2026. [Q92](../rounded-offset.md) and [compact pad](
rounded-offset.md), [December B](../plan.md). Positive compilation
only, on the full (92.1) law. No issuer assumption.

**Calibration.** Set b=2 n^2. The two local words A x and
A x' - g U differ by less than g mod q. Their entire top-bit
tables agree except with probability <=2^(-d)+O(L/2^b).
The same holds for n^2-bit readings at cost O(L/2^(n^2)).
Use these *only in generation*. A deterministic fit, choice
of polarity and printing from that fit therefore costs just
one full candidate comparison plus this statistical charge.
This includes fitting separately in many blocks to a public
reference error table of a second independently generated key,
after arbitrary allowed address permutations. Direct single-bit
correlation need not be positive.

**Rare general draws.** For negligible gap one can select
an entire common bank by pilot successes and try many fresh
keys per real row under that bank. Only one proposal per row
is printed. In the switch change all trials of one row before
reindexing; mode-one scores use their own approximate labels,
and K for the winner becomes b0-x'_winner. No score generated
from the original key is carried through the raw comparison.

**Larger gap route.** For Q56 let each block vote carry its
own signed empirical sine correlation as weight. The expected
signal and second moment then agree up to rounding, both the
mean square of the *best* block fits. One extra independent-lift
layer needs O(1/energy) calls even for intermittent signals.
This leaves a comparison allowance proportional to the energy
before the counter recursion. A coarser cut at the leaf and a
finer cut at the root permit entering and leaving that recursion
directly on Q92. Next check full simulations and price. Neither
route so far constructs the required gain and comparison together.
