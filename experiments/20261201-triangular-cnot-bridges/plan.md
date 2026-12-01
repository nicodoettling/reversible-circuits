# Star Control And Triangular CNOT Bridges

Prepared 1 December 2026 UTC; no research results yet. See the campaign MISSION.md.

Primary target: counting-uniform length-L identity words over equally weighted
g_i=CNOT_(i+1 to i), 1<=i<n, on n wires. Products act rightmost first. No idle,
macro, extra alphabet or ancilla. Desired strict bit time poly(n,L,log(1/epsilon)),
TV at most epsilon, and correct length/product on every tape. Exact expected-
polynomial variants are separately labeled. Check n=1,2 and L=0,1,2 explicitly.

Control: d controls plus target z, generators NOT_i and CNOT_(i to z), all
2d labels equally weighted. Derive and verify the provisional pair-count/central-
bit compression, group inverse and exact gate-level completion recurrence.

Roles: coordinator integration/conditioning; star primitive; triangular
recursion; blind reference and adversarial audit. Star work is nonterminal.
Record each candidate's target, feasibility, identity/length, completion counts,
cost, exact diagnostics and reject/keep/promote/inconclusive verdict.

Start exact checks at d=1,2,3 and n=2,3,4, tiny lengths. Name every tested state
space and prove enumeration/reference completeness. All computations are
coordinator-reserved bounded jobs with explicit feasible cost estimates.
Use independent literal and matrix arithmetic, exact rational distributions
when feasible, multiple fixed stochastic seeds, raw structured results and
exact command/commit/source/runtime metadata. Finite checks are not asymptotic
TV or complexity proofs. Star completion or endpoint mixing is not G4 completion.
