# Final worker supplement, accuracy-independent length threshold

**Verdict.** Promote P1–P3 for nonauthor review. Given the certified dense one-block literal repair at width n and its length B(n,1), every even L >= [n(n-1)/2-1] B(n,1) admits the implemented strict sampler for *every* requested precision p>=1. The output always evaluates to identity, and TV to the uniform fixed-length bridge is at most 2^{-p} in polynomial bit time in n,L,p. A repairable-block word and an all-deficient-block word both receive ideal unnormalized mass k^{-L}/(2c) per successful trial, where k=n-1 and c=2^{1-n(n-1)/2}. Rare all-deficient blocks are handled with a subprobability sampler of mass 2b from each ordinary block, carrying its actual word forward when the amplified event occurs. The finite walk, ticket, round and fair-bit caps are all explicit in the proof. The one-layout speculation does not enter this theorem. No exact expected-polynomial output claim follows here from the infinite mathematical rejection event.

| Candidate | Target | Identity/length | Full support | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Two-mode multiple-block sampler | Global uniform identity words, n>=3, even L above the displayed threshold | Every returned word is valid, including every abort tape | The mathematical reference kernel has equal mass on every bridge. The executable has a TV coupling to it | All inputs and all bridges on two finite fixtures, including nonempty all-deficient fibers; exact walker fractions | Promote to nonauthor review |

## Frozen artifacts and bindings

| Artifact | SHA-256 |
|---|---|
| accuracy-independent-v1.md, full theorem and proof | ac97baceb6d574c61729591488073d3372b918d2ab009390ef5e73341fb53b3d |
| accuracy_independent_v1.py, strict executable | 7487be5afda733478639a2bf54aa43fa7dae99ae8ae65618943219e3c6e0b3c3 |
| check_accuracy_v1.py, finite reference | 78e9235ea11798db94d7dfb6f6c472cdb098fa3e9467e9e14751a9363d67cba4 |
| accuracy-raw-v1.json, complete measurements | 0a5881ad59539d753ca16910ea8123befada21837afffdd83a8c45bbca6a697e |
| ../coordinator/long-proof-v1.md, flat block and bad probability | 4a9667d47ff19c60f6a62712f79491d56fd76e3ba902a05d8af89e899237cafe |
| ../coordinator/triangular_dense_v1.py, block implementation | b22a0f5af90a8523bdab83fc92e3113e8dd21d8126a0c25d7a1143fbc0e0cbf3 |

ACCURACY-01 ran at HEAD 01a0f5355e3582be049b8fe70a169fc6bbd449a6 under Python 3.14.4 with the standard library, returned exit 0 in 0.83 s, and used a reserved 90 s wall cap and 1 GiB address-space cap. The exact original command was:

~~~sh
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 90 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/r1-star/check_accuracy_v1.py --output experiments/20261201-triangular-cnot-bridges/r1-star/accuracy-raw-v1.json
~~~

The checker requires an unused output path for a fresh reproduction. It used the full 128 literal seven-letter blocks on n=3, with exactly 16 bad blocks. At L=14 all 16,384 words were checked, yielding 4,032 good and 128 all-bad identity words. At L=16 all 65,536 words were checked, yielding 16,128 good and 384 all-bad identity words. Every resulting ideal trial weight was 4 relative to the common iid mass and mode normalization, including all-bad words and both possible terminal tails of length zero or two. The oracle enumerates 2^L words and executes the public repair once per input in these checks. Walker tables at b=0,1/64,1/8 verified exact path-change-of-measure and late-hit bounds through the named horizons. Explicit finite tapes exercised consecutive immediate walker hits carrying the actual block, no-hit rejection, exhausted tickets, exceeded fair-integer cap and outside fallback. The full public threshold n=3,L=672 returned correct identities for p=5 and seeds 11,23,97. These finite checks validate the implementation paths; the TV guarantee comes from P1–P3.

The original star and sparse reports are in final-star-sparse-v1.md. Their implementation-space correction and v2 binding are in space-repair-v1.md. The column-lift peer review is extension-referee-v2.md. No worker Git writes or out-of-role edits occurred. The campaign coordinator owns the final adjudication.
