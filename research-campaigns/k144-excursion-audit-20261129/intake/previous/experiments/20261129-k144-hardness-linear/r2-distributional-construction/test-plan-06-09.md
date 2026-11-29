# Small reserved test request for cards 06--09

Command: python3 experiments/20261129-k144-hardness-linear/r2-distributional-construction/check_signed_carry_v1.py

Deterministic. Request one core, 512 MiB, 60s, compact JSON stdout. The driver enumerates the full D=3,k=1 column ensemble, all LPN challenges and kernel shifts with rational weights, enumerates all 3^6 UT3 words for the synchronous pair DP, tests all masks for k=3,4,5 at s=15,16,31 against native gate evaluation, and checks the integer sensor coefficients through lambda=270. No full J, true long-word decision, large subgroup, random trial or external package. All rank separations are finite regressions. Code and proof remain independently auditable when the run budget is unavailable.
