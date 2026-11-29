# Reproduction

All jobs were reserved serially under the v0.4.4 bounded helper and the sealed attempt-000001 run file. The exact argv as executed, time/address-space limits, parameters and raw output paths are in [jobs.json](jobs.json). The [inert receipt](evidence/smoke-001.json) precedes all mathematical work. Python 3.14.4 and its standard library sufficed. The first two checks read the archived native/algorithm sources. The prepared source checkpoint was 61efeb114225a615e69c1a68be23c5b598247088. The sealed proofs and all four verifiers are committed at a73d92c39fcc3a0e86c121fccb34272117577c1c.

| Job | Exhaustive or sampled scope | Result |
|---|---|---|
| J001 | Physical, B-deleted and B-to-I values of the 11- and 24-letter words; all active-coordinate linear basis columns at s=15,16,17,31,32; additional invalid encoding | All 30 linear-map comparisons passed. |
| J002 | All 512 binary 3×3 matrices, all 48 scalar/root pairs in F8, every active basis column at s=17,31 and five fixed-seed six-axis polygons | All 168 invertible binary matrices refactored; 6,912 faithful native column checks passed. The five larger matrix examples use seeds 11,47,211,601,1009. |
| J003 | All 32 oracle tables in CP-1, all 4^6 words of a three-bit joint group fixture, C₂ even-slot counterexample, and exhaustive two-try sentinel toy | Two-stage CP-1 probability 21/2000 exceeds 1/100. The odd-slot example has 184 equiprobable pairs of interiors and the even-slot change gives 1/2 against the false 1/4. Replacing all sentinels yields 11/16. |
| J004 | All 48 pure-B scalar/root pairs in F8, five fixed-seed polygons, and every one of 3^6 words over native labels 2,26,131 at s=15, m=6 | All 111 zero-state words matched the frozen cyclic count and literal unranking. The shielded word occurs at rank 52. The six-axis examples at s=17 use only the identity copy of the B factor. |
| J005 | Clean extraction of the proof commit from Git objects, sequential rerun of J001–004 | All four JSON files reproduced byte-for-byte. |

The reproduction command for J005 was

```sh
python3 /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/k144-excursion-audit-20261129/attempts/000001/run.json --timeout 90 --memory-gib 1 -- python3 -B experiments/20261129-k144-excursion-audit/coordinator/replay_checks.py a73d92c39fcc3a0e86c121fccb34272117577c1c experiments/20261129-k144-excursion-audit/coordinator/j005-clean-replay.json
```

The historical command is tied to that attempt's live containment lease. The archive is immutable. Reusing the algorithm in a separately authorized allocation requires that allocation's current paths. No complete full-J run is represented by these checks. [Replay receipt](../../experiments/20261129-k144-excursion-audit/coordinator/j005-clean-replay.json)
