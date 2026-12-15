# Coordinator claim ledger

Status: internally audited proof progress, with exact finite validation.
Independent checks below mean separate analytic roles or coordinator
reconstruction; they do not mean independent models, human certification,
or formal proof checking.

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
| --- | --- | --- | --- | --- | --- |
| Windows D+1 connect every fixed-length endpoint fiber | proved | Finite generating alphabet with I; Cayley diameter D | proof.md section 3; roles/diameter/report.md | Coordinator reconstruction; all endpoint words through m=7 on C5,C7 | Keep |
| General D+1 bound is sharp | proved | General finite groups, not specifically alternating groups | Cyclic example in proof.md | Exact C7,m7: b3 disconnected, b4 connected | Keep scoped |
| Kassabov provides bounded alphabet and uniform endpoint expansion | proved literature input | Abstract A_N or S_N generators; symmetrization and I allowed | Primary source math/0505624v1, Theorems 2,3 | Worker and coordinator inspected source statements | Use only diameter consequence |
| Matching short-relation tables preserve an auxiliary group label | proved | Fixed alphabet size and window bound; matched symbols | proof.md section 4 | Independent abstract-presentation route; exact C5/C7 tables | Keep |
| Every fixed number of Kassabov components has vanishing mass at m=N^4 | proved | Bounded symmetric alphabet with I, diameter O(N log N), fixed b, A_N or S_N | proof.md section 4; roles/kassabov/report.md | Coordinator derived finite-product route; diameter role separately checked spectral/Schreier lemmas | Reject constant-window giant repair in this regime |
| The same obstruction settles m=Theta(N) or b=O(log n) | unresolved | Would need quantitative type/label control at those scales | Limits stated beside theorem | Constants cannot be made uniform for growing b by current proof | Do not infer |
| Full A3 explicit rigid examples occupy negligible mass | proved | The selected prior component family; admissible even m; fixed b | proof.md section 5 | Inverse-palindrome lower count; inherited component size | Keep; do not generalize to all traps |
| A giant A3 component exists within each Spin sector | unresolved | Uniform sector law at a specified length | No proof | Rare selected traps neither prove nor refute | Retain as a precise question |
| B_N=T_N T_N has connected pair heat bath at every m | proved | Distinct B_N permutations as primitives; identity endpoint | proof.md section 2; roles/mass/report.md | Elementary label-elimination proof reconstructed; complete B5,m4 graph has 28416 states, one component | Keep positive model |
| Uniform transposition mixing transfers automatically to uniform B_N words | refuted as an inference | Lift map has unequal fibers | c(I)=binom(N,2), c(3-cycle)=3, c(double)=2 | Exact B5 multiplicity histogram in results.json | Require new comparison |
| B_N is a bounded-wire/constant-Toffoli-cost alphabet | refuted | N=2^n, standard three-wire elementary gates | Nonidentity support<=4 forces touched wires>=n-1 | Coordinator support-replication lower bound | State macro cost |
| B_N admits O(n^2) NCT synthesis | proved using inherited input | n>=4; no initialized ancilla; borrowed wire restored | proof.md section 2, previous borrowed-wire recursion | Coordinator checked source and affine-plane/commutator argument | Keep dependency explicit |
| Any of these connectivity proofs gives polynomial bridge mixing | unresolved | Would require congestion/gap bounds and implementation | No such estimates proved | Canonical hub and weighted projection issues recorded | Do not claim |

Decision: **revise-local-chain**. A constant-size Kassabov alphabet is not a
constant-window cure in all polynomial-N regimes. The B_N primitive model
has a positive theorem; growing windows give a general no-growth theorem.
Both changes have explicit costs. The original bounded-wire giant-component
question remains unresolved.
