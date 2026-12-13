# W1 checkpoint 02

13 Dec 2026 UTC, approximately 20:43. [L1](freeze-law-01.md) and [E1](freeze-exact-01.md) unchanged, provisional. Job J002 passed for c1_law_v1.py, c1_exact_v1.py, literal_v1.py, check_law_v1.py on base 4b5cb79bf83783255d84557a24dc89490fa559d1. [Bounded run manifest](../../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json) and [raw data](results-law-01.json) give exact bindings. Production k=1 and 2 have (n,L)=(32,1029) and (271,73458). Both seeds produce the fixed fallback in default strict mode for both k values. This is a material finite-size limitation. The longer cap of 40, deliberately valid digits, and the expected-time exact mode produced nonfallback returns on all these examples. No asymptotic conclusion from seed checks. The k=1 one-turn strict failure also differs from the original C1 implementation, which reused random coefficients at fallback. Our option discards them too.

Submitted additional check_two_v1.py to the coordinator. It proposes exact two-turn tests of every rotation-invariant schedule count at q=2,4, a three-turn restricted slice, and alignment, repeated offset, injection and rotation checks.

New consequence for negative controls. Set Z_t equal to the expected relative weight W/q^(tp−M) at t turns. Then 1≤Z_t≤q^M and Z_1=1. A fixed p-window return for r≥2 under U has probability p^(1−p) q^(−M) Z_(r−1)/Z_r. This is at least p^(1−p) q^(−2M), so the bound q^(−(r−1)ak) for all aligned blocks cannot be extrapolated to that single event at quadratic r. The probability of any p-window return is at most L p^(1−p), still negligible. Details to enter the full proof.

Proceeding to complete the proof and send for nonauthor review. No worker executions, commits, external dependencies or approvals.
