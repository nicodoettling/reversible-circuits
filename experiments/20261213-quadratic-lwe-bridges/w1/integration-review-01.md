# W1 final integration check, C1-small and F2Q-S

13 December 2026 UTC. Informed nonauthor consistency check, same-model lineage. I wrote the C1 law and earlier F2Q-S review. No new job or claim of external certification. Scope requested by the coordinator follows verbatim.

> Please perform a final independent consistency check of experiments/20261213-quadratic-lwe-bridges/report.md SHA 98f6f83f86b4a23e832ffb153fe4e584eae0c0182e3f6b6d92849d0914b09795 against C1-small and F2Q-S proof bytes at e7a9c43318303843fa3e1b43fda6845289d542a8, especially the whole-word assumption and length/space quantifiers. Please freeze concise review as a new w1/integration-review-01.md. No changes to existing releases and no jobs. Same original deadlines and containment. No further variants.

**Keep both conditional implications.** The [report](../report.md) matched the requested digest. At the specified commit the SHA-256 bindings are

~~~
3e82d082a1a872f472ad8522001ac3b2645458576491053e1b8776d4d682d0f9  coordinator/C1-small-proof-v1.md
04d72e202a5c7b4484fcd92fd23e806f64d0281a6b8f201fa3f0b26764cc278e  coordinator/C1R-proof-v1.md
cef370d6e7b135b0e158b0734eae688c62816a7cfce2ffeea2c4db963946f928  coordinator/batch-v1.md
fecf01dfdd02a61445598508bb9cb215cf5b8177f8d9cf0221dc487e492fccb6  w2/proof-f2q-s-01.md
d9c240785d616034b57f86e51ffe512c835e6fb6cca90c6522aa8da10d8f010c  w2/proof-f2q-01.md
0dbd5ff451d8ed5cf6fe715f52d0fba4a692d1410b0180779af5ca4463ee68bb  w2/order-peak-01.md
2924cb6810f4cea60d84473bb8353377e9ed668a63200abebca5314267d03663  research-campaigns/quadratic-lwe-bridges-20261213/dependencies.md
~~~

Both replay laws use only DLWE-S, one \(j^2\times j\) challenge with the report's uniform secret, modulus \(2^{4f_j}\) and \(f_j^2\) independent bit differences per error. Projection to \(4j\) rows requires \(j\ge4\). Smaller indices retain program correctness. Each logical transition is changed once. The quantile loss \(2^{-j}\) applies at a fresh incoming state in that hybrid. Prefix replacement supplies that freshness given previous payloads and the matrix. The simulator retains one expansion per word for all physical passes and reveals only complete ordered words and public parameters. No matrix or state persists across calls.

C1-small keeps the original k for gate parameters, full decoder widths and exact \(p\lceil n_C^2/p\rceil\). S1 computes this length in logarithmic workspace. Chunking the wide fields and all pivot types in S2 supports the stated peak bound with \(j=\lceil k^{1/D}\rceil\). Each fixed positive exponent uses a separately fixed D. S3 needs calibration over k even for efficient call schedules. The grid through \(j^D\) is polynomial at fixed D, and negligibility transfers because \(k\le j^D\). Public feasible lengths in a fixed positive quadratic band can be supplied separately.

F2Q-S has \(j=k,\ L_F=n_F^2,\ d=k^4\), \(r=L/d\), with distinct source and gate widths. Two cursors traverse the same \((r-1)n_F\) bits. Independent fresh sign draws with final parity add no cumulative-vector support, so the TV bound counts only the seed. Peak \(O(k^2\log k)\) includes seed and both cursors. The \(n-o(n)\) adaptive statistical comparison is a **peak** bound in the charged order model. Its proof uses \(r=\Theta(d w_0^2)\).

F2Q-S S3 directly covers efficient positive lengths and counts. For arbitrary polynomially bounded counts and eligible lengths the [dependency graph](../../../research-campaigns/quadratic-lwe-bridges-20261213/dependencies.md) signed item 4 correctly invokes batch Q. A uniform test on the full polynomial grid allows independent calibration against the efficient exact signed comparator. At grid point i the signed challenge bias becomes \(\Delta_i(\Delta_i+e_i)/J\) with \(|e_i|\le Q_iT_i2^{-k}\), giving the advertised negligibility after averaging. Capped stopping is postprocessing. No hidden advice about a length is needed.

**Wording corrections.** F can differ from U's schedule marginal. At \(r=1\) they coincide. Exact uniform potential residues define the ideal F calculation. Actual C1R potentials come from regenerated fields reduced modulo p, and even independent fair fields have the small stated reduction bias. J006 directly tests F2Q-S. J009 supports the shared signed law and resource checks. These distinctions leave the two requested implications intact.
