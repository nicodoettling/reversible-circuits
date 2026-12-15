# Toffoli heat-bath extension: bounded feasibility audit

Date: 2026-12-10 (Europe/Berlin).
Starting commit: `4e17869e6d1be3dcad2eec4a6f9e53e19f75491b`.
Environment: Python 3.12.3, standard library; deterministic checks, no random seed required.
Pre-existing untracked work: `experiments/20261210-obfuscation-options/`; preserve it.

## Objective and scope

Investigate the user's proposed extension of the transposition fast/slow
mixing frontier to Toffoli circuits when polynomial resources may depend
on `N=2^n` rather than only on the wire count `n`. This is a bounded
feasibility and proof-obligation audit, not a launch of the historical
multi-hour GOAL_SPEC campaign.

Default library: positive NOT, CNOT and two-control Toffoli (NCT), with
pure two-control Toffoli considered separately. No initialized ancillas;
equalities hold on every input. Products act rightmost first.
Target: uniform on literal ordered length-m gate words evaluating to identity.
Kernel: half-lazy exact uniform same-product contiguous block replacement;
uniform feasible block length and nonwrapping location. The project {3,4,5}
choice and the boundary-repaired {2,3,4,5} choice are distinguished.

## Named obligations

1. Establish which parts of stationarity and implementability transfer.
2. Audit conjugation closure and component-counting dependencies in the
   existing fast and slow proofs.
3. Check boundary cases, odd identity lengths, and the precise scope of
   existing frozen-word examples.
4. Separate an actual constant-window theorem from ideal growing-window
   mixing and from compiled macro-gate distributions.
5. Explain why the compact statistical-overlap obstruction does not rule
   out polynomial-in-N resources.

## Roles and evidence

- `roles/fast/`: fast proof and ideal growing-block route.
- `roles/obstructions/`: slow proof, connectivity, compact-overlap scope.
- `roles/exact/`: minimal exact identities and falsification certificates.
- Coordinator: review final reports, independently rerun decisive checks,
  write report and claim ledger. Workers edit only their own directories.

Expected failures: confusing N with n; treating an ordinary Toffoli as one
point transposition; transferring uniformity through a compiler; claiming
identity-fiber disconnection from a nonidentity frozen example; equating
endpoint mixing or ideal block updates with efficient local bridge mixing.

No shared sampler logic, manuscript, handoff, skill, or map acceptance is
changed by this audit. Newly derived claims remain explicitly scoped author
results, with external theorem dependencies named beside them.
