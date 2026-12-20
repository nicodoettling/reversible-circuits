# Four-gate hybrids

Start commit f6918c46e048339aa330fb67e978da69df5bcb6e on 2026-12-18.
The target law is the full executable word from a finite-time randomized
compiler, polynomial in the padded dimensions and security parameter.
No uniform bridge law or stationary approximation is presumed. Words act
rightmost first. The working alphabet is NCT plus idle. An edge replaces
at most four consecutive letters by the same number at the same product.
Dirty extra wires are included from the start. All-state correctness is
required.

Seek a path of polynomial peak size and at most 2^k times polynomial
length between canonical lifts of equivalent k-input Boolean circuits.
Derive a single-edge indistinguishability assumption with explicit loss.
Test whether decomposability of endpoint permutations suffices, and
identify any additional proof obligations. Review the cited PRP construction
for the exact dependency on obfuscation. Do not assume its conclusion.

Check the primitive truth tables, the formal commutator rotation proof,
short split and transport examples, pad handling, and actual small
Boolean lifts. Test invalid variants including the wrong bracket orientation,
unverified dirty inputs and a one-point Boolean difference. Computation
is deterministic, seed null. Python standard library, no Markov trajectories,
burn-in or thinning. No existing sampler changed.

    python3 -B experiments/20261218-110716-four-gate-hybrids/check.py > experiments/20261218-110716-four-gate-hybrids/results.jsonl

Log dimensions, versions, raw checks and hashes. Main failure risks are
assuming a semantic macro to be a legal short edge, uncontrolled duplication
in a recursive derivation, assuming a short chain of point swaps, and using
ordinary negligible error after exponentially many hybrids.

## Refinement before the checks

Use a stronger native model. Two ordinary selector wires replace the constants
in Boolean computation. Padding uses two- and five-letter pure Toffoli identity
words. To stay within four slots, test the bipartite graph of possible first
and last gates in five-letter identities. A connected graph permits replacing
an identity of length five through width-four moves alone. The random walk
to test now needs only width four over ordinary Toffolis. This is separate
from the older full NCT plus idle proposal.

## Additional test before recording results

Reduce the game to a public uniform eight-gate identity and a hidden random
four-gate update inside it. Check physical traces normalizing eight-letter
identities, moving an eight-letter buffer and embedding four-gate changes.
Use the exact n=3 transition graph to check the threshold-cut argument.
The main claim uses n at least 25. This smaller graph only checks the algebra.
