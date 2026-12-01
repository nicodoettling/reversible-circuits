# R2 final report, version 1

2026-12-01 UTC. Target: counting-uniform fixed-length literal identity words
in the k=n−1 equal-weight nearest-neighbor triangular CNOT alphabet, on n
wires with rightmost-first action. This role produced a direct exact
column-lift reference, an arbitrary-base counting reduction, a shorter
sufficient length for the disjoint-switch sampler, and version-bound
nonauthor mathematical reviews of the coordinator's two long-regime proofs.

## Findings and decisions

| Claim | Status and scope | Evidence | Review / action |
|---|---|---|---|
| EX1 exact fixed-base lift formula, base tilt and decoder | proved, exact all n≥2 and admissible L, exponential global enumeration | extension-proof-v1.md, extension_v1.py, results-v1.json | R1 extension-referee-v2.md and R3 04-repair-sparse-lift-audit.md concur; keep as reference |
| EX2 endpoint, gate totals and full gap-column span suffice to determine the base weight | refuted for that statistic, already at n=4 | bases (2,2,1,1) and (2,1,1,2), K=2, weights 11 and 9 | reproduced in R2-01 and both nonauthor reviews; reject shortcut |
| EX3 exact arbitrary closed-base weight oracle computes the number of exact covers by triples | proved polynomial-time counting reduction on explicitly listed systems | extension-proof-v1.md, check_reduction_v1.py, reduction-results-v1.json | R1 and R3 checked the coefficient and padding; promote at this scope only |
| F1 shorter strict threshold via an elementary hitting-time and moment bound | author proof, frozen supplemental version, subject to coordinator's fresh exact-version review | front-proof-v1.md, front_v1.py, front-results-v1.json | promote upon that review; preserve earlier canonical theorem separately |
| Uniform short/intermediate/all-length law from EX1 in polynomial time | unresolved | polynomial generation of the jointly tilted base and lift is still missing | avoid requiring a worst-case exact-weight oracle in a new direct approach |

In F1, let p≥1 be an integer accuracy request, H=k+p+6 and

    F(n,p) = (k−1)(k+40 k²) H.

For even L≥F(n,p), the strict sampler has TV≤2^{-p} and every output has
literal length L and endpoint identity. Empty, one-symbol, and length-two
controls run separately. A type-i slab has consecutive disjoint two-letter
switch opportunities. Testing a fixed dual vector right to left, the
potential three times the distance of its leftmost 1 from coordinate i+2,
plus its next bit, has mean drift at most −1/k until it reaches i+2.
Taking account of pair alignment and failed attempts gives expected
detection by 20k² literal steps from every compatible suffix. H independent
fresh chunks of 40k² steps yield a conditional miss bound 2^{-H} for
that fixed dual. If D is total rank deficiency on a skeleton, its target
endpoint chance is at most 2^{1−n(n−1)/2+D}. The individual slabs give
E[2^D]≤exp((2^k−2)2^{-H}); combined with the explicit return lower bound,
this yields ideal bad mass ≤2^{-p−3}. The strict fair-bit implementation
adds ≤2^{-p−2}. The exact proof and its induction, filtrations and constants
are in front-proof-v1.md, SHA-256
567c7b6100bff280f97c81a38c7cad0386f765da62eca27373a2eb3382d93daa.
“z” in F1b is the dimension of the ambient row-vector space. The number of
observed directions is random.

EX3 computes #covers through 2(k+1) calls to a closed-base extension oracle,
where the cover parameter is k after the specified forced-triple padding.
Dwell pairs create repeated gaps at selected last-column vectors. The
highest-degree mixed coefficient isolates one terminal insertion at the
all-elements column and one per chosen triple. A parity condition gives an
odd number of incidences at every element; exactly 3k incidences force
one at each. This also accounts for coincident vectors and labeled duplicate
triples. Neither EX3 nor the exponential number of reachable explicit
syndromes implies that efficient approximate sampling under the global law
is impossible.

## Exact and empirical checks

| Candidate | Claimed target | Identity / length | Components | Exact diagnostics | Verdict |
|---|---|---|---|---|---|
| Enumerated-base lift | global counting-uniform | yes on every admissible rank | global direct decoder, no orbit kernel | entire ranked output set, every nonzero prefix, all fixed-base counts, gate marginals, repeats, prefix entries and ranks | keep finite exact reference |
| Consecutive-pair F1 | global TV≤2^{-p} on F1 lengths | proved, seeded outputs and all-zero tape checked | global direct decoder | complete finite skeleton partition with pointwise deficit cap and factorization; all nonzero dual initial states in tested dimensions | promote pending current-version nonauthor audit |

R2-01 exactly compared n=1 through L=4; n=2,3,4 through L=8; n=5 through
L=6, including all odd and zero lengths. At n=4,L=6 the count is 111;
at n=5,L=6 it is 352. In three engineered full-rank skeletons on n=3,4,5,
the 4,32,512 possible endpoints each occurred exactly four times;
every fair orientation was inspected. The distant transvection formula
passed all 165 distance checks through ten wires. The counter and its check
use independent rightmost-first basis-vector action.

R2-02 used independent binary-character averaging of exact gap generating
functions, a direct cover enumerator, and the explicit base trajectories.
Six systems returned cover counts 0,1,2,10,0,280, including all 84 triples
on a nine-element set and an even-k instance requiring a forced triple.
The recorded queries take K≤4 and use up to 8916 base letters. Interpolation
is deterministic and uses exact integers.

R2-03 checked the local drift on every eligible binary tail and the exact
single-chunk no-detection probabilities on every nonzero tail at every row
for n=3,…,7. Full word enumeration gave E[2^D]=5/4 at n=3,L=6 and
544768/59049 at n=4,L=10 on small layouts. The second partition contains
16,384 skeletons and 5,623 identities among 59,049 words. Each skeleton's
every endpoint obeys the pointwise deficiency cap, even with no marks, and
its complete target fiber is flat when D=0. Seeded strict outputs at p=3
met their length and identity checks at n=3,4,5,6 with lengths 1782,
8712,25116,56280 respectively. The all-zero tape produced the certified
identity fallback. Seed diagnostics are empirical; the TV guarantee comes
from F1, and the checker records exact rational small-case moments.

## Version bindings and reproduction

Role sources, immutable checkpoints and reports are plan.md, halfway-v1.md,
extension-proof-v1.md, extension_v1.py, check_v1.py, check_reduction_v1.py,
front-proof-v1.md, front_v1.py, check_front_v1.py,
review-long-proof-v1.md, review-exact-proof-v1.md and this final-v1.md.
Raw outputs are results-v1.json, reduction-results-v1.json and
front-results-v1.json. Every file was published from an owned temporary
path by rename. All three raw outputs contain Python 3.14.4, standard
library only, source hashes and commit provenance. R2-01 and R2-03 record
all seeds. No worker Git mutation, installation, escalation or other CLI
session occurred.

- R2-01 results-v1.json SHA-256 0a242f938570a72d23b2b372254a5dbf0d15967a7871eff2218e24590f3f7f84.
- R2-02 reduction-results-v1.json SHA-256 1dd3e55fffc05fd4d26376febcfcf915bfa15ef537de54a4c60e76896e2d0f2f.
- R2-03 front-results-v1.json SHA-256 44b2868cd5f79b95a480429b6c500014daf042ded161bf121ed49cd745ccd791.
- review-long-proof-v1.md SHA-256 51589945a23888f9a96d6f06bc9ae7176d74c4f66ccd0bb348d94805618095a3 accepts coordinator long-proof-v1.md SHA-256 4a9667d47ff19c60f6a62712f79491d56fd76e3ba902a05d8af89e899237cafe.
- review-exact-proof-v1.md SHA-256 45bc55d1a6d0811fcc1c4ecfdac99f430552e0786d99451f7d75b7171dd20bbe accepts coordinator long-exact-v1.md SHA-256 05341df311cc1ddd1c470189a83e98451ce4f71e66d3a18a02a9538be17874f9 at exact expected-time and worst-case polynomial-space scope.

The actual three coordinator-reserved commands, run from the worktree, were

```sh
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 90 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/r2-triangular/check_v1.py --source-commit ce9ddd8843a50d89b562c7d3742af120f74247f4 --out experiments/20261201-triangular-cnot-bridges/r2-triangular/results-v1.json
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 90 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/r2-triangular/check_reduction_v1.py --source-commit ce9ddd8843a50d89b562c7d3742af120f74247f4 --out experiments/20261201-triangular-cnot-bridges/r2-triangular/reduction-results-v1.json
/usr/bin/python3 -B /home/nico/projects/harnesses/codex-research-harness-releases/v0.4.4/src/research_harness/bounded.py --run-file /home/nico/projects/research_projects/reversible_circuits/.campaigns/triangular-cnot-bridges-20261201/attempts/000001/run.json --timeout 90 --memory-gib 1 -- /usr/bin/python3 -B experiments/20261201-triangular-cnot-bridges/r2-triangular/check_front_v1.py --source-commit 01a0f5355e3582be049b8fe70a169fc6bbd449a6 --out experiments/20261201-triangular-cnot-bridges/r2-triangular/front-results-v1.json
```

All returned zero. To preserve the immutable originals, a separately
authorized reproduction needs a fresh output filename. F1 uses the
coordinator's triangular_dense_v1.py (b22a0f5a…cbf3) for its zero-based
public literal decoder. EX1's separate educational interface uses one-based
labels, matching the mathematical convention. No undecided overlapping-slab
or all-length theorem is included here.
