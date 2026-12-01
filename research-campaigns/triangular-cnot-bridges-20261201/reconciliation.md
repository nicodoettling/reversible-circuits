# Coordinator decision, 1 December 2026 UTC

**Request operator review of the long-regime early gate. Native G4, which asks for one sampler covering every feasible length, remains open.** For the original equally weighted literal nearest-neighbor triangular CNOT alphabet, every n≥3 and every even L≥1024 n⁶ admits exact counting-uniform sampling in polynomial expected bit time and polynomial worst-case workspace. At exactly these parameters, for every promised positive binary fraction ε<1, another algorithm emits a valid length-L identity on every tape and is within ε total variation in worst-case polynomial bit time and space in n,L,log(1/ε). The implementation uses tighter exact integer tests. [Integrated proof](../../experiments/20261201-triangular-cnot-bridges/coordinator/integrated-theorem-v1.md) · [Executable interface](../../experiments/20261201-triangular-cnot-bridges/bridge_sampler.py)

The star CNOT+NOT control is proved for every feasible length. The sparse triangular theorem gives both modes also on 16L≤n−1. The domain for the triangular group is the 2ⁿ wire states; n(n−1)/2 counts independent upper-triangular entries. [Research report](../../experiments/20261201-triangular-cnot-bridges/report.md) · [Claim ledger](../../experiments/20261201-triangular-cnot-bridges/claim-ledger.md)

## Why the early gate is met

| Frozen obligation | Recorded outcome |
| --- | --- |
| Substantial growing-dimensional primary theorem | I1 covers all even lengths above an explicit polynomial independent of precision. |
| Implemented literal algorithm with bounded resources | Four coordinate-count classes suffice in the star family. In the triangular family disjoint switches solve endpoint rows, bounded bad-block sampling gives strict arbitrary precision, and a rare midpoint count gives exact expected time. |
| Closed load-bearing dependencies | MODEL → ORIENT → D1/F1 → P1/E1 → I1. Each plug-in accounts for deficient skeletons. MIDDLE remains open outside this graph. |
| Blind and nonauthor audits | The r3 blind inputs preceded the proposals. The integrated version received r3 and r2 exact-version reviews. All reviewers use the same model family. |
| Boundary and falsification | Empty and one-letter alphabets, odd and zero lengths, length two, non-dyadic ranks, CP-1, zero conditional mass, short/deficient fibers, ticket exhaustion and retry counters were checked. |
| Clean reproducibility | The coordinator recreated the source from Git objects and reran all 13 bound programs serially. All mathematical payloads matched. |

Both exact v1 retry loops grew a counter on arbitrary rejection streaks. The public dispatcher uses the guarded v2 files. Descendant reviews checked the correction, including thousands of rejected ranks and a separate endpoint rejection. EX2 and EX3 survive with their original scopes. A closed base can have 11 extensions where another base with the same proposed invariants has 9. An oracle that exactly counts extensions on all prescribed bases computes the number of exact covers by triples. Efficient global approximate sampling in the intermediate regime remains open. [Failure registry](failure-registry.md) · [Review bindings](review-bindings.json)

## Scientific and operational provenance

* Prepared base ce9ddd8843a50d89b562c7d3742af120f74247f4. First research checkpoint 01a0f5355e3582be049b8fe70a169fc6bbd449a6. Reproduced source commit e74ee4f0896417e37a3a421023bd0bfc32e665f8 on campaign/triangular-cnot-bridges-20261201, verified generation 4, manifest 76502d72d66c12262be2b1d9a394d03d52574047f4feeaa96777a078376a91b1.
* Root session 01a232ac-2dbd-76c2-88de-3f98170944eb, attempt 000001, coordinator plus exactly three worker contexts, Astra 6.2 with ultra effort and the default tier setting preserved. No worker descendants. Delivery uses the explicit early gate within the original four-hour cap.
* The smoke job and each mathematical reservation used the sealed bounded helper. COORD-03 used a 120-second / 1 GiB limit for serial reruns. The largest production trace used n=5,L=600000 and the largest complete binary-word population had 65536 members. The coordinator compared the deterministic fields on fresh processes, with only four identified top-level invocation/commit fields normalized. [Clean receipt](../../experiments/20261201-triangular-cnot-bridges/coordinator/clean-reproduction.json)
* Source and referee reports are version bound. Research and delivery files are local to the two authorized roots. [Full changed-file inventory](changes.md) · [Recovery record](RECOVERY.md)

Exact command executed for COORD-03:

~~~sh
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 120 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/coordinator/reproduce.py --commit e74ee4f0896417e37a3a421023bd0bfc32e665f8 --output experiments/20261201-triangular-cnot-bridges/coordinator/clean-reproduction.json
~~~

Receipt SHA-256 6d1621263d1e14269bd695099301d728aa593d1aa900b4e89699321dab949688. The historical sealed attempt is time-limited. The receipt is available for inspection without rearming it.

## Open frontier

A sufficient next lemma would sample the closed lower base z with its correct tilt C_z(L−|z|), together with a typical-base conditional lift with controlled error and polynomial cost. A direct algorithm may bypass individual base weights. The exact counting reduction only constrains a worst-case prescribed-base approach. The preliminary overlapping-interval variant and single-layout witness amplification have no accepted theorem in this packet. No new run has been scheduled.
