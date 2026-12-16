# All-endpoint local mixing below quadratic length

Prior commit `c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b` had a clean working tree.
The [run](../../experiments/20261215-132054-lazy-bridge-mixing/report.md)
addressed the sufficient length for the existing pair and K345 kernels
under a one-hour ceiling. The [claim ledger](../../experiments/20261215-132054-lazy-bridge-mixing/claim-ledger.md)
binds the scoped verdicts. This is single-session author review with
reproducible checks. No independent referee or formal proof is claimed.

## Delta and review scope

- **HB-LAZY-CLOCK v1** is accepted-reviewed at proof-reviewed depth.
  Theorem 21.1 supplies polynomial mixing for every endpoint of feasible
  parity at m>=B N^2/log N, including even identity lengths. The full
  new section was checked from the weighted trace through the expected
  visits calculation. Lemmas 21.4–21.5 use a good output list for the
  random Hurwitz passage. The earlier square-root logarithm in the
  checkpoint only used the weaker stationary step.
- **O-PLACEMENT-SYNCHRONIZATION v1** is accepted-reviewed at proof-reviewed
  depth. Proposition 21.7 rules out shorter lengths for the specified
  combination of polynomial domination and constant placement interval.
  It does not bound physical mixing from below.
- **T-HEATBATH v7** keeps its rank. Retire the qualitative quadratic
  question. Prioritize external review of the constant uniform branch
  and splice density, sharper quantitative rates and shorter lengths.
  The all-endpoint N log N base estimate and the transition remain open.

Before this run the front page stopped at HB-DENSE-FOREST, while the
handoff, HB-DENSE-MIDDLE and manuscript already gave N^(7/2) log N.
Use the stronger comparator. Retain the better quantitative guarantee
of HB-DENSE-MIDDLE on its own length range. The earlier dense and sparse
statements, including fixed-fraction cap escape, keep their original
scope. No change to a sampler or physical kernel.

## Dependencies and affected records

HB-LAZY-CLOCK uses the unchanged endpoint estimate (CB.7) and the
all-endpoint connectivity lemma in conductance-proof. Both were read
and checked at their use sites, as was the conditional-variance transfer
in dense-mixing-proof. Neither the old DM.3 synchronization theorem nor
a conditional all-endpoint base estimate is a premise. The proof makes
no use of the archived Hurwitz classification. The manuscript now
includes the section and updated overview, main statement, quadratic
diagnostic scope and open questions. Both tracked PDFs were rebuilt.

The handoff, manuscript-status, refreshed-proof and staged-proof source
bytes matched their recorded hashes initially. The exact changes are
a leading dated handoff entry, two current status references and
removal of obsolete quadratic-open language. The earlier refreshed,
staged, forest and middle results and their dependents survive without
a change of mathematical premise. Historical claims and versioned
records retain their original scope. New evidence is limited to this
run and the cited proof interfaces.

## Exclusions

Nine evidence hashes were stale before this work. They remain pending
for manuscript-dense, expander, references, window-proof, quadratic-proof,
endpoint-buffer-proof, rare-cap-proof, revision-history-recovery and
revision-crypto-hiding. In quadratic-proof the present delta changes
only the heading and scope paragraphs. Its older unmatched changes have
not been accepted. The historical records affected by validation stay
the same. Initial discovery already reported 213 new and 30 changed
entries. The discovery baseline remains untouched, since this review
does not certify those other sources. New run artifacts remain visible
in check-freshness. No bulk inventory or proof refresh was performed.

## Checks

The four Python checks and exact commands are recorded in the
[manifest](../../experiments/20261215-132054-lazy-bridge-mixing/run_manifest.md).
All reruns reproduced the four JSON hashes. The 85-page manuscript
built without unresolved references or citations. The statement and
amplification pages were inspected. The skill validator passed after a
procedural note on testing erased holds and reverse coins. Both new map
IDs were retrieved. Rendering, the map unit suite, the comparison to
initial validation and whitespace checks are recorded alongside the
changed-file manifest.

## Source bindings

| Source | SHA256 |
| --- | --- |
| handoff | `1f1cbfaf2e16732f23a1283996440020e591aae2f9f6cf325cd16e78f4d4b213` |
| manuscript-status | `775b3fc79ee4d1c68651a1dda1278b982daa7396645f34debb261c956806bc5b` |
| conductance-proof | `011c0b40a926c50fe9f0ee4d2bc2005cd32c54ad9236798a87b432d48bb85984` |
| dense-mixing-proof | `fa60f854156fbc0ae4f2d06b26920006eb54b9a554b130055c7a0d62cf2f653b` |
| refreshed-proof | `9a319e9a47aa465dea91c243428a9df171834237112a83dcf09fd85021bd7e78` |
| staged-proof | `a444cd13c9a99354219e1e1c08a8e6a361794dcdc57aa9ae8f25619620afd72a` |
| clock-proof | `7098615d20e15b225cbe94d862291391f50e2eb68fc1a807f4261f39d5078589` |
| clock-report | `184ac8e374e864ace7dde720a32a5a870961c59af00c450e644e54f641222109` |
| clock-ledger | `53f2eb43f1238de9f5683a90483b1c73b5b53abeae0a321510cdc5add14306a0` |
| clock-manifest | `7697c12b8bfaf9d49e6d57c80b0851c8ace4e221e982e8c28d82f469bc8c3d07` |
| clock-supply-script | `26a2bc4cee9d769479d9209c28c6794ed5f49a4a68342d061b15656c879422d4` |
| clock-supply-data | `97a2c0dd66da8516c7351d34ab5b4832de0b2d3e0b09c3b6bce39d78477d2ca6` |
| clock-carry-script | `85af700362c77961f3664f31c090bcc466e7d478e62a7558a9b2e31456cbea47` |
| clock-carry-data | `93edf9b04f51a529190b7020a2536e99a3cfb61badaf4b09ddb3f20f3c54126b` |
| clock-clock-script | `8307e85e972e31875a385d7c9705c075ac27cfa84be978fcb35e121fd149df4e` |
| clock-clock-data | `87f23a60af036baf597c3cafcbf1aacebdb1180ee03f961d0807f92453a197bc` |
| clock-interpolation-script | `30aca42d1078caf05d037e532807222bf9b4178423bc54735271a42cbd79414f` |
| clock-interpolation-data | `db9ec96d25abd383420c52d38af4655eb531c45ffdc61f385fc910f90ff2cbea` |
