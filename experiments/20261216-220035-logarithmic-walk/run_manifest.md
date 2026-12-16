# Verification manifest for logarithmic steps

Started 2026-12-16 22:00:35 UTC on local commit
`08960f3f1381fe5248cd1397e5452f49a66a25e1`. Python 3.14.4, standard
library only. Exact tests use no randomness. The seeded diagnostics
use Random with separate initial seeds 71, 991 and 1543. Each row
reports its own sizes and trial counts as applicable. Rightmost-first
products and the target and kernel are specified in [the report](report.md).
These runs use sibling research code at the hashes below.

Run the non-writing check from the repository root.

```sh
python3 -B experiments/20261216-220035-logarithmic-walk/replay.py
```

All 106 rows matched byte for byte. Original output commands in this
directory were

```sh
python3 -B verify.py > results.jsonl
python3 -B clock_check.py > clocks.jsonl
python3 -B serial_check.py > serial.jsonl
```

- verify.py checks literal endpoint multiplicities for N=1 through
  4 and lengths 0 through 6, then all product types at N=5,6 through
  length 11 against the older recursive method. It exhausts the small
  identity codes including S3 length eight with forced width cutoff 2.
  It checks each partition for N=2 through 16 at the reported suffix
  times, all public histories at the four small tape dimensions,
  three seeds of 12 longer round trips per dimension, six finite
  long thresholds and five further cutoff examples. The short exhaustive
  tape dimensions include choices of T off the asymptotic schedule.
- clock_check.py enumerates the whole lifted law for two circuit
  encodings of S3 length two. It checks full gate traversals on
  S3 length four and S4 lengths four and six. It logs seeded runs
  at S3 length four of 200,000 lazy or directed steps.
- serial_check.py compares 180 widths, tests every compatible
  identity record at N=3,m=2,T=3, one rank per word at the five
  listed identity sizes and selected failures. It tests a finite
  four-branch duration model with deliberate biased cleanup.
  Random long runs stop at first successful decision on a clean start.
  An additional deterministic long word has odd length 117 and a
  transposition endpoint in S4.
- The initial unrounded rational schedule became slow. Those exploratory
  runs were stopped. The final reproducible schedule rounds upwards
  with the grid and slack in (LW.2–4). A test initially passed an
  unrepresentable rank to the empty-word routine and was corrected to
  limit tapes to the actual bit width. Only the complete replays above
  enter the ledger.

## SHA-256 of code, logs and sibling imports

Paths are relative to the repository root.

```
744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74 experiments/20261215-184458-short-identity-extraction/sampler.py
c730fd87e40f07fec066a711160023cbc615f3b1e050ed59af5b6fe337e2a871 experiments/20261216-114740-reversible-cap-jump/flagged.py
840dcc92d9c2ef388b9b84912f8d0fdd69ff8f735388bfeb1064ae065dc64153 experiments/20261216-114740-reversible-cap-jump/jump.py
9022ad39d0e6f2cb51dc8e7502f1afb73c05235b723a6e257bd5ee9f831f58b4 experiments/20261216-114740-reversible-cap-jump/small_support.py
2fa8f3d29b89275a19374b937056a8947523923ca166209147f037c206805153 experiments/20261216-130439-length-refresh/connected.py
d6cf1cf2c85bf2fae3d2c6f72562183e91873112a92626355024e09da8039b9b experiments/20261216-130439-length-refresh/refresh.py
2c78eb61e42c43a3100487fa1f1507d67a0b73089dc328fce7aed44f0db545bf experiments/20261216-133428-gate-edits/check.py
5dc556f3b9a69098bc8a0c036da9dfa19d99f3a4e7782db3c4450fdb1fe6fcdc experiments/20261216-133428-gate-edits/fixed.py
23eec75491181869ea25f83325e9b799148861a159d5d1a2fbe4e600371c352a experiments/20261216-133428-gate-edits/linear_refresh.py
e9e6169db44516b4969bedba254aa8b6bd4fea01b19c831543647c9b1e91d93d experiments/20261216-133428-gate-edits/long_refresh.py
487f816b493fa92c74aa4653c4aa871feb595728a84f379e091e6b2f42942d65 experiments/20261216-133428-gate-edits/stack.py
789916b9d1967dc3000fc91faeec992ee1ae32c1b6e2fd3101cd4c304783fa23 experiments/20261216-133428-gate-edits/survivors.py
72c80a3d65b226cd5aece121bb5314b93281da3c73d58ce8d1e737a9d97396e7 experiments/20261216-220035-logarithmic-walk/clock_check.py
92a789f415c4a9006a367d55e8c6f6aeb31ca813e5b2a5ff4d2cf26f0e36e1e0 experiments/20261216-220035-logarithmic-walk/clocks.jsonl
c00ec18cc0103abee9824bbb4421fa62ecb9120b21d78c6e7d1d8f6a2f29cfde experiments/20261216-220035-logarithmic-walk/records.py
5e228db8bbce8302522278cf0ada2e1ec523f31378341a3c9be02c3ecf3d2400 experiments/20261216-220035-logarithmic-walk/replay.py
42d2fe6a243d39af8b1586a85289432b050bb2aa0da6936ec76c421ef8dfda14 experiments/20261216-220035-logarithmic-walk/results.jsonl
fa1abd0359f5b0af9cdfc2463d67b81184c09cc930e128aaaa1ed47222677c5b experiments/20261216-220035-logarithmic-walk/serial.jsonl
3b30e0d2b784eba965ab0b73359b1bfd6a3517fd605eba3a45efff7fce6806ca experiments/20261216-220035-logarithmic-walk/serial.py
4405de8c3f7368bb7190adc07014acdcab28153c36c6327023f3981a6cfa6870 experiments/20261216-220035-logarithmic-walk/serial_check.py
cbba4dd817f8215839b9efba80bca86b94b6da723e3a225a1489f18fd40ccbc2 experiments/20261216-220035-logarithmic-walk/stream.py
b4ea9c3c3b527dee58bfc62ae5d5bec421c9140cc8dbff658808f66fdcbcc2c5 experiments/20261216-220035-logarithmic-walk/verify.py
64e3717edaf86e957c2f6024463f1e7ba5056b7237015d7f9250b69a08ae46e6 experiments/20261216-220035-logarithmic-walk/walk.py
```
