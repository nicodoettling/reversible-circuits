# Constant/logarithmic Toffoli heat-bath audit

**Verdict: reject the proposed worst-case fast-mixing extension; promote the
scoped frozen-state obstruction.** The user confirmed fixed length and
contiguous windows. For this model there are pure ordinary-Toffoli identity
circuits, of length polynomial in N=2^n, which are absorbing for every window
of at most n-2 gates. They remain absorbing when replacements may use the
full NOT/CNOT/Toffoli library. Thus constant and O(log n) windows have zero
global spectral gap along arbitrarily long polynomial-in-N length families.

The precise statement and self-contained proof are in [proof.md](proof.md).
The construction is a directed cycle of CNOTs, lifted by a common control to
ordinary Toffoli gates and repeated to its finite order. Every proper cyclic
window is a shortest directed path with a unique NCT factorization. The
order is less than 2 d 2^d on d data wires, giving pure-Toffoli identity
length less than (n-1)^2 N. Repeating the identity preserves the obstruction;
even lengths above any specified polynomial threshold are available.

For example, the six-gate Toffoli cycle on six data wires and one common
control has order 21. Its 126-gate identity word is frozen for windows of
size 2,3,4,5. The proof, not an extrapolation from small enumerations,
establishes this and the asymptotic theorem.

## Kernel and parameterization

Target: uniform fixed-length literal identity words over positive ordinary
NCT or pure ordinary Toffoli. Rightmost-first products; no initialized
ancillas. Half-lazy exact uniform same-product replacement, uniformly chosen
length in {2,...,min(b,m)} and uniformly chosen nonwrapping window. Arbitrary
subsets of these lengths, including {3,4,5}, have the same frozen states.
Runtime is measured in N and m; b=O(log n) enumeration is polynomial in N.
The theorem concerns worst-case convergence, not direct sampling or a
typical-start guarantee. It supplies infinitely many lengths, not every m.

| Candidate | Claimed target | Identity ok | Crosses Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Contiguous NCT heat bath, windows 2..b | Global fixed-length uniform identity words | Yes, exactly | Not the relevant invariant for NCT; singleton closed classes exist | Complete small fibers and frozen cycle fibers | reject as a global mixer for b=O(log n) |
| Same bath on pure ordinary Toffoli | Global fixed-length uniform Toffoli identities | Yes, exactly | Same qualification; pure-Toffoli words remain frozen under larger NCT alphabet | Controlled-cycle order/identity checks and full NCT short fibers | reject at the same scope |

## Exact checks

Starting repository commit:
`4e17869e6d1be3dcad2eec4a6f9e53e19f75491b`.
Python 3.12.3, standard library only. Deterministic exhaustive computations;
seed is null because there is no randomness. Script hashes and command
metadata are in the raw JSON. No burn-in, thinning or trajectory length
applies. No transposition sampler implementation was changed.

Commands:

```sh
python3 -B experiments/20261210-toffoli-local-moves/check.py
python3 -B experiments/20261210-toffoli-local-moves/frozen_check.py
```

The first script exhaustively enumerates identity words and the heat-bath
connectivity graph for these finite instances:

| Wires n | Length m | Identity words | Components b=2 | b=3 | b=4 | b=5 |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 5 | 240 | 48 | 4 | 1 | 1 |
| 3 | 6 | 13,092 | 247 | 1 | 1 | 1 |
| 4 | 5 | 1,440 | 288 | 11 | 1 | 1 |
| 4 | 6 | 182,500 | 1,789 | 1 | 1 | 1 |

It also exhaustively verifies gate-type parity in every two-/three-gate
product fiber at n=3,4,5, and checks a four-gate equality escaping that
parity. These are exact finite findings; no universal three-gate invariant
is claimed without a general proof. The connected small instances remain
in the record despite the negative asymptotic conclusion.

The second script independently evaluates circuits and counts block fibers:

- Cycle orders for 2..12 data wires are checked by permutation cycle lengths
  and separately by repeated matrix action on basis vectors.
- Whole identity words are directly evaluated on every input for data counts
  through seven, in both CNOT and controlled-Toffoli versions.
- For a six-wire CNOT cycle, every cyclic segment of length 2..5 has exactly
  one factorization over all 96 NCT gates. The length-five check counts all
  96^5 candidate words by exact meet-in-the-middle product counts.
- The four-wire CNOT cycle, five-wire controlled lift, and seven-wire
  controlled lift have singleton complete NCT fibers for every cyclic
  segment of length 2..3. The seven-wire length-four/five statement is proved
  analytically; those complete fibers were not enumerated directly.

All assertions passed. Raw outputs: [results.json](results.json) and
[frozen-results.json](frozen-results.json). The latter check took about one
second on the recorded environment; runtime is not an asymptotic claim.

## Audit and limits

Three analytic roles contributed: local algebra, obstructions, and gate-set
simulation. The algebra worker supplied the construction; two workers
separately reconstructed its proof. All reviews are correlated internal
reviews. Workers reported unavailable tools, so the coordinator transcribed
their final findings into role reports and executed all experiments. No
halfway files or independent executed runs are claimed.

The local commuting/square moves and positive finite connectivity checks
do not defeat the frozen family because its short windows are singleton
fibers. Polynomial simulation of gate functionality does not preserve the
uniform literal-word law or bounded-window move graph. This is the precise
reason the existing transposition dense-mixing theorem does not transfer
by gate compilation alone.

No external theorem is a dependency of the frozen-state proof. A targeted
look at Feng and Li, *A complete set of transformation rules for reversible
circuits*, [arXiv:2508.17273v2](https://arxiv.org/abs/2508.17273), did not supply
a contradictory fixed-length local-connectivity theorem: its generalized
gate rules allow length changes and unbounded rule sizes. No literature
novelty claim is made here.

No manuscript, HANDOFF, skill, or map files were changed. This experiment
is retained as a new scoped result pending any separate project-map
integration; map inventory baselines were not silently refreshed.

## File manifest

Files created in this experiment:

- plan.md
- check.py
- results.json
- frozen_check.py
- frozen-results.json
- proof.md
- report.md
- claim_ledger.md
- roles/algebra/report.md
- roles/obstruction/report.md
- roles/simulation/report.md

Pre-existing untracked directories experiments/20261210-obfuscation-options/
and experiments/20261210-toffoli-heatbath/ were left unchanged in this follow-up.
