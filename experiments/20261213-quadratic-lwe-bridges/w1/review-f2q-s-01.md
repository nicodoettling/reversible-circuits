# F2Q-S v1 nonauthor audit

13 Dec 2026 UTC. W1, **keep** within the frozen statement. The source mapping, strict correctness, regenerative space use and one-word TV inequality are **proved** under the specified model at this review scope. Whole-word computational security is **conditional** on the exact finite DLWE-S assumption, which is **conjectured**. F2Q-S and F2Q use separate sources and no implication between the underlying assumptions.

The exact assignment is in [checkpoint-03](checkpoint-03.md). This is an informed audit by a correlated reviewer. I had read the mission, the pinned Dec 12 F2 and C1 work, the primary F2Q proof and code and the coordinator's C1R premise. I had suggested a related regenerative approach to the coordinator. My own c1_law_v1.py is imported by the coordinator module, but no C1 gate, schedule or coefficient arithmetic is used by F2Q-S. The [primary review](review-f2q-01.md) binds the unchanged F2Q base definitions, G,C,R and source parameters function. This supplementary review is static, including inspection of J006's finite diagnostic code and outputs. No additional J006 run by W1 is implied.

## SHA-256 bindings relative to the experiment root

~~~text
e44a98c9e4caa33eb643870017a853d5a8cfac51f5379b6ad58c0b9f5be7934a  w2/freeze-f2q-s-01.md
fecf01dfdd02a61445598508bb9cb215cf5b8177f8d9cf0221dc487e492fccb6  w2/proof-f2q-s-01.md
523975da9e507fb1e1f790767a8eaec22779139ba4380e8fc79cc63236ea5b2a  w2/stream_f2q_s_v1.py
95c79e2af65569de95b914ccde899a15c455287ab882b257e7ef4c3072625b88  w2/check_f2q_s_v1.py
372dae5eb747703219875b0811abe1702516769022c3f3e13bb63057d03f0323  w2/results-f2q-s-01.json
fc209116c9841f59f7ca66150fc7214e2cc70d3246ba2165fe8b6f2bd6ca8bea  coordinator/c1_replay_v1.py
fab331015d76450de81b342271f33a208d489fafad6dd2f0551d4577675a493f  coordinator/C1R-statement-v1.md
0f604774db6b0195a0fcb34b1ff31ef6d9008e6de326989150661e09b6586209  w1/c1_law_v1.py
dd7aaa1a03a3f89f04056a03103adfd5c76c6e214406a7ba0de8b3a685ec3f21  w2/stream_f2q_v1.py
~~~

## S1. Exact source computation

For positive k the identity \(f=k.\mathrm{bit\_length}()\) gives \(\lceil\log_2(k+1)\rceil\), and \((2h).\mathrm{bit\_length}()\) gives \(v_0=\lceil\log_2(2h+1)\rceil\). The error-coordinate count \(2f^2+1\le 4^f\) holds by induction since \(2(f+1)^2+1\le4(2f^2+1)\) for positive f. Thus \(b=4k,\ W=4f,\ D=bv_0+k,\ \ell=kW+D\) and
\[
 \Delta=bW-\ell=k(12f-4v_0-1)\ge k(4f-1)>0 .
\]
This source modulus \(2^W\) is distinct from the gate modulus \(q_0=2^w\). The implementation keeps the two widths separate.

Complementing the subtracted fair bits turns each h-fold difference into binomial \((2h,1/2)\) minus h. The product mass scaled by \(2^{2hb}\) gives positive integer atom lengths. The rank selected by the code is \(\lfloor z2^{2hb-D}\rfloor\) via integer shifts. Because the intervals have integer endpoints after scaling, flooring preserves the selected half-open interval. At each coordinate the jump over a candidate's complete suffixes costs its binomial multiplicity times \(2^{2h\cdot\mathrm{remaining}}\). Within the selected interval, dividing the nonnegative residual rank by that multiplicity and flooring maps exactly to the suffix enumeration with integer endpoints. This proves correctness by induction and covers ranks 0 and \(2^D-1\). The largest dyadic input need not pick the componentwise largest possible error when the last atom is too short. Only a valid bounded error is required.

Under independent uniform state input each product atom's probability error is less than or equal to one grid step by interval counting. Summing \( (2h+1)^b 2^{-D}\le2^{-k}\) suffices even without the factor one half for TV. This applies at an independent state. No assertion about real iterated states follows.

The seed requires \(bkW+\ell=O(k^2\log k)\) bits. The two binomial tables and rank arithmetic take \(O(h^2+D+hb)\) bits per cursor, absorbed since \(h=O(\log^2 k)\). There are b output coordinates per expansion and at most \(k(2^W-1)^2+h\) absolute unreduced dot-product magnitude per row. The row sign arithmetic uses the bit mask exactly as ordinary modular reduction does, including negative values. High bits first are retained in the concatenated next-state field and the lower \(\Delta\) bits enter the buffer. Fixed w-bit requests need at most \(w-1+\Delta\) buffered bits after topping up. No growing archive is retained. Exact integer arithmetic, even with repeated scans, uses strict polynomial bit time.

## S2. Two cursors and observable law

The two bits(seed) calls make separate mutable buffers and state variables over the same immutable matrix and initial state. On each call their next w-bit group is exactly the corresponding group of the single deterministic expansion. Only seed sampling and the \(L-1\) sign requests use the supplied external tape. Total external bits for \(r\ge2\) are therefore \(bkW+\ell+L-1\).

At the start of block \(a\in[0,r-1]\) the delayed cursor has consumed \(\max(0,a-1)n\) bits and the leading cursor has consumed \(an\) bits. The delayed cursor is skipped in the first block and the leading one in the last. For \(1\le a\le r-2\), the two positions differ by n bits immediately before or after a matched pair of requests. They can differ by \(n-w\) between the two requests for that coordinate. Buffering and a transition boundary cutting across a w-bit group do not affect the invariant. The last delayed request reaches bit \(B=(r-1)n\), exactly the leading cursor's final position, so each uses \(T=\lceil B/\Delta\rceil\) transitions. Each internal coordinate is added once and subtracted once with the preceding parity correction. The code sets the last sign to the running parity. This proves every-tape closure, including all-zero and maximal tapes, for every feasible tested duration. At zero or one turn no description is required and the branch passes the tape callable into the unused cursor positions without pulling unwanted bits.

Using two independent seeds could break cancellation even when both streams individually have the correct marginal. J006 gives an explicit k=2, L=32 example using the two extreme seeds, with first endpoint coordinate 1 modulo 8. In contrast, using the same single uniform B-bit string in both traversals realizes U exactly by the cumulative-vector bijection in C. Only \(2^{bkW+\ell}\) cumulative tuples can be produced from a real seed, and they are public functions of the word including its signs. The ideal has \(2^B\) equiprobable tuples, proving TV at least \(1-2^{bkW+\ell-B}\) with negligible deficit for growing k and \(r\ge2\). This is an event on words independent of any efficient membership test.

Two cursors and their shared retained seed, counters, all temporary state and sign buffers fit \(O(k^2\log k)\) throughout. The generator is genuinely redesigned for access to a paid seed. The \(\Omega(n)\) comparison for exact or statistically close one-way machines uses R at ordinary interior cuts and the same output law. The unchanged-code substitution argument remains separately conditional on tape indistinguishability. Free rewind of independent coins and readable past output are different models and can invalidate such a lower bound.

## S3. Hybrid and quantification

At \(k\ge4\), \(4k\le k^2\). Restricting a DLWE-S challenge to its first b rows preserves exactly the joint law of a fresh H and either independent uniform vector entries or a uniformly secret noisy product with the specified exact error law. This row reduction does not apply at \(k=2,3\), where only program correctness is claimed. No Gaussian approximation or worst-case theorem enters.

Use hybrids indexed by the number of initial transitions replaced by independent uniform \(bW\)-bit strings, in word order then time order. At the change the state and H are independent uniform given earlier visible payloads and H in the following precise sense. Conditional on H and earlier payloads, the incoming state remains uniform by the seed at the first transition and by independence of the split fields of the previous replaced block thereafter. H itself has the uniform marginal. It need not be unknown after conditioning on H. The fresh incoming rank therefore incurs TV at most \(2^{-k}\) when replaced by exact product noise at this one transition. Use the genuine challenge vector directly for the joint next state and payload. The remaining deterministic suffix uses that state and the same H. The null challenge produces exactly the next hybrid. Independent seeds for other words or fully replaced initial words can be generated within the simulator.

The simulator materializes the expansion once per word, including its truncation and the paired reuse of internal labels, then draws independent signs and emits every literal observation. Conditional on the selected slot there is no latent cache selection or hidden witness to reconstruct. Telescope signed differences over \(QT\) logical transitions. Padding to \(J=2^{\lceil\log_2(QT)\rceil}\) slots with zero on unused choices and charging the \(2^{-k}\) difference before postprocessing gives
\[
 \mathrm{Adv}_Q\le J\mathrm{Adv}_{\rm DLWE-S}+QT\,2^{-k}.
\]
The two physical traversals do not double the logical challenges. This is a uniform strict reduction for efficiently computable polynomially bounded \(r,Q\), with adaptive early stopping under such a count cap by postprocessing. All efficient label, sign, syntax, low-dimensional, boundary and multiword tests are included via full simulation. No stronger adaptive or advice assumption is needed for this statement.

## Test interpretation and boundaries

J006 in the [bounded ledger](../../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json) pins the command, reservation, base 4b5cb79bf83783255d84557a24dc89490fa559d1 and results. The code uses Python 3.14.4 standard library with deterministic ranks and seeds 121341,121342. Its exact grid controls give TV 0, 33/1024, 33/512 at the indicated small dimensions. They are quantile mechanics checks and only the stated production D implies the asymptotic precision bound. The toy k=1 trajectories enumerate every entering state for each of three fixed matrices and check several request widths. No four-row DLWE projection is inferred there. Paired payloads cover every literal word at the two listed toy instances. The intentionally inconsistent seed control fails closure. The independent absolute-interval decoder and dense bitstring simulation compare entire production streams at k=2,3,4, shorter zero-to-three turns at k=2, and odd \(L=1875\) at k=5, with consistent external bit costs. The two k=4 runs use \(L=1,048,576\) and 69,888 logical transitions. Dense arrays in this finite diagnostic are outside the space-bounded sampler.

The only cryptographic dependency is the exact source assumption at the stated dimensions and uniform classical interface. A change to this source, matrix sharing, transition direction, paired cursor behavior, tape access, output model or primary G,C,R evidence reopens the corresponding conclusions.
