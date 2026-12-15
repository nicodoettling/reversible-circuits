# Claim ledger

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Repeated fixed gate has mean one-drop time <=9N^3/(b+1), N>=6 | proved | compatible common instructions; fixed gate | fixed-gate-proof.md; fixed_gate_proof report | exact class counts S3 through S8 | retain scoped theorem |
| Backward copying disagreement sum <=(N^2-N)/(2 alpha) | proved | deterministic edges; independent fair collapses/swaps | proof.md; switching_words report | exact finite energy identities S3 through S5 | use |
| Uniform arbitrary-word progress >=b^2/(512N^2) in N^2 gates | proved | nonexpansion; positive even b; no adaptive reference | proof.md; forest report | all even permutations S3 through S7, all compatible instructions; coordinator reconstruction | promote |
| All-input synchronization in C N^4 log N physical gates | proved | previous row; complete shared history; current-image phase count | proof.md; manuscript section | inherited phase argument rederived | promote |
| Dense mixing at every even m>=C N^4 log N | proved | inherited instruction encoding, smoothing, splices and form comparison | proof.md; manuscript section | one-square bijection/identity checks S3,m4; S4,m4,6; S3,m6; boundary cases | promote |
| A reset pair stays uniform after avoiding encounters | refuted | attempted shortcut for N^3 | switching_words report | uniform pair loses mass at current reference edge under reset | reject shortcut |
| Uniform arbitrary-word synchronization at N^3 log N | unresolved | needs stronger reset/excursion analysis | report.md | fixed schedules show no counterexample, not proof | do not promote |
| Sparse slow band improved | unresolved | needs new stationary escape bound | prior search report | no new sufficient argument | unchanged |

All additional reviews are correlated internal analytic checks. Exact finite results falsify local rules when wrong but do not replace the uniform proofs.
