# Faithful short bridge and evaluator check

Use model-v1.md at s=15. The smallest degree is (2^45−1)^6 and lambda is 270. Test all 20,736 ordered length-two products with no permutation tables. A lower certificate for equality merges (a,a) and all swaps licensed by block supports or constant matrices on different axes. A deterministic sequence of public input points separates representatives of each proposed class. Each different output witnesses a true inequality. If two unlicensed classes still agree after 96 points, report inconclusive with their representatives. Include single letters to detect possible length-one/three identities. On success the exact m=4 count is the sum of squares of class sizes under reversal. Class sizes and the evaluator also give a literal bridge decoder at m<=4. This finite result concerns the first actual K144 member.

The script uses at most 20,737 pair keys and 144 single-letter keys, 96 points of six 45-bit integers, and transient dictionaries of at most that many six-coordinate tuples. Estimate <64 MiB including interpreter and <120s. Ask coordinator to reserve 120s / 0.5GiB for Python 3.14.4 standard library, one job. Deterministic SHAKE256 labels are functions of s, probe index and axis. Correctness depends solely on witnessed separation and universal positive identities. Check the all-ones line, maximum coordinates, one invalid tuple, every letter as an involution, packed encodings, the rank matrix high endpoint and all six axes' odd relation. Keep the raw unique result; a failure does not certify any merger.

Child command from worktree root:

`python3 -B experiments/20261128-alternative-generator-hardness/r1-model/small_reference_v1.py --s 15 --output experiments/20261128-alternative-generator-hardness/r1-model/reference-s15-v1.json`

The coordinator owns the exact bounded wrapper, approved reservation and replay. Code base is 72ff6e626d0b10815459607c0e87a0bd163f15c9 with role files bound separately. No stochastic security inference or expansion constants are being tested.
