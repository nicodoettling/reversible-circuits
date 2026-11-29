# Final synthesis consistency referee v1

Role r5-blind, NONBLIND. Reviewed report.md and claim-ledger.md in research-campaigns/f2-convergence-20261114 against the exact obstruction, worst-start, blind GL2, and actual-start spectral proofs previously reviewed by this role. Draft hashes and all Markdown-link existence checks are preserved in synthesis-audit-input-v1.json. No mathematical computation or new research was performed.

**Recommendation: accept the core synthesis after one terminology correction.** The report says “the normalized indicator coefficient is (mu_F1(A)-pi(A))^2/[pi(A)(1-pi(A))].” This quantity is the **squared** coefficient, i.e. |<g0,h_A>|^2. Insert “squared” before “normalized indicator coefficient.” The displayed value itself is correct, and the surrounding conclusion remains correct.

The headline correctly refutes the universal global-gap claim while leaving general d>=3 irreducibility and actual-F1 convergence unresolved. “Exponentially small” is supported as an upper bound along m=4d, not an exact asymptotic gap formula. The domain-size distinction d versus 2^d is explicit. The report does not transfer the result to another kernel, the historical S_N model, or actual-start computational security.

The concrete witnesses match the reviewed proofs and admitted regime: d=32,m=128 gives gap<1/8192<1/4096; d=128,m=512 gives T=2^32 and some deterministic start at TV>499/1000. The report correctly avoids efficient identification of that start and avoids identifying its conditional proof law with F1. The infinite m=4d sequence is admitted for every d>=3; no claim that d=2,m=8 is admitted is needed.

The positive GL2 theorem is correctly stated for every positive even m, with gap=1/m and irreducibility. The blind-report and fresh-referee links point to the appropriate separate artifacts, and the correlated-review limitation is explicit.

The actual-start spectral constants exactly match reviewed proof v2: initial centered squared norm<2^(4d^2), threshold eta=2/m^2, closed slow interval including additional centered eigenvalue-one modes, fast residual exp[-(4-4 ln2)d^2], and the ST-F1 sufficient error (1/2)exp(-d)+(1/2)exp[-(2-2 ln2)d^2]. ST-F1 is locally labeled unproved and is not inferred from rare hyperplane-cut mass. The claim ledger correctly labels the implication proved but its premise and actual-start convergence unresolved.

Source links for the principal reviewed proofs and this role's reviews are present and resolve. The connectivity reductions and optional triple supplement are expressly separate from the principal obstruction and spectral reduction; this role has not re-audited their mathematics during this consistency check. Their displayed scope does not assert the missing full square-extraction or fusion-localization lemma. The supplement's timing qualification is preserved rather than silently incorporated into the main theorem.

The draft's missing review-bindings-final-v1.json and FILES.md are known pending coordinator operational artifacts, not missing mathematical dependencies. Their completion and final snapshot/version binding remain coordinator delivery gates. Any later mathematical edit would require a new exact-version review; the requested single-word correction does not alter a mathematical statement.

No acceptance is recommended for ST-F1, general d>=3 irreducibility, or actual-start convergence. The synthesis appropriately presents a completed bounded deliverable while retaining the broader open objective.
