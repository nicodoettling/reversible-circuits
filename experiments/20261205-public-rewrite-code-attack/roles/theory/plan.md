# Public noisy local-rewrite code: theoretical attacks

Date: 2026-12-05. Worker role: theory. Starting commit is the parent run's commit.

Target: the exact frozen public program/noisy palindrome-code experiment in
`experiments/20261204-computational-local-mixing/report.md`, with distinct NCT
alphabet, rightmost-first multiplication, `m=2n^2`, `T=m^2`,
`t=floor(m/16)`, half-lazy uniformly chosen `{2,3,4,5}` nonwrapping windows,
and the specified public lexicographic fiber offsets. The clean conditional
target is uniform on the public image of all length-m palindromes.

Objective: find an asymptotic distinguisher or a rigorous nontrivial constraint
on the frozen parameters. Primary route is rarity of short identities that
change odd gate multiplicities at growing n. Secondary routes are semantic
tests on sparse inputs and efficient public inversion certificates.

Expected failure modes: global absence of additive invariants does not quantify
finite-time parity mixing; local windows sampled by the chain are correlated,
so iid-gate counting cannot be silently applied to them; all tests need the
full public law, not the averaged endpoint law. No computational evidence will
be presented as an asymptotic proof. No sampler changes are planned.

Deliverables: checkpoint, proof/report, and any reproducible finite checks with
fixed seeds and raw output. No shared files, manuscript, git commits or pushes.
