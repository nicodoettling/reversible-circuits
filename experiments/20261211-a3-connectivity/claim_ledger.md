# Claim ledger: A_3(n) connectivity attempt

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| Proper-wire alternating subgroups have unique Spin sections | proved | At least four active wires; at least one spectator; standard Spin cover | proof.md section 2 | Even-copy cocycle cancellation; all 144 products of a small two-copy A4 section checked exactly | Use |
| Every <=3-wire gate has a compatible canonical lift | proved | n>=6; four-wire supersets and five-wire comparison unions | proof.md section 3 | Two analytic audits; three explicit four-wire choices agree at n=6 | Use; arbitrary lifts would not suffice |
| Every proper-wire identity relation has positive lift | proved | Canonical lifts; n>=6 | proof.md section 3 | Homomorphic section on union of supports | Use |
| All b-slot contiguous equal-product replacements preserve spin | proved | n>6b; b>=2 | proof.md section 3 | Count combined old/new support <=6b, including replacement wires | Use for the full heat bath |
| Double-transposition lifts square to -1 | proved | Standard Euclidean Spin cover | proof.md section 4 | Exact rational Clifford multiplication | Use |
| Negative identity witness has m_0=2F(n-3)<=9(n-3)^2/4 gates | proved | Three-wire Toffolis; one borrowed existing wire; n>=6 for canonical spin | proof.md section 4; check.py; results.json | Independent recursion audit; all inputs n=4,...,13,16; exact length checks q<=10000 | Use |
| Full fixed-length graph is connected for some absolute b at all n,m | refuted | Same target; n>6b and every m>=m_0 give counterexamples | proof.md main theorem | Explicit positive and negative words at the same length | Reject global connectivity target |
| Enlarging m eventually repairs global connectivity | refuted | Same n,b with n>6b; idles allowed | Negative word padded to every m>=m_0 | Lift of I is +1 | No dense-length repair at fixed b |
| The universal idle-creation lemma holds | refuted | Same canonical spin and window regime | proof.md section 5 | A shortest negative identity cannot contain or reach an idle | Retain failed route explicitly |
| A spin-changing replacement needs at least ceil(n/6) slots | proved necessary bound | n>=6; contiguous equal-length replacements | proof.md section 3 | Proper combined wire support preserves lift | No sufficiency claim |
| There are exactly two connected components / each spin sector is connected | unresolved | Full A_3(n); fixed length | No reduction theorem supplied | Binary invariant gives a lower bound only | Next mathematical target |
| The alphabet has no isolated words of length >=2 | proved, inherited | Full <=3-wire alphabet including I | ../20261211-connected-reversible-libraries/proof.md section 2 | Compatible with every new claim | Preserve |
| Polynomial mixing within a component or spin sector | unresolved | Separate quantitative problem | No gap estimate supplied | Connectivity would not imply it | No claim |

The analytic reviews are correlated internal checks, not external or formal
certification. No minority positive proof was discarded: the constructive
route yielded no full normalization theorem, and the explicit quadratic
witness superseded the weaker linear-in-N witness. Earlier frozen NCT
components are not asserted to remain frozen in this alphabet.
