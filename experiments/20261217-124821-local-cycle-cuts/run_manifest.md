# Verification manifest

Repository start f6918c46e048339aa330fb67e978da69df5bcb6e, 17 December
2026, Europe/Berlin. No dirty files at start. Python 3.14.4, standard
library only. Assertions enabled. Products act rightmost first. No remote
inputs or archived temporary output are needed.

Run in this directory.

```sh
python3 -B check_local.py > results.jsonl
python3 -B check_fold.py > fold.jsonl
python3 -B check_surgery.py > surgery.jsonl
python3 -B check_levels.py > levels.jsonl
python3 -B probe.py > probe.jsonl
python3 -B probe.py | cmp - probe.jsonl
python3 -B cut_scan.py > scan.jsonl
python3 -B cuts.py 100 20 --unions 20 > example.jsonl
python3 -B replay.py
python3 -B cuts.py 100 20 --unions 20 | cmp - example.jsonl
```

All five test streams, 77 rows total, matched byte for byte. The CLI
example and 140 preliminary search rows matched separately. Cases and audit coverage follow.

- Literal states at degrees 2 to 4, every even length through six,
  including zero. Odd lengths through five checked empty. Additional
  degrees 5 and 6 at lengths four and six. Independently evaluate
  products by following every vertex in reverse slot order.
  Symmetric rows, uniform columns, connectivity and integer q flux.
  Test every dyadic replacement bit pattern on a representative
  of each attainable bond and ordered pair for N above two.
  Three seeded sequences of 300 steps each per case.
- Fold and carry all bit strings at (3,4), (4,6), (5,6), (3,8)
  after canonical label naming and excluding isolated pairs.
  Repetitions across separate parameter settings count separately.
- Cycle lengths 3 to 7, all original orders, all output orders
  through five, one reproducible order per input at six and seven.
  Separately count every output order per distinct product through
  seven. Fifteen seeded trials per seed and k at 8, 12, 20, 36.
  Seeds 71, 991 and 1543 for both seeded drivers. The deterministic
  small-order branch uses 71 for the sampled output permutations.
- Independent cycle-type recurrence, exclusion of unused labels
  and subtraction of words with isolated pairs at (100,20) and
  (196,28), including lengths two less. All 511 and 8191 partitions
  up to complement. No random seed for exact scans.
- cut_scan.py uses precision 1 with all-pairs counts through length
  160, exhaustive minima at up to 14 levels, ten named fixtures and
  seven ratios of N to m at m=40,80,120,160. Full parameters and
  integer fractions are in the output. The CLI example uses precision
  20. The preliminary search also tested m=8,12,16,20,24,28,32,40,60,80
  and N/m in 3,5,7,9,10,12,15,20,25,30,40,50,70,100. The two
  independently verified examples were chosen after this exploration.
  These deterministic comparisons make no population inference.

Build from the repository root.

```sh
e=$(realpath experiments/20261217-124821-local-cycle-cuts)
cd papers/transposition_identity_samplers
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build -jobname=local_cycle_cuts "$e/proof.tex"
cp build/local_cycle_cuts.pdf "$e/proof.pdf"
make main.pdf identity_transposition_samplers.pdf
cmp main.pdf identity_transposition_samplers.pdf
```

## Source fingerprints

```
e48a2c352080a07fef31d2d2e59753b5e5c0322c48cbc35285bd215629051695  check_fold.py
5debd6186ca1e2ce415be0e72d70e1e29812a0b93b22d08fc850aaa3650cdf3e  check_levels.py
ef59934cfb8d233acc4841ad1d53d542702ecd7a6eaf642e516d824a13071a97  check_local.py
7231207045878c8bd69162f80879a116ae0e9f8d15fdfa4da062425f4458ac26  check_surgery.py
21b17f9cfc7bd2cbda72ca60ae865253028a59b61f3682345e1ad6636f8860fe  cut_scan.py
26db65ee983f711cb87c93437d48adf2daa4978a5b094d6ddeaa8173b22cf413  cuts.py
98ba188f62901b20e4537026564d7581efe8df242896a7433dd5481d771024e2  local.py
63010fa78d8bb0f4336cfc7fe86fc48f77fe26181c5c28df2c957f05e0f1de4a  replay.py
9eca8167574b1c746e01ada5307f582362dc770332bd58b2fa6f8b657e47fbcf  proof.tex
b54d46ddb95dbde9c4a5e498be7307ffdd0deb7f5a7136a601d1b776d003a4c3  probe.py
cc2ecb2bfc6356b61cb2c6a213f7428055efa1e8a15097c9c8cb83b304a10ce0  ../../papers/transposition_identity_samplers/sections/local_cycle_cuts.tex
96fa0727d50a19ed523a86e4e396950c4a73675c4385349029f0252b48ff4055  ../../papers/transposition_identity_samplers/sections/all_length.tex
6dd5de1620ab0f98283b1a08ee7e091302fa3a48063c947601ee6fce7aa432a7  ../../papers/transposition_identity_samplers/sections/length_edits.tex
```
