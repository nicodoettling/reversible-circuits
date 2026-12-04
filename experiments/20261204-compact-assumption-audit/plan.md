# Compact-circuit assumption audit

Date: 2026-12-04 (Europe/Berlin). Coordinator: /root.
User request: check both proposed full-description assumptions against the
new attack on Canetti et al.'s assumptions.

## Scope and target

Audit Mark Zhandry, *Distinguishing Split Random Reversible Circuits*,
ePrint 2026/3120, version mirrored 2026-12-02. Distinguish the paper's ideal
split-conditional distribution from an actual local rewrite process.

Our compact candidate uses the distinct NOT, CNOT and Toffoli instructions on
n >= 4 wires, each sampled uniformly. Let d be the alphabet size. For even
m=2h, sample an iid h-letter C and start from C C^{-1}. Products act rightmost
first. Run T updates: with probability 1/2 hold, otherwise choose a feasible
r in {2,3,4,5} uniformly, choose a nonwrapping length-r window uniformly, and
resample uniformly among the length-r blocks with the same product.
The target is uniform over all length-m literal identity words.

Two distinct conjectures were proposed: recovering ANY generator random tape
from its output is hard; and the output is computationally indistinguishable
from the uniform identity-word target. Neither is assumed during this audit.

## Tasks

- Paper role: verify exact statement, quantifiers, proof and scope of SCP attack.
- Inversion role: seek an actual polynomial preimage algorithm or identify
  missing prerequisites; distinguish original-seed recovery from any preimage.
- Bridge role: compare endpoint laws and test simple gate-list distinguishers.
- Coordinator: derive and check short-time endpoint-equality attack, exact
  completion counts, boundary cases, and synthesize a claim ledger.

## Small checks

Use deterministic exact integer dynamic programming for return counts in
small NCT groups and S_3/S_4 transposition benchmarks. Compute bridge midpoint
laws, cancellation probabilities, and the even-moment ratio bound. These
checks validate formulas; they do not prove asymptotic security or mixing.
No stochastic experiment or new sampler implementation is proposed.

Expected failure modes: conflating split sampling with global mixing;
calling a distinguisher an inverter; importing NCT+identity-gate hypotheses
into NCT without checking; declaring security after finite tests; claiming
an attack at every fixed polynomial length from an averaged-length theorem.

Artifacts: check.py, results.jsonl, report.md, claim_ledger.md, role checkpoints
and reports, source manifest. No manuscript changes are planned at this depth.
