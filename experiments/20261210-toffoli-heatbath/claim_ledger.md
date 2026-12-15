# Coordinator claim ledger

All new results are author derivations with correlated internal analytic review,
not independent human/formal certification. Source status is separated from
unresolved local-mixing premises.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Uniform same-product block baths are reversible for literal NCT/Toffoli bridge law | proved | State-independent scan; exact conditional; nonempty fiber | proof.md §1 | Coordinator detailed-balance derivation | Keep |
| Constant windows are computable in polynomial time | proved | Fixed r; explicit alphabet; exact truth tables | proof.md §1 | Direct enumeration bound and active-wire bound | Keep; not a mixing result |
| Toffoli and NCT Cayley diameter is O(nN) | proved, external dependency | n>=4; no ancilla; actual generated group | Shende et al., Theorems 22 and 33; proof.md §2 | Coordinator inspected primary statements and convention translation | Use with source named |
| Endpoint smoothing at B=O(N^3 n^6) | proved from source input | Diameter bound; uniform involution gates; odd relator | proof.md §3 | Fast worker independently reconstructed spectral inequalities; coordinator checked constants and relators | Keep |
| Adjacent-chunk heat bath mixes in O(q log(q/delta)) completed updates | proved from source input | Chunk lengths >=B; exact conditional oracle; m>=2B | proof.md §4; roles/fast/report.md | Coordinator reconstructed coupling from existing growing-window proof | Keep as ideal-update result |
| Efficient implementation of these large block draws | unresolved | Time polynomial in N and block length | proof.md §4 | Rejection and group-DP costs identified | Do not claim efficient sampler |
| Long constant-window mixing reduces to all-endpoint gaps on [2B,3B-1] | conditional | gamma_* inverse polynomial, still unproved | proof.md §5 | Coordinator normalization and window-overlap comparison | Keep as precise next lemma |
| Existing dense transposition proof transfers by gate substitution | refuted | Ordinary Toffoli/NCT alphabet | Cubic Hurwitz conjugate, proof.md §6 | check.py/results.json | Require replacement proof mechanism |
| Transposition rare-cap slow theorem directly applies to ordinary Toffoli words | unresolved; direct derivation invalid | Literal Toffoli target | N/8 matching expansion; proof.md §6 | Exact cycle-type checks and analytic boundary audit | Do not claim slow band |
| All odd identity lengths are impossible for Toffoli/NCT | refuted | n>=4 | Odd relators of lengths 5 and 9 | Rightmost-first exhaustive truth tables, several n | Correct boundary statements |
| Efficient mutual gate simulation preserves constant-window mixing | refuted | Compare all transpositions with cube-edge alphabet | Frozen star family, proof.md §7 | Two analytic workers; coordinator minimal-factorization proof; all relevant star orders checked | Keep explicit counterexample |
| Cube-edge frozen family proves ordinary-Toffoli identity disconnection | refuted as an inference | Different alphabets/parity | proof.md §§6–7 | Gate-library audit | Preserve exact scope |
| Existing finite NCT frozen nonidentity pair proves asymptotic identity-chain failure | refuted as an inference | Existing finite pair and square repair | 20261204-local-hiding-test/roles/invariants/report.md | Coordinator read endpoint and repair scope | Retain adverse finding without extending it |
| Alternating order-six Toffoli pair yields singleton windows | refuted for supplied construction | Four distinct wires | abab=cdcd in role obstruction report | 72 exact checks in check.py | Retain negative finding |
| Compact overlap barrier rules out polynomial-in-N resources | refuted as an inference | Runtime/output may be exponential in n | proof.md §8; manuscript cryptographic_hiding.tex | Certificate-length audit | Distinguish resource parameter from gate count |

Convention discrepancy resolved: an analytic worker used the reverse coordinate
formula for ABC. The order-three identity is unaffected; the final proof and
checker use the corrected rightmost-first formula. No worker claimed completed
execution, and none is counted as independent computational replication.
