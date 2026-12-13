# W2 immutable supplement • adaptive order

13 December 2026 UTC. [The primary handoff](report.md) remains unchanged. This responds to the coordinator's later challenge. [Bindings](order-bindings.sha256), SHA-256 60d6fa2a0813dba9b41a5b995fc26012aea1d7b5b50feec3311e0f7744b96786, list the primary handoff, this supplement's inputs, proofs, implementations, failures, cross-review and test data. Follow the [statement](freeze-f2q-order-01.md), [proof](proof-f2q-order-01.md), [parity refinement](order-parity-01.md) and [peak corollary](order-peak-01.md) in that order. The interim record is [08](checkpoint-08.md).

**Verdict.** Keep as an unconditional statistical comparison in the specified write-once model. On the unchanged signed rotations the uniform bridge target U at quadratic lengths needs at least \(n-o(n)\) peak bits with overwhelming probability, even when the sampler can choose each next slot adaptively. A stored-vector exact sampler uses \(n+O(\log(k+L))\) packed bits. An equivalent tradeoff charges the state plus all postcut bits received from past records if a helper is allowed. At shorter lengths \(L=rd\), \(r\ge2\), changing the write order allows \(o(n)\) worst-case statistical space precisely when \(r=o(n)\). This latter saving is realized by an exact deterministic column order with independent fresh coins and no readback. The F2Q and F2Q-S samplers remain legal at quadratic length, with the same separate conditions DLWE-B and DLWE-S for computational security. No extra hardness assumption or claim of faster computation.

For any fixed subset of t occupied slots and a fixed replacement of the others, write \(u=\lceil\min(t,L-t)/r\rceil\) and \(\Phi(u)=\tfrac12[(2/q_0)^u(1-2^{1-r})+2^{1-r}]\). Its U chance of returning after replacement is at most \(\Phi(u)\). The sign test gives the half factor. A split column costs \(1/q_0\) and a wholly past column with a varying relative sign costs \(2/q_0\). Constant-sign exceptions across columns can coincide. A convex bound needs only their individual probabilities. At a cut with exactly one untouched column use \(\Phi(d-1)\) instead, regardless of t. Every output permutation passes through such a cut. For fixed t the hidden past condition of one untouched column is included in averaging over continuation tapes, never conditioned on in U. One tape per small state yields at most \(2^b\) distinct terminal paths on b bits of unambiguously charged replies. One union of replacement events on complete words then gives
\[
 \Pr[|S_t|\le s,\ B_t\le b]\le(2^{s+1}-1)2^b\Phi(u)+2\delta.
\]
Use the stronger factor only when including the one-untouched-column condition on the left. Exact closure removes one TV term. Union over polynomial cut indices and budget splits gives the stated peak bound and \(\Omega(n)\) simultaneously at all middle-third cuts at quadratic length. Free feedback, timestamps, output inspection or common coins would change the model.

[W3's statement-only reconstruction](../w3/16-F2Q-order-statement-review.md) supports the original frozen statement and short-turn construction. It has related prior exposure. Its scope omits my subsequent parity refinement and stronger peak corollary. I do not claim independent exact-code certification from that review.

## Tests and retained failures

[Exact comparator](stream_f2q_order_v1.py) emits each indexed slot once and targets the whole literal bridge U, with pointwise identity. The routine uses two arrays of prefix parities and one running sum in \(O(r+\log(k+L))\) bits. It is a direct sampler with no Hurwitz transition. [J023 verifier](check_f2q_order_v3.py), [raw output](results-f2q-order-02.json), [ledger](../../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json). Python 3.14.4, standard library only, seeds 121391 and 121392 plus deterministic extremes. Both jobs ran at HEAD 51c77ea3582bed82492ca6880cd51af0549ef99b. J023 succeeded 21:20:53–55 UTC. Replays require fresh result names and coordinator reservation.

    /usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/attempts/000001/run.json --timeout 120 --memory-gib 2 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w2/check_f2q_order_v3.py results-f2q-order-02.json

[Draft driver v1](check_f2q_order_v1.py) was rejected before execution. Its deliberate error branch read a hidden past predicate. [Driver v2](check_f2q_order_v2.py) tied corruption only to a communicated stop flag and the private future choice. J022 ran 21:19:41–42 UTC under the same prefix above with driver check_f2q_order_v2.py and argument results-f2q-order-01.json. It failed computing a Python set union of dictionary keys instead of values, leaving no result. J023 used values, added the one-untouched-column comparison and explicit nonvacuity tests. The sampler and primary theorems did not change.

Each literal search checks all \((2q_0)^L\) words by direct rightmost-first affine evaluation at \(O(dL)\) basic operations per word. For each of \(2^L-2\) slot subsets, the driver counts both projections of every return and checks all positive replacement counts against the independent sign-mask formula. A replacement with no matching literal return has zero successes. This costs linear passes over the stored return table per subset plus at most \(2^{|J|}\) small masks for its complement J. The exact comparator covered the whole literal support exactly once per tape grid.

| \(d,r,q_0\) | Literal words | Returns and sampler tapes | Subsets | With one untouched column | Subsets attaining general parity bound |
|---|---:|---:|---:|---:|---:|
| 1,2,4 | 64 | 8 | 2 | 0 | 0 |
| 1,5,4 | 32,768 | 4,096 | 30 | 0 | 0 |
| 2,2,4 | 4,096 | 128 | 14 | 6 | 2 |
| 2,2,8 | 65,536 | 512 | 14 | 6 | 2 |
| 2,3,4 | 262,144 | 8,192 | 62 | 14 | 2 |
| 3,2,4 | 262,144 | 2,048 | 62 | 27 | 3 |

* Two full-past columns in the three-column fixture have joint constant-mask probability \(1/2\) versus the marginal product \(1/4\). CP-1 also recovered its \(21/2000>1/100\) cached-selection obstruction. Conditioning on the full signs before computing independent translation costs and using a chord after averaging avoids both mistakes.
* The adaptive test at \(d=2,r=3,q_0=4\) used 32,768 tape pairs for each of the exact and deliberately erroneous laws. A past-dependent orientation, private future question, repeated orientation query and private stop give six distinct terminal records of length at most two across all future tapes. Counting them globally by four is false. At \(b=1\) and empty state both programs had probability \(1/512\) of cheap continuation. Their respective TVs were zero and \(1/1024\), giving nonvacuous bounds \(5/8\) and \(5/8+2/1024\). The coarser estimates at \(b\ge2\) can be vacuous.
* Both seeds and both bit extremes passed k=2,3 quadratic lengths \(2304,104976\), the zero and one-turn boundaries, several short turns and odd \(L=1875\) at k=5. Six invalid lengths were rejected. Charged fair-bit totals were checked, including 9,167 and 524,555 respectively for the two quadratic families. Driver storage of words and histograms is separate from the streaming program. These are finite checks.

## Separate requested review

[Exact-version informed review of W3's C1 end-cut profile](review-c1-order-profile-01.md) supports \(m\log_2(n/m)+O(m)\) state plus subsequent help at either specified single cut \(m,L-m\) when \(p\le m=o(n)\). The proof includes a necessary clarification of coordinate notation. A refers to commuting translations, the u coordinates of L1, while v is its scalar center. This profile concerns single cuts with unrestricted workspace elsewhere and gives no sublinear statistical peak at quadratic length. I executed no additional C1 experiment for this review.

No requested task is pending. The coordinator retains control of integration, independent reviews and committed replay.
