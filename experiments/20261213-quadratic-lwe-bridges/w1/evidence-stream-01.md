# W1 checkpoint 05 and O1 evidence

13 Dec 2026 UTC 21:10. [Statement](freeze-stream-01.md), [proof](proof-stream-01.md) and [code](c1_stat_stream_v1.py) preserved. Author verdict **keep** the statistical control for C1, provisional pending the coordinator and nonauthor check. J016 was rejected. J018 passed. Both attempts used the same sampler and freeze. The 2p non-A capacity in the exploratory [checkpoint](checkpoint-03.md) became \(4p\) in the frozen algorithm before testing. This gives a simple threshold of \(3p\) free slots in the overflow bound, with the same asymptotic storage.

## Receipts

Run baseline 51c77ea3582bed82492ca6880cd51af0549ef99b. Coordinator launched both jobs under exclusive reservations. Python 3.14.4, standard library only. Seeds 1009 and 1019 and zero and maximal draws, for coverage only. Scheduled estimates were under 128 MiB, 2–20 seconds, \(4^5\) candidate tuples per full toy column, 256 grid points, \(12\cdot256\) direct data action checks, CRT sizes at most 160 bits, at most 73,458 output slots per production call. The [ledger](../../../research-campaigns/quadratic-lwe-bridges-20261213/jobs.json) contains the launch, trace and exact times. Commands below document this attempt only.

J016, exit 1 at 21:05:01 UTC, no result. See the [retained minimal counterexample](checkpoint-04.md) to the old test budget. The driver omitted one forced rank request and miscounted equal-width requests. The v2 test checks every requested width on that tape and counts both kinds at t=1.

~~~
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/attempts/000001/run.json --timeout 120 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w1/check_stat_stream_v1.py results-stream-01.json
~~~

J018, exit 0 at 21:06:10–11 UTC, [raw results](results-stream-02.json).

~~~
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/quadratic-lwe-bridges-20261213/attempts/000001/run.json --timeout 120 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w1/check_stat_stream_v2.py results-stream-02.json
~~~

| File | SHA-256 |
|---|---|
| freeze-stream-01.md | aa56b8a310006b42b7a8f649ae8093367145ff53110f3213eb3d66d7815a8763 |
| proof-stream-01.md | 5f756271a83ad1369f02755c0d202dd1ce7212ecb5888d32feea518551dbdd15 |
| c1_law_v1.py | 0f604774db6b0195a0fcb34b1ff31ef6d9008e6de326989150661e09b6586209 |
| c1_stat_stream_v1.py | 10fadec65bd45e9c86ef636f39a918880e7014ea0ebed1ce0121c27b8c6ac349 |
| check_stat_stream_v1.py | 101a4ef7a4b0b1ec4b2320eb4cfe124a92721fe6951291665fc7d39766162a62 |
| check_stat_stream_v2.py | 6a3724da9b0c102d14b936fbc0135402c667268c7d4a667713a80bace21a381a |
| results-stream-02.json | 0c20973b5689320eb220f6181a68f03c5892a23765989a0988c823d779e9c576 |

## Scope of J018

- At k=a=1, q=2, all seven J residues and \(2^3\) free coefficient choices yielded the 56 distinct one-turn identity words counted in J002. Both extreme forced ranks gave the same word for each choice. All 112 cases requested widths \(15,1,1,15,1\). This checks support, not exact uniformity of reduced digits. At production k=1 all lengths from 0 through 14 accepted exactly the multiples of seven.
- At k=2, a=1, q=4, p=9, a five-row summary has two columns with five unrecorded A positions each. Direct enumeration gives 136 solutions at residue 6, 155 at residue 7. The summary therefore admits 21,080 solutions by the column product rule. For each column 54 suffix-sum counts at varying start depths match direct enumeration. Every feasible column tuple telescopes to the reciprocal of its count under the exact transitions computed from these sets. At a deliberately coarse 256-point grid the code matched all projected first indices from direct tuples. First-index TV was \(15/4352\) and \(29/7936\), respectively. A separate two-row summary leaves just the pair \((3,3)\) in column four after a recorded A class ends. Both signs of the still available class pass the local test.
- A separate numerical reconstruction on p=9 synthetic summaries with 2, 5, 17 and 33 rows compares all nine column target residues with direct full-integer convolution. Modulus products have 10, 23, 71 and 134 bits. This is a count-kernel test, including row counts beyond the sampler's t at this k.
- At the same toy p=9, a 7-row word has two rows printed before tail work. The prescribed prefix has nonzero center 1. Twelve controlled continuations cover success with a nontrivial summary, a missing class, and capacity overflow despite full coverage, at both extreme continuations and both seeds. Each 63-letter return fixes all 256 data points by a separately coded reverse literal action. It fixes zero and the nine standard basis clock probes by a separate clock action. Such probes suffice for the affine clock action. Both failure paths used no extra draws after the summary and had the expected first correction coefficients \((3,0,0,0,3,3,0,0,1)\). Each successful path used 440 extra bits, with 30 non-A coefficient draws followed by ten rank and coefficient pairs.
- At production k=1,2 the one-row, two-row and primary length tests with four tapes each gave 24 identities at the requested lengths under the complete algebraic endpoint check. Both extreme tapes used fallback at both primary lengths. Seed 1009 gave a normal path at both primary lengths. Seed 1019 used fallback at k=1 and a normal path at k=2. These examples exercise finite branches. They do not estimate the asymptotic loss. The harness stores output for verification, unlike the actual stream generator.

| Candidate | Claimed target | Identity on tapes | Hurwitz components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| O1 | negligible TV to global U for fixed positive quadratic bands | yes by proof, including late fallback | direct sampling, no orbit kernel | J018 above, J016 invalid test driver retained | keep |

## Prompt and next step

The O1 assignment and fallback suggestion are preserved in [checkpoint 03](checkpoint-03.md), the failure notice in [checkpoint 04](checkpoint-04.md). Latest coordinator message follows.

> J018 passed 21:06:10–11 UTC baseline 51c77ea3582bed82492ca6880cd51af0549ef99b. Same wrapper --timeout 120 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261213-quadratic-lwe-bridges/w1/check_stat_stream_v2.py results-stream-02.json. SHA 0c20973b5689320eb220f6181a68f03c5892a23765989a0988c823d779e9c576. Trailing blank line in test driver immaterial, keep frozen. Please finalize O1 and consolidate role verdict after optional audits.

Next consolidate the role verdict and hand the whole chain to the coordinator. Any change to the O1 proof or inputs reopens the corresponding decision. A separate matching-model lower bound must be checked before combining with O1.
