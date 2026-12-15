# Claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Exact same-product heat bath preserves the uniform identity-word law | proved | Fixed literal alphabet, equal-length contiguous windows, state-independent window selection | proof.md section 1 | Symmetric conditional-fiber probabilities reconstructed by coordinator | Retain |
| O(log n) exact NCT windows are implementable in polynomial-in-N time | proved | N=2^n; explicit full permutation evaluation allowed | proof.md section 1 | D=Theta(n^3), brute-force cost O(k N D^k) | Separate update cost from mixing |
| Every proper directed CNOT path has a singleton equal-length NCT fiber | proved | Positive ordinary NCT; distinct path wires; full permutation equality | proof.md section 2 | Two separate correlated analytic reviews; complete fiber checks through k=5 for n=6 | Promote scoped result |
| Common-control ordinary Toffoli paths have the same rigidity | proved | A distinct control z, never initialized; replacements may use full NCT | proof.md section 2 | Separate analytic audits; full fibers checked through k=3 at n=5,7 | Promote scoped result |
| Frozen pure-Toffoli identity words exist with m_0<(n-1)^2 N and windows b<=n-2 | proved | n>=3; relevant nonempty window range; contiguous fixed-length changes | proof.md section 3 | Order bound independently reconstructed; exact orders on d=2..12 | Promote |
| Constant/O(log n) local heat baths mix from every start at all sufficiently large polynomial-in-N lengths | refuted | Same target/kernel; large n | Repetitions of frozen identities, proof.md section 3 | Distinct cyclic shifts; TV lower bound at every time | Reject this extension of the transposition fast regime |
| Reducibility holds at every individual length m | unresolved | No such assertion proved | proof.md sections 3,5 | Construction supplies multiples of a specified length | Do not claim |
| Two-/three-gate fibers preserve gate-type count parity at n=3,4,5 | empirical (exact finite fact) | Tested wire counts, full positive NCT | check.py; results.json | Exhaustive product fibers; four-gate equality checked | Do not extrapolate without proof |
| Four-gate baths connect every tested identity fiber at (n,m)=(3,5),(3,6),(4,5),(4,6) | empirical (exact finite fact) | These four finite instances | check.py; results.json | Exact outside-context fiber grouping | Retain positive finite finding; no asymptotic inference |
| Polynomial functional gate simulation automatically transfers local mixing | refuted as an inference | Uniform literal words and bounded physical windows are required | proof.md section 4; simulation report | Encoded-image and locality distinctions; actual frozen target states | Require a measure/kernel comparison |
| Changes at arbitrary positions or variable lengths also fail | unresolved | Different kernels | No proof here | Explicitly excluded by both analytic audits | Do not claim |

Review scope: analysts shared the task and later the proposed construction;
this is correlated internal review, not external independent certification.
Workers could not execute tools. All exact runs were performed by the
coordinator, with a second evaluator/fiber-count implementation for the
decisive frozen examples. No map status is silently upgraded by this ledger.
