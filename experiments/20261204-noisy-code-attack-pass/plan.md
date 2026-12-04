# Dedicated attack pass on the noisy public NCT encoder

User requirement: test the proposed assumption carefully, spending at least
20 minutes on attack attempts if no break is found. Previous goal work made
progress through exact reductions and obstructions, but did not satisfy this
dedicated attack requirement. No earlier algebra-check time is counted here.

Target frozen from ALT-NCT-CODE: n wires, k=floor(n/4), exactly n^3 gates,
type uniform NOT/CNOT/Toffoli and uniform valid placement within type. Public
whole circuit U; real y=U(s,0) XOR e for uniform secret and iid Ber(1/16)
output errors; null y uniform. Fresh secrets/errors per challenge, same U.
The optional canonical NOT translation of y reveals exactly y. Efficiency
is polynomial in n, not 2^n. No hidden compilation or oracle restriction.

## Attack families

- Statistics/Fourier: output and inverse-coordinate biases, pair/triple
  parities, held-out selection of distinguishers; independent seeds and controls.
- Decoding: exact small-codebook/low-weight-error controls, larger generic
  attacks with explicit exponential costs; distinguish finite decoding from
  asymptotic refutation.
- Local search: search secret or error space using public forward/inverse
  circuit, test objective correlation and recovery; shallow/linear controls.
- Coordinator: analytic attacks, independent core validation, calibrated
  null tests and finite decoding corrections; audit all attack interfaces.

The pass starts with the UTC timestamp in run_manifest.json and remains
active for at least 1200 seconds of actual attack work, excluding preliminary
repository discovery. A proved general efficient break permits early stopping;
finite small-n exhaustive success does not count as that break. Log live jobs,
timestamps, exact commands, parameters, seeds, outputs and failure modes.

## Validation and controls

Core uses only Python 3.12 standard library; no scientific/solver packages are
installed. Scalar and bit-sliced evaluations must agree, and U^-1 U must be
identity. Noise uses four independent uniform bits ANDed for exact eta=1/16.
Tiny exhaustive decoders calibrate signal and codeword membership. Include
easy identity/shallow/noiseless controls and independent uniform null samples.
Choose tests on training data and evaluate on separate holdout data. Account
for multiple testing and finite-sample uncertainty. Save failures, including
missing solver dependencies, without calling untested attacks unsuccessful.

Three workers own roles/statistics, roles/decoding and roles/search, each with
checkpoint, report, scripts and raw output. Only coordinator changes shared
files. No commits/pushes, installs or manuscript theorem changes in this pass.
Final ledger: claim | status | assumptions | evidence | independent check |
action. Absence of a discovered attack is bounded negative evidence only.
