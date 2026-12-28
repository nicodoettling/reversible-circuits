# File inventory for the Assumption B run

All 149 added files are in this experiment directory. The [four-page guide](guide.pdf) is the entry point. The [report](report.md) records the claim statuses, assumptions and checks. No tracked files elsewhere changed.

## Plan, report, replay and shared layout

- [inventory.md](inventory.md)
- [plan.md](plan.md)
- [report.md](report.md)
- [reproduce.sh](reproduce.sh)

The notes share [preamble.tex](preamble.tex).

## Research notes

| Note | Read | Source |
|---|---|---|
| A static sufficient condition for Assumption B | [agreement.pdf](agreement.pdf) | [agreement.tex](agreement.tex) |
| A one-update lower bound within two powers of the clock | [analytic.pdf](analytic.pdf) | [analytic.tex](analytic.tex) |
| A source needs matching angles between local projections | [angles.pdf](angles.pdf) | [angles.tex](angles.tex) |
| A random waiting time in place of a program search | [average.pdf](average.pdf) | [average.tex](average.tex) |
| A sufficient identity for using a standard source | [balance.pdf](balance.pdf) | [balance.tex](balance.tex) |
| Why the proposed majority lower bound goes too far | [barrier.pdf](barrier.pdf) | [barrier.tex](barrier.tex) |
| An exact four-gate model from one independent assumption | [benchmark.pdf](benchmark.pdf) | [benchmark.tex](benchmark.tex) |
| One record, one local edit and a polynomial circuit | [bias.pdf](bias.pdf) | [bias.tex](bias.tex) |
| An exact DDH example made entirely of positive Toffolis | [blocks.pdf](blocks.pdf) | [blocks.tex](blocks.tex) |
| Agreement through one shared factor | [cell.pdf](cell.pdf) | [cell.tex](cell.tex) |
| A single maximal correlation assumption for B | [correlation.pdf](correlation.pdf) | [correlation.tex](correlation.tex) |
| A single circuit lower bound for Assumption B | [deterministic.pdf](deterministic.pdf) | [deterministic.tex](deterministic.tex) |
| Can a score vary without a detectable local drift? | [drift.pdf](drift.pdf) | [drift.tex](drift.tex) |
| One inequality with two proved special cases | [energy.pdf](energy.pdf) | [energy.tex](energy.tex) |
| Seven powers of the width suffice in the drift premise | [filter.pdf](filter.pdf) | [filter.tex](filter.tex) |
| Nine gates with two shared triples | [finite.pdf](finite.pdf) | [finite.tex](finite.tex) |
| One condition for the original Toffoli walk | [guide.pdf](guide.pdf) | [guide.tex](guide.tex) |
| One cut inequality for the original B | [layers.pdf](layers.pdf) | [layers.tex](layers.tex) |
| An exact common encoding of two neighboring updates | [lift.pdf](lift.pdf) | [lift.tex](lift.tex) |
| How many terminal words can one prediction cover? | [lists.pdf](lists.pdf) | [lists.tex](lists.tex) |
| A single circuit lower bound sufficient for B | [majority.pdf](majority.pdf) | [majority.tex](majority.tex) |
| Thirteen gates with three shared triples | [more.pdf](more.pdf) | [more.tex](more.tex) |
| An exact gap comparison on 6,786,541 words | [offsets.pdf](offsets.pdf) | [offsets.tex](offsets.tex) |
| Optimizing the two quantities in the drift conjecture | [optimization.pdf](optimization.pdf) | [optimization.tex](optimization.tex) |
| A quantitative result for the original wire records | [order.pdf](order.pdf) | [order.tex](order.tex) |
| Two factorizations of a random permutation | [pair.pdf](pair.pdf) | [pair.tex](pair.tex) |
| An assumption about one step on wire records | [records.pdf](records.pdf) | [records.tex](records.tex) |
| An exact four-gate experiment from one standard assumption | [reflection.pdf](reflection.pdf) | [reflection.tex](reflection.tex) |
| A comparison in both directions | [sandwich.pdf](sandwich.pdf) | [sandwich.tex](sandwich.tex) |
| Keeping every gate seed in the public word | [short.pdf](short.pdf) | [short.tex](short.tex) |
| An entropy estimate for arbitrary linear extensions | [smoothing.pdf](smoothing.pdf) | [smoothing.tex](smoothing.tex) |
| An overlapping source with growing width and length | [sparse.pdf](sparse.pdf) | [sparse.tex](sparse.tex) |
| An agreement theorem for every chain length | [three.pdf](three.pdf) | [three.tex](three.tex) |
| Why encoding a whole word still misses a local law | [transfer.pdf](transfer.pdf) | [transfer.tex](transfer.tex) |

## Verification and enumeration code

- [all_layers.hpp](all_layers.hpp)
- [all_starts.hpp](all_starts.hpp)
- [augmented.hpp](augmented.hpp)
- [certificate.hpp](certificate.hpp)
- [compare.py](compare.py)
- [comparison_layers.py](comparison_layers.py)
- [compatibility.py](compatibility.py)
- [cores.cpp](cores.cpp)
- [deletion.cpp](deletion.cpp)
- [ground.cpp](ground.cpp)
- [guard.py](guard.py)
- [hubs.cpp](hubs.cpp)
- [ideals.cpp](ideals.cpp)
- [lift.py](lift.py)
- [linear.cpp](linear.cpp)
- [lists.py](lists.py)
- [local_checks.py](local_checks.py)
- [observation.hpp](observation.hpp)
- [overlap.cpp](overlap.cpp)
- [patterns.cpp](patterns.cpp)
- [replay.py](replay.py)
- [review.py](review.py)
- [rotate.py](rotate.py)
- [sample.py](sample.py)
- [seed_check.py](seed_check.py)
- [sharp.py](sharp.py)
- [truth.cpp](truth.cpp)
- [two.cpp](two.cpp)
- [variation.py](variation.py)
- [verify_patterns.py](verify_patterns.py)

## Exact counts, certificates and sampled data

- [augmented3.jsonl](augmented3.jsonl)
- [augmented4l.jsonl](augmented4l.jsonl)
- [augmented4s.jsonl](augmented4s.jsonl)
- [comparison.jsonl](comparison.jsonl)
- [compatibility.jsonl](compatibility.jsonl)
- [cores.csv](cores.csv)
- [deletion.csv](deletion.csv)
- [deletion_truth.csv](deletion_truth.csv)
- [full3.jsonl](full3.jsonl)
- [full4.jsonl](full4.jsonl)
- [graph3.jsonl](graph3.jsonl)
- [graph4.jsonl](graph4.jsonl)
- [ground3.jsonl](ground3.jsonl)
- [ground3334930014790.jsonl](ground3334930014790.jsonl)
- [ground3463796001040.jsonl](ground3463796001040.jsonl)
- [guard.jsonl](guard.jsonl)
- [hubs.csv](hubs.csv)
- [ideals.jsonl](ideals.jsonl)
- [layer_bounds.jsonl](layer_bounds.jsonl)
- [layers3.jsonl](layers3.jsonl)
- [layers4.jsonl](layers4.jsonl)
- [lift.jsonl](lift.jsonl)
- [linear.jsonl](linear.jsonl)
- [lists.jsonl](lists.jsonl)
- [local.jsonl](local.jsonl)
- [observed3.jsonl](observed3.jsonl)
- [observed4.jsonl](observed4.jsonl)
- [overlap128.jsonl](overlap128.jsonl)
- [overlap3.jsonl](overlap3.jsonl)
- [overlap4.jsonl](overlap4.jsonl)
- [patterns.csv](patterns.csv)
- [quot3.jsonl](quot3.jsonl)
- [quot4.jsonl](quot4.jsonl)
- [results.jsonl](results.jsonl)
- [review.jsonl](review.jsonl)
- [rotate.jsonl](rotate.jsonl)
- [sample.jsonl](sample.jsonl)
- [sampled.jsonl](sampled.jsonl)
- [seeds.jsonl](seeds.jsonl)
- [sharp.jsonl](sharp.jsonl)
- [spectrum3.jsonl](spectrum3.jsonl)
- [spectrum4l.jsonl](spectrum4l.jsonl)
- [spectrum4s.jsonl](spectrum4s.jsonl)
- [truth.csv](truth.csv)
- [variation.jsonl](variation.jsonl)
- [verification.jsonl](verification.jsonl)
