# Small audit of assumptions 4 and 6

Date: 2026-12-06. Baseline: `4542d14cde85e722e3a1073540fb0a460a1b50f0`.
Scope: the user's noisy shared-trajectory decision problem (4) and public
program/interleaved-fault any-witness search problem (6). The historical
mixing-only GOAL_SPEC does not describe this explicitly requested audit.

## Frozen targets

Products act rightmost first. Gates are NOT, CNOT and two-control Toffoli on
n wires; d=(n^3-n^2+2n)/2. A source is C reverse(C), with C uniform. Each
public program instruction is a holding step with probability 1/2, otherwise
chooses a nonwrapping window uniformly after choosing its length uniformly
from {2,3,4,5} restricted to the word length. It cyclically shifts the
lexicographic rank within the exact same-product fiber by a public b-bit
integer. These are invertible maps on gate lists, not hidden heat-bath coins.

4: R and observation descriptors are public. Compare independent noisy bits
from one hidden source with bits from fresh independent sources, under the
same R. Descriptor distributions and all one-bit marginals match. Check
repeated and unchanged-coordinate readouts analytically. Exact finite check:
n=2, m=4, T=32, b=64, seeds 4401,4402,4403, all 16 sources, single-gate
nonzero binary parity masks, late times 16..32. This is a minimal diagnostic,
not the growing-n candidate. Check eta=0,1/8,1/4,1/2 exactly.

6: n>=4, m=2n^2, T=m^2, b=n+ceil(log2 T)+ceil(log2 d^5)+40. Uniform
distinct slots (s,i), 0<=s<T-1, 0<=i<m, contain uniform gate replacements
AFTER instruction s. Thus faults are strictly between instructions. Output
(R,Y); any palindrome and at most t such faults replaying to Y is accepted.
The candidate budget is t=floor(m/16); the finite tests deliberately check
the easy one-fault boundary only, at n=4 with seeds 6401,6402,6403 and n=5
with seed 6501. Also check the no-fault inverse. The semantic filter uses
full 2^n permutations only as a finite diagnostic; it is not a wire-polynomial
algorithm. A separate generic enumeration proves fixed-t tractability.

## Deliverables and failure modes

Use the existing exact Encoder without changing sampler logic. Independently
check scalar circuit evaluation and forward replay of recovered witnesses.
Record exact commands, Python version, seeds, program hashes, planted and
recovered witnesses. No external Python dependencies. Stop after these small
checks; no failure to find an attack will be presented as security evidence.
Main obligations: correlation attack for 4, valid search relation and sampler
OWF reduction for 6, and separately justified primitive consequences.
The abandoned worker plan under roles/theory has no evidence or verdict;
this is a coordinator-only audit with no independent agent certification.
