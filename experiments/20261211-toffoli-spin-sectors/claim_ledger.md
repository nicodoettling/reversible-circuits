# Claim ledger: spin-conditioned local heat bath

| Claim | Status | Assumptions | Evidence/artifact | Independent check | Action |
|---|---|---|---|---|---|
| An identity word has a central +/- lift product | proved | Fixed gate lifts in a specified central double cover | proof.md section 1 | Definition of kernel of cover | Use as explicit spin definition |
| Squaring an identity word gives positive spin; cyclic rotations preserve spin | proved | Same fixed lifts used on each occurrence | proof.md section 2 | Direct central-group algebra, no numerical premise | Promote |
| Positive-spin sector has at least (n-1)! frozen words at M<2(n-1)^2 N | proved | n>=4; 2<=b<=n-2; ordinary Toffoli or NCT; literal labeled words; inherited path rigidity | proof.md section 3; prior frozen proof | Separate algebra/sector audits; finite underlying order r=21 already checked | Refute general sectorwise fast mixing |
| The same obstruction survives above every polynomial dense threshold | proved | Choose multiples of the constructed even length; worst-case starting state | proof.md section 3 | Repetition preserves every local window type and positive spin | No eventual all-length theorem |
| Two spin values classify the communicating components of this chain | refuted | Same target/kernel | At least factorially many positive-spin singleton components | Direct injectivity of ordered wire cycles | Do not equate sector with component |
| Negative-spin sector always has the same obstruction | unresolved | Depends on specified cover/lifts and length | No negative-spin frozen family supplied | Explicit limitation in proof.md | Do not claim |
| The original NCT heat bath preserves a particular spin convention | unresolved in general | Lift compatibility with every allowed relation | proof.md section 5; December 4 Schur branch | Separate from sector obstruction | Require precise invariant and compatibility theorem |
| Every same-product move missing one wire preserves Spin sign | refuted without qualifications | Full NCT includes n=4 | TT <-> CC, proof.md section 5 | Spin worker verified lift squares -1 versus +1 | Retain n=4 counterexample; do not extrapolate to pure Toffoli or all large n |
| Restriction to one actual communicating component converges to uniform | proved | Finite half-lazy symmetric kernel; component nonempty | Standard finite-state irreducibility/aperiodicity argument, proof.md section 4 | Does not give a quantitative bound | Leave polynomial gap unresolved |
| Fried's two-component theorem applies directly to Toffoli heat bath | refuted as an application | Its source uses a generating 3-cycle Nielsen class and Hurwitz action | Fried section 1.1.4 and Theorem 1.3, linked in proof.md | Source statement and factor-order distinction checked | Background only, not a dependency |

Dependency fingerprints at this audit:

- ../20261210-toffoli-local-moves/proof.md:
  c4d3f9ef7a2e12cd185875337c4d0688fbe8edd05c45f1448c996b1ca11b7a6e
- ../20261210-toffoli-local-moves/frozen-results.json:
  557592ce8eb88dae729a316e7b9f7e051b24ecae7913bd40364ab262c27bcdb2

The new proof is algebraic; no new sampler or spin-evaluation implementation
is claimed. Analytic reviews are correlated internal checks, not external
certification. Project-map records and accepted baselines are unchanged.
