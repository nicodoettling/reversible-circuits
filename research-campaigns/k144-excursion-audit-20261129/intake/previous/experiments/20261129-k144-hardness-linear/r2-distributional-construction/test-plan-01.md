# Test plan 01

Run from the worktree root via the current sealed helper and the coordinator's live lease only:

    python3 -B experiments/20261129-k144-hardness-linear/r2-distributional-construction/checks_v1.py all

One CPU process, standard library and two frozen local K144 model/reference files. Request 1 GiB and 120 seconds. Persist stdout as a role or coordinator raw receipt without overwriting an earlier result. Capture source commit, interpreter, argv and helper outcome in the job ledger. The script uses random seeds 23619,23620,23621 for execution probes and deterministic exact comparisons elsewhere.

The all-mode checks B174's one-axis projection, W464's alternative bit, both actual point witnesses at s=15,16,31, and the expected integer matrix-tree weight for every anonymous current obtained from the complete actual length-four K144 reference at s=15. It also generates length-540 samples on three independent public test tapes, tests parity, evaluates four valid points per draw, and counts graph-level false same-root commutations when observed. Point checks are regressions; universal identity comes from the homomorphism proof. Zero observed false paths in these three seeds would be compatible with the proved inverse-polynomial lower bound. The test will expose code/proof errors or a failed time bound, and no stochastic conclusion depends on these seeds.
