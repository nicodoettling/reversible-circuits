# Verification manifest

17 December 2026, Europe/Berlin. Starting revision
`f6918c46e048339aa330fb67e978da69df5bcb6e`. Local Sections 37 and
38 and their documentation were present. CPython 3.14.4, standard
library only. The older project files used below are pinned by hash.
All replay commands run from the project root.

```sh
e=experiments/20261217-140048-forest-splice
p=papers/transposition_identity_samplers
python3 -B "$e/replay.py"
make -C "$p" main.pdf identity_transposition_samplers.pdf
e=$(realpath experiments/20261217-140048-forest-splice)
(cd "$p" && latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build -jobname=forest_splice "$e/proof.tex")
cmp "$p/main.pdf" "$p/identity_transposition_samplers.pdf"
```

[replay.py](replay.py) invokes each listed script with the same Python
and -B inside the experiment directory. It compares all 87 JSON lines
and the generated HTML byte for byte. To run individual modes there use

```sh
python3 -B walk.py 6 6 --mode word --steps 35 --seed 71
python3 -B walk.py 6 6 --mode board --steps 140 --seed 71
python3 -B walk.py 6 6 --seed 71
```

- check_fold.py, fold.jsonl, 10 rows. All nontrivial hand-calculated
  choice weights and literal inverses at (2,0), (2,2), (3,4), (4,4),
  (4,6), (5,4), (6,6). Three traces on (14,16) with 120 steps each,
  seeds 71, 991 and 1543. Includes a fixed exterior.
- check_forests.py, forests.jsonl, 24 rows. N=2,3,4 through m=6 and
  N=5,6 through m=10 in even steps from zero. Parent maps and packet
  weights by profile. Literal enumeration when N≤4 or m≤4.
- check_words.py, results.jsonl, 21 rows. All words through (4,6)
  and odd rejection. Seed 71 for conditional draws on each tiny fiber.
  Then (6,12), (100,20), (2^256,8), each with seeds 71, 991 and 1543,
  40 word steps and 512 board steps.
- check_cards.py, cards.jsonl, 11 rows. Six synthetic menus including
  a weight above 2^512. Five instances (3,4), (4,4), (4,6), (6,6),
  (100,20). Exact masses for all generated rows, full flows and coupling
  checks on small menus as specified by verify.
- check_heat.py, heat.jsonl, 2 rows. First-decision flow on every pair
  of literal words at (3,4) and (4,4).
- check_moves.py, moves.jsonl, 16 rows. Two deterministic one-setting
  transitions at (6,6). The five card instances and all three seeds
  for stopping traces.
- demo.py, explore.html. All 144 combinations evaluated before display.
  Separately exercised the JavaScript on a mock document at seven
  positions per combination. Browser rendering was not tested.
- walk.py, examples.jsonl, 3 rows. Exact commands above. Output labels
  are one-based. The internal checks use zero-based labels.

## Input hashes

```text
4ac6fe3c833a9b69c0ad3e24329df175b93f4b8e42544f89fb57503ecf16145a  board.py
8d6f961468019bd71e2513918ff31513296210cf30533f53f43561ea0e73aee8  check_cards.py
38ebf49384578feb3dfa2008adc51eef682f6dcbf9f8069ee076d7898f6d829d  check_fold.py
3b8701727b74f692343cdb3a223be76b2d8ffdf1a9a7459527c57ed1fcdd47c4  check_forests.py
77e9a6f770b8e52836724d7ac9a249479dd6a9fac3bdbde422495547f76e0e6c  check_heat.py
c5b4c48be47b010e46fe9e553848dfa47a39f1ea608887c887da2f0a26b8963b  check_moves.py
cbbb8761f7ecb2dcf5e6e426d147b1920b9206f0d3ffde24da3c22825f778c7d  check_words.py
02a0490743ee4ae4320e7382f37cc2cdc3b5c6d1f69a92cc489116dafbdb3dfb  circuit.py
0b9d94fced75ce69453855d543ea03da20ff0dccf9dcb2de4fc0a41f380f83ef  demo.py
1927ed68dd695d7bcdec91533a6f2cdc85b209851d5a02c9b06839dac39b82a2  fold.py
7818a308b60258b274b7aa3bee51f894993f24e3c181b9f1ed9b8057fa40f350  menu.py
8b12c2f5850ab3bebc44787a828a5b963521bbd637c42a8b7b3a6da061789a20  replay.py
0dea3dd1b223e923c231a918c024e4feafe8a48265af09d18918c7a30ecae062  walk.py
31d38b1c95e33d5258e58396c32dbd3ba37c9e71abf8cf8776b91ed591be015f  ../20261216-224903-all-length/cycles.py
e440ca565ef050982310733982863cc6504c1cbb9123cef2a1204a6c9fac5dc5  ../20261216-224903-all-length/current.py
76bddf2b4e485e93628662aeaf4270575f246324674bc0d8630b6debe48670bd  ../20261216-224903-all-length/all_length.py
8963fd744b794a5cdb13e74154dbcbeb5585a3648b57172421047f01d0f9207c  ../20261216-224903-all-length/check_sampler.py
8666ab502a472a70867b4f59c8686b943704d447888bdd58e15267ec758b398c  template.html
98912b1b5eaa47279beb7d7edf37350c3c13c672c069b37a8ba19d69ae23a12b  proof.tex
96fa0727d50a19ed523a86e4e396950c4a73675c4385349029f0252b48ff4055  ../../papers/transposition_identity_samplers/sections/all_length.tex
8c5b007f6e8c03cead58ff39a13301ce356bd99d7a058a1109b007a66f9a782a  ../../papers/transposition_identity_samplers/sections/forest_splice.tex
```
