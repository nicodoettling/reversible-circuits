# Post-freeze synthesis audit v1

2026-11-14, after 21:00:36. No new research claim or numerical job. This records a read-only review of existing r2 proof-v2.md and the timing of the late-written r1 triple lemma.

## R2 spectral-tail reduction

Exact reviewed artifact: `../r2-quantitative/proof-v2.md`, SHA256
`f86974aa18f6665ed9fb2ee6c0c4540b7450650d687906d12b75f0c1a4eedb3c`.
The complete file, including retained v1 material, was read. This is a correlated nonblind same-model synthesis check. I did not independently re-audit the entire imported F1 implementation; the warm-bound code correspondence remains a retained exact-version dependency already reviewed by r3. The following new v2 spectral steps were reconstructed directly.

For g0=f0-1, the slow orthogonal spectral projection onto [1-2/m²,1] retains all centered eigenvalue-one modes, including any arising from reducibility. The remaining eigenvalues are strictly below 1-2/m² and nonnegative. Orthogonality therefore gives

  ||K^T g0||² <= ||P_slow g0||² + (1-2/m²)^(2T)||g0||².

At T=d²m² and ||g0||²<2^(4d²), the second term is at most exp[-(4-4 ln2)d²]. The factor 2 in the exponent comes from squared spectral decay; no factor is missing. Cauchy-Schwarz yields S1. If the explicitly unproved ST-F1 hypothesis bounds slow squared mass by exp(-2d), the square-root subadditivity bound yields S2 exactly as written. The proof neither assumes a global gap nor discards disconnected modes. The interval boundary is unambiguous.

The three-state fixture was checked by hand. Its entries sum to one; eigenvalues on u=(1,-1,0) and v=(1,1,-2) are 1/2 and 99/100, since their Euclidean squared norms are 2 and 6. In the uniform L² norm the corresponding initial squared masses are 1/150 and 1/5000. At t=10, Bernoulli's inequality yields A>=1/6250, while B<10^-8, so B/A<1/16000<1/48 and the claimed terminal Rayleigh threshold failure follows. This is a finite failure fixture for necessity of the old terminal condition, not a proof of ST-F1 for GL.

The normalized centered indicator identity S3 is correct. Thus an exponentially small initial cut probability alone does not imply a small slow L² projection, because the stationary normalization may be much smaller. Moreover low-Rayleigh indicators are not automatically eigenvectors. These two limitations are essential and remain explicit.

Disposition: no defect found in the new v2 reduction or its stated limitations. Retain it as a sufficient conditional reduction with ST-F1 unresolved. No claim that the actual initial slow mass is small was proved or inferred. The report's bounds for arbitrary m do not authorize a new sampler or altered schedule.

## Timing and scope of the optional triple lemma

The new C5–C6 claim was communicated to the coordinator before the 21:00:36 claim freeze, during its explicitly authorized narrow follow-up. The complete atomic file write of triple-connectivity-proof-v1.md completed at 21:00:40 UTC, four seconds after that deadline. SHA256:
`8c2f15a68e1a46006b544b4e86f104955fbabded7b504c1b5c6ff97455abd7cc`.

This timing discrepancy was reported immediately. The coordinator must decide whether to retain it as a late optional lemma; it must not be silently labeled timely. The proof is not needed for the hyperplane obstruction, the C1–C4 exposure theorem, or the r2 actual-start reduction. No further new theorem investigation was pursued after this file was written.
