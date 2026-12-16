# Gate edits verification

Started on 2026-12-16 at Git HEAD
`bacd09c0a5a5f3603dfffbab317d9be2c8368f04`. Single process per
test, Python 3.14.4 standard library. The repository supplies sibling
modules at the hashes below. No new packages. Identity target,
rightmost-first multiplication, and kernel details in [report](report.md).
All parameter lists are hardcoded in the scripts and recorded in the
JSONL rows. Use the non-writing check from the repository root.

```sh
cd experiments/20261216-133428-gate-edits
python3 -B replay.py
```

All twelve outputs matched byte for byte. Original generation commands
in that directory were

```sh
python3 -B check.py > results.jsonl
python3 -B carrier.py > carrier.jsonl
python3 -B replica_check.py > replicas.jsonl
python3 -B release.py > release.jsonl
python3 -B reverse_check.py > reverse.jsonl
python3 -B profiles.py > profiles.jsonl
python3 -B tree_check.py > tree.jsonl
python3 -B survivor_check.py > survivors.jsonl
python3 -B long_check.py > long.jsonl
python3 -B spectrum.py > spectrum.jsonl
python3 -B fixed_check.py > fixed.jsonl
python3 -B linear_check.py > linear.jsonl
```

## Verification scope

Seeds 71, 991 and 1543 for stochastic diagnostics unless specified.
Exact sums use integers and fractions. Floating-point roots, long
trajectory examples and schedule checks are diagnostics. No burn-in
or convergence estimates. No conclusion relies on seeded frequencies.

- check covers (N,R)=(2,0),(2,6),(3,2),(3,4),(3,6),(4,4),(4,6).
  Seed 0 for odd-cap rejection before any draw. For each main seed,
  5000 steps each at (3,4),(4,6),(10,32),(30,124).
- carrier covers cut sizes up to symmetry at N=2 through 10, 36864
  passage tests, deficient lengths 33,65, complete short lists at
  (3,6),(4,4), constant and cycle lists at N=3,4,8 with k=256Nℓ.
  Suffix invariance at (3,4),(4,4),(4,6) uses a small adaptive
  permutation, separate from the asymptotic preparation.
- replica_check tests all numerators through denominator 129, three
  numerators each at 2^256−1 and 2^512+1, fixed and display laws
  through S4 cap 6, low 0 or 2, means 1/3,V/2,8/3 where applicable.
  Two abstract rank clocks have 48 and 6048 vertices. 8000 steps
  each at (N,V,μ)=(3,4,4/3),(4,6,8/3),(9,24,17/2) per seed.
  Tiny caps here check stationarity only.
- release uses all identity lists at (2,4),(3,4),(3,6),(4,4),(4,6),
  two added labels for recoloring and butterfly dimensions 1 to 7.
  reverse_check also tests (5,6), and arbitrary reversed lists at
  (3,6),(4,4). The column samples are partial, with fair passages.
- profiles compares explicit profile weights through (5,6), also
  totals at (14,12),(30,14), marked profiles at (N,r,gate cap)
  (30,10,8),(60,20,10),(100,24,16), the tree series through 44
  and genus bounds through half-length 15. Rate probes in profiles.jsonl.
- tree_check covers every prefix permutation at v=2 through 6,
  residual lengths 0 to 9, connected codes at (2,2),(2,6),(3,4),
  (3,6),(4,6), impossibility at (4,4) and larger doubled stars.
  Global tests use the same eight full fibers as fixed_check below.
- survivor_check enumerates three one-tag steps at N=2,3,4 and
  tags (2,2,2,1) at N=3, tail one. It compares all tuple sizes on
  six points and all growth patterns of eight steps at N=3,4,7
  with factors 1,4,17/2. Factorial checks at N=64,128,256.
- long_check uses seed 71 for the finite fallback through degree four
  and length six. Five compact designs (end of long_check.py) cover
  (3,4),(4,4),(4,6),(4,3) and (3,4) with two seeds for marking.
  Every design uses exact trial sums plus 12500 trials per RNG seed.
- spectrum checks degrees 3,4,8,12,16,24,32,40 through moment 18,
  and additive schedules at 8,512,4096,65536,131072. The last admits
  the large schedule. No trial of that size was run.
- fixed_check covers all connected ranks by endpoint at (1,0),(2,2),
  (3,3),(3,5),(4,4),(4,5),(4,6), global bijections and 500 steps per
  seed at (2,0),(2,6),(3,2),(3,4),(3,6),(4,4),(4,6),(5,6).
  Four ranks per probe at (5,8),(8,12),(12,16),(50,16),(24,20).
  Odd identity rejection at 2,3,4. Dense dispatch at (3,48).

- linear_check tests all subset rank blocks at (N,f)=(2,3),(3,4),
  (4,3), the spectral certificate through degree six, 2226 factorial
  eigenfunction evaluations and a 32-schedule two-rate tilt. Five
  compact designs test complete trial masses at (3,4),(4,4),(4,6),
  (4,3) and (4,6) with two tags. Each uses 500 trials per seed.
  Compact designs use the universal tuple bound and exact finite
  envelope. The first test exposed a float conversion in the compact
  weight for an empty suffix. Fraction arithmetic fixed it before
  generation of the recorded log. No full-size asymptotic trial.

## SHA-256 for backends, programs and outputs

```text
744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74  ../20261215-184458-short-identity-extraction/sampler.py
840dcc92d9c2ef388b9b84912f8d0fdd69ff8f735388bfeb1064ae065dc64153  ../20261216-114740-reversible-cap-jump/jump.py
9022ad39d0e6f2cb51dc8e7502f1afb73c05235b723a6e257bd5ee9f831f58b4  ../20261216-114740-reversible-cap-jump/small_support.py
c730fd87e40f07fec066a711160023cbc615f3b1e050ed59af5b6fe337e2a871  ../20261216-114740-reversible-cap-jump/flagged.py
2fa8f3d29b89275a19374b937056a8947523923ca166209147f037c206805153  ../20261216-130439-length-refresh/connected.py
d6cf1cf2c85bf2fae3d2c6f72562183e91873112a92626355024e09da8039b9b  ../20261216-130439-length-refresh/refresh.py
57c5ae896e57afe1322636d225257ceb71f21382f91caca3fbf346534118ee26  carrier.jsonl
dc0d12bb8c948e8af0f02d95283b9690abf7b63a746bfef47c4c8eab15b467c8  carrier.py
2c78eb61e42c43a3100487fa1f1507d67a0b73089dc328fce7aed44f0db545bf  check.py
f56d687c343af0814fc8da6c786a53db4ef6400cac3a1a9ea09c10703912a79f  fixed.jsonl
5dc556f3b9a69098bc8a0c036da9dfa19d99f3a4e7782db3c4450fdb1fe6fcdc  fixed.py
f91ff5dd11697674198655efff28d83ccc6482d7a985b795f8273d352c217908  fixed_check.py
23d674a196b728acc4f6b1a8c5568fb7c617fbbc81a99c7bc73262bb07fd213b  linear.jsonl
19d17e1bf8148657fce9f70db9b796896d4ac14f73d3186592b49ad74cb9de39  linear_check.py
23eec75491181869ea25f83325e9b799148861a159d5d1a2fbe4e600371c352a  linear_refresh.py
355ad0413d1ab9c3861298f5d7e0896616947f5fec06e6cf3ba4cb102b4d1ef3  long.jsonl
eb5c2d68aa290d363c5bfb78cba6af3bacdb2c0eb5a0a6a8a9c663c0831c722b  long_check.py
e9e6169db44516b4969bedba254aa8b6bd4fea01b19c831543647c9b1e91d93d  long_refresh.py
ebe364629b0e6c73b4bae7bcfe64190664d32bad9473a93ee35f3295b8a2c871  profiles.jsonl
199e30483687c72da7a86f981470a6e3abb3024d40af39085b554215b46020d8  profiles.py
0feb03d816e511d433e0ece300882767cb12806dfe8c935a0d9ec8a244659664  release.jsonl
5091a9a37fbe4d124fac69387db77491bd35bb9ff1061332e33a88e90cb27b27  release.py
752b1f28a287064eee1a2f0ba67781e71a4547c7ec4835cb603f9cb5da1292b0  replay.py
5847e8ee02b0409f9912120b48c1dd09c6f4603c2aa1bc3e84acc132fdeb2cf1  replica_check.py
d5193d344fd6433b985c6a11d2ed1b07a2a262fb1c60bea1a5a174790ab3c73b  replicas.jsonl
ca7e58bec0b0964da229d0a0c35913c166ddbe46857761464ee9cbe2ed630c36  replicas.py
d9625663e26e301022965dc570be7159f15eb159e064359d3c666c0d3d023ca9  results.jsonl
8021dcbb7c2a30bb1856d8bd1364b703efe8d880aae74a29369666f95d6028ae  reverse.jsonl
d075b4a28265a926009eb411e6ce846a3a7cf5cfb4663859092f42eba2c65e33  reverse_check.py
57a78b320fe420ca168348f1ed1ece0c571c35bfeb72215114ed7b034d397c8f  spectrum.jsonl
3125976a9819ec8327cd8a383df461c23f451f4a60ebad9ac0891c21d65d817b  spectrum.py
487f816b493fa92c74aa4653c4aa871feb595728a84f379e091e6b2f42942d65  stack.py
75398636fcb8c29e1c8c829146ea64ec8546eae90272be5d9d7af1f1aa307716  survivor_check.py
38ede5902be7de4ea0225e0e9f41036d717de2e44208d880d5138eeae74f3101  survivors.jsonl
789916b9d1967dc3000fc91faeec992ee1ae32c1b6e2fd3101cd4c304783fa23  survivors.py
97eae48e8bfba07e19fb6578aee9d3abda4dc624326feb782eefdb7049db111a  tree.jsonl
0aeac572e6f99248365d193d175ecde88896f6d52915e97896fb63d7fc54b419  tree_check.py
448a7085d539728bfd680c19941da66e031a3afb95a8bb2ca73d1f71b48a6241  tree_walk.py
```
