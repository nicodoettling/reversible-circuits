# Final worker report, star control and sparse triangular sampler v1

**Verdict.** Promote the star orbit sampler and the sparse linear-length triangular construction to coordinator reconciliation. Both have exact expected-polynomial and strict approximate algorithms. The triangular claim covers even L<=(n-1)/16 and the stated elementary boundaries. Its cost may have a high polynomial degree. The full growing-n all-length problem remains unresolved. The separate long regime is reviewed in long-referee-v1.md.

| Candidate | Literal target | Identity and length | Across components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Star orbit DP plus labeled unrank | Uniform fixed-length star X/Y identity words | Every emitted word is feasible, including strict fallback | Direct unranking visits every literal bridge | Permutation-group count at every state/depth, all literal ranks, finite bit tapes | Promote |
| Triangular spatial runs, local DP and endpoint rejection | Uniform fixed-length upper nearest-neighbor CNOT identity words | Every admitted or fallback word is feasible | The proposal contains every bridge; endpoint acceptance has identical mass per bridge | Exact proposal/bridge sets, all proposal ranks, switching fixture | Promote in certified range |
| Parity-only global sampler | Uniform even count at each literal site | Can produce central or higher-order errors | Fails the identity test | Alternating neighboring symbols at length four | Reject as an identity sampler |

## Proof and implementation

star-v1.md proves A1–A5, including the affine group law, inverse, coordinate-permutation orbits, weighted completion recurrence and labeled rank bijection. The expected algorithm uses fewer than two root fair-bit blocks when H>1. A fixed cap k gives TV <=2^{-k} and a genuine repeated-X_1 fallback. For a promised terminating binary fraction use the position of its first 1 after the binary point; trailing input need not be inspected. All feasible d,L are covered, including the d=0 convention. The code is star_v1.py. The projective comparison to a nonabelian central correction requires no unproved external assumption.

sparse-v1.md proves S1–S5. The proposal imposes exact component identity on active runs of at most T total gates, parity constraints on every active run, and exact endpoint acceptance on its final word. Its global tables include binomial position choices for all interleavings. Reachable local matrix counts are polynomially bounded using two-neighbor projections and commutation of disjoint generators. A direct switching bound for a bad run in the actual proposal supplies acceptance >=1/2 for even L<=q/16, q=n-1. Thus the literal fair-rank trial accepts with probability >=1/4 at every fresh attempt. Three k capped trials and a genuine g_1^L fallback suffice for TV <=2^{-k}. The code is sparse_v1.py. The threshold is proved for every n meeting the inequalities, without an unspecified large-n onset.

## Finite evidence

STAR-01 and SPARSE-01 used the sealed current attempt and returned code 0 with confirmed completion. Captured raw provenance records Python 3.14.4, standard-library dependencies, source hashes and HEAD ce9ddd8843a50d89b562c7d3742af120f74247f4 (implementation was uncommitted at the run time). The specific code and proof hashes below bind the evidence regardless of later coordinator commits.

* **STAR-01.** At d=0,1,2,3 the permutation oracle generated exactly 1,8,32,128 distinct states by closure under the full literal alphabet. It compared all compressed entries at all these endpoints through lengths 4,8,6,5 respectively, enumerated all literal words at those depths, and compared every valid unranked word in literal lexicographic order. The d=2 counts at L=0,2,4,6 were 1,4,36,400; the d=3 counts at L=0,2,4 were 1,6,90. Exact position, repeated-pair, gate-total and midpoint rank/central correlations were recorded. On d=2,L=4 every two-block fair tape was tested, 4096 tapes over all 36 ranks, with fallback-inclusive TV exactly 1715/9216. Fixed seeds 13,37,101 supplemented these exhaustive checks. The permutation reference is exponential in d and literal enumeration costs (2d)^L.
* **SPARSE-01.** The 36 full cases include q=0,1,2,3,4,5, odd and empty inputs, and intentionally small local cutoffs. All literal lists through each stated (q,L) pair were evaluated independently on basis points. Every actual decoder root rank was visited. At q=5,L=6, the relaxation has 1205 proposal words for cutoff 0 or 2, 1025 at cutoff 4, and 833 at cutoff 6. Exactly 833 are bridges in every case. The largest literal universe is 5^6; full enumeration is exponential in length. A separate q=96,L=6 fixture placed four local gates on {1,2} in zero-based indexing, with one outside pair and a forced cutoff of 2. Four of six original fills were bridges. Every original switched to each of 6486 distinct eligible identity words using the 47 available isolated sites. This verifies the replacement accounting on this fixture. Seeds 11,23,97 tested the public sampler on the elementary cases, q=64,L=4 and q=96,L=6. The certified cutoffs on both these feasible examples equal L. The test deliberately shrank the cutoff separately to exercise nonidentity rejection. No large-n runtime benchmark is claimed.

## Exact reproduction

Use the active campaign's scheduler before mathematical execution. At the recorded root the two complete original commands were:

~~~sh
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 60 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/r1-star/check_star_v1.py --output experiments/20261201-triangular-cnot-bridges/r1-star/star-raw-v1.json
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 90 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/r1-star/check_sparse_v1.py --output experiments/20261201-triangular-cnot-bridges/r1-star/sparse-raw-v1.json
~~~

Both scripts protect an existing result path. For a rerun use a fresh output path under the authorized scope. The helper requires current live containment.

| Binding | SHA-256 |
|---|---|
| star-v1.md | 3dc9e7308eb7d133965ae8cfab5102c006b7ccee926ee359cfb8256db4a2c2b5 |
| star_v1.py | 296b514f59535bf2f54187e38e5160529807a93f4ad0f93cfb5e9dad06ded78d |
| check_star_v1.py | 81bcc675e2dec9367ba56f7cc4fd01745ece8bcf48326a9f98634e1637785825 |
| star-raw-v1.json | 90489ff3e4121594d09aeaeeed4ec8c138f07e333b14cf81b7f9fe9f5b532300 |
| sparse-v1.md | b69b77f25e1ca15874c0951d14a44fd1d99d5de5e70f4c42acfd1dca7dd425a0 |
| sparse_v1.py | 124140f0626d93ac23c92a01d72fee39206427bd11346ec928f9ef154c2c8fa7 |
| check_sparse_v1.py | 6c74a3a6704fae0b4bc6074c21f3a49c6bdee13581611fe0cd8f5e3ba6631786 |
| sparse-raw-v1.json | 3125e54c9221e4fba416c407a8188211f1e4e083ebe4e88306a3cd57afbdecdd |

The halfway-v1.md note retains the preliminary run-width-only idea. Its estimate becomes ineffective before linear L. The final sparse proof instead controls run letter mass and uses length-limited reachable matrices. The all-length bottleneck for this method is the absence of a polynomial lower bound on full identity acceptance when controls are more densely occupied. Exact enumeration or incomplete parity tables alone do not repair that gap. Nonauthor adjudication and campaign-wide acceptance belong to the coordinator. No shared governance or external state was edited by this worker.
