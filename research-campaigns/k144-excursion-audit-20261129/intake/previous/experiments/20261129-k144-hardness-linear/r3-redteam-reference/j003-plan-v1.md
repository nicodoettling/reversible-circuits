# Independent finite job j003

Objective: independently test the exact cycle-walk stopping law, rooted/current Euler multiplicities and a concrete real phantom endpoint for R2. The code was written from the frozen statement-only R1.A and R2 cards following independent blind reports and before this worker's exposure to any current author implementation. No external code, network, dynamic dependencies or installed solver are needed.

**Script:** j003_reference.py, SHA-256 99549f9805f0435abc7f39b420eca1bb29cf7779702351a17183a93253f73558. **Deterministic**, no random seed. Python standard library, one process, ≤30s wall, 1 CPU, ≤256 MiB anticipated. The script writes only j003-raw-v1.pending then atomically publishes j003-raw-v1.json when all checks pass. Re-execution should direct the output to another unused name or a fresh verification directory. The coordinator owns reservations, command execution and outer capture.

Exact command from the worktree root:

    python3 -B experiments/20261129-k144-hardness-linear/r3-redteam-reference/j003_reference.py --output experiments/20261129-k144-hardness-linear/r3-redteam-reference/j003-raw-v1.json

**Tests.** Enumerate every permutation on n=1,…,7 and every standard marked initial segment with h=1,…,n, start x=0. Compare all exact delay and endpoint counts, including T=0 and T=n, to the blind stopped-uniform-permutation formula. Enumerate all literal words of length 0,2,4,6 on S₃ three transpositions, and lengths 0,…,5 on C₂ with two distinct identity tags and two distinct flip tags. Group by actual rooted integer currents and count all possible literal prefixes; verify the exact dummy-edge/arborescence residual count at every such prefix. The arborescence reference enumerates choices of distinct exits independently of a determinant implementation. For the actual 464-symbol word with ordered axes 0,1,2, build its rooted inverse support graph by least fold. Attach the five involutive squares from the blind test on axis 5. Verify a path to five fresh distinct vertices while its literal label word is universally the identity on three binary coordinates. The latter lifts bitwise to full constant-I shears for every s.

The output records every finite case parameter, raw delay distribution, counts of full bridges and currents, the maximum number of tours in one current, number of prefix equalities tested and the concrete phantom witness. Failures stop publication with an exception. These finite tests are supplementary to the written proofs and do not establish asymptotic security.
