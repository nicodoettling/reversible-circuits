# R1 Exact Finite Regression Plan

## Objective And Scope

Independently audit the frozen T1-T8 in `input.md`. Target: uniform fixed-length
identity bridge U(m;e); Q has one common failure atom. Do not import any parent
experiment source. All new files stay in this role directory.

## Tests

- Rational group convolution and explicit word enumeration on cyclic groups,
  S3, and the transposition model on S4, including m=0,1,2,4,6 as applicable.
- Normal cosets, repeated/trivial symbols, infeasible prefixes, r=0,m, symmetric
  and nonsymmetric laws. Check T1, T2, norm inequalities/return identity in T3,
  cyclic windows/support lower bound in T4.
- Small rational conditional fiber laws: exact PF0, PF1, PU2 distances and T6.
- Exact small stochastic refresh kernels: Stat, Forget, HB and T7. Explicit
  non-measure-determining finite class with perfect Stat/Forget but nonuniform
  rows. Rare-fiber averaging example.
- Exact stationary finite kernels with dominated starts: T8's finite-time exit
  bound, invariant marginal, and stationary postprocessing countermodels.

## Reproducibility

HEAD: `733b2649eabe9a59af5a000a614245023680a704`.
Input SHA-256: `042e4784afbf07fd5259ae815e1b557d8cb571eaccf242117bdccb9052c59c4e`.
Command from repository root:

```sh
python3 experiments/20261113-computational-moves/reviews/20261114-audit/r1-blind/checks.py
```

The script records Python version, full command, and exact rational results in
`results.json`. Standard library only. Exhaustive deterministic checks use no
randomness; seed is not applicable. These checks refute finite errors but do
not substitute for general proofs. No sampler implementation is changed.

## Expected Failure Modes

Possible failure-prefix cancellation, inversion/coset mistakes, noncommutative
rotation errors, missing length-zero cases, mistaking finite-class perfection
for equality of measures, nonuniform state/security quantifiers, conditioning
on rare fibers, reusing factorizer coins, and inferring computational tests
from inefficient bottleneck witnesses. Any replacement claim remains distinct
from the unchanged frozen input and requires coordinator recheck.
