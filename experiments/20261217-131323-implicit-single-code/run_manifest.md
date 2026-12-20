# Verification manifest

Start 2026-12-17 13:13:23 UTC on f6918c46e048339aa330fb67e978da69df5bcb6e
with the prior Section 37 changes still local. Python 3.14.4 standard
library. No third-party dependencies. Rightmost factor acts first.
The code imports the existing sibling 20261216-224903-all-length.
No earlier temporary outputs are required.

From this directory use the following commands. The first six logs
were regenerated and compared byte for byte, 123 rows in total.
The replay driver repeats those comparisons without writing. The
first two exhaustive tests can take several minutes each.

```sh
python3 -B check_codes.py > codes.jsonl
python3 -B check_grouped.py > grouped.jsonl
python3 -B check_cursor.py > cursor.jsonl
python3 -B check_runs.py > results.jsonl
python3 -B check_observe.py > observe.jsonl
python3 -B walk.py 100 20 --seed 71 --count 2 > example.jsonl
python3 -B replay.py
python3 -B trace_demo.py > trace.html
python3 -B trace_demo.py | cmp - trace.html
```

The two longest comparisons were run individually, followed by
replay.run on the final four. The interactive HTML matched a separate
rebuild. JavaScript controls were exercised on every frame with a
mock document, including all 34 next-crossing destinations and
endpoint navigation. No graphical browser check was performed.

- check_codes.py tests the base recycling order with all literal
  words in degrees 2 to 4, even lengths through six, odd rejection,
  every auxiliary value up to 200,000 codes and four values otherwise.
  For (6,14), (12,22), (30,28), (2^256,18), (2^1024,6), check two
  endpoints plus ten ranks per seed. The code at singleton targets
  uses the trivial interval.
- check_grouped.py repeats the literal even cases with the final
  contiguous profile order. Larger cases (6,8), (10,12), (100,20),
  (2^256,12) and (2^1024,6) include each interval start, midpoint,
  last rank, all possible residue changes and eight ranks per seed.
  Diagnostic laws include positions, multiplicities, adjacent repeats,
  weighted components, prefix types and internal windows.
- check_cursor.py enumerates 18 interval settings with sizes from
  2 to 96. Exact bit weights include exceptional holds and both
  schedules. Independent comparisons use integer rank updates.
  Passage checks propagate successful-path integer counts from every
  initial rank including a backtrack when L is at least three. Leading
  alphabets are deliberately small to stress attempted invalid moves.
- check_runs.py constructs five explicit jumps and verifies actual
  seeded stopping times. Trials per seed and schedule are 48 at
  (3,4), (4,4), (4,6), then 36 at (6,8), 16 at (100,20), and
  five at (2^256,12). The internal labels begin at zero. The CLI
  and interactive display begin at one.
- check_observe.py exhausts all phases of six small interval settings
  with singleton intervals. For (3,4), (4,6), (6,8), (100,20),
  (2^256,12), (2^1024,6) check 1024 steps per seed and schedule.
  Seeds throughout are 71, 991 and 1543. The trace starts from
  twenty copies of the same edge with seed 71. It is an illustration.

From the repository root build the two manuscript versions as follows.

```sh
e=$(realpath experiments/20261217-131323-implicit-single-code)
cd papers/transposition_identity_samplers
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build -jobname=implicit_cursor "$e/proof.tex"
cp build/implicit_cursor.pdf "$e/proof.pdf"
make main.pdf identity_transposition_samplers.pdf
cmp main.pdf identity_transposition_samplers.pdf
```

## Input SHA-256 digests

```
0cc5f91f020c130dad170fee17b1daa8024ebb5b03cc11753efa51f7055d5af5  check_codes.py
e33895eec052b467c9dedd7b06d3b2377a2606822648db6057143ab0a683fe90  check_cursor.py
20035c509ee37c71f2d222d0be967c48a3f7f5a11b80e7034b9bc4c6bff05d63  check_grouped.py
555066adbeea87828d2ada98985103184e50966b324a8a89c59e9003f7462792  check_observe.py
129ef81294f75b5dd92853f66101a38af34df059aea83785408f1c6c39da1619  check_runs.py
3cd61efa90d55183e876bba6e673c8bb1e9f645a689d3221df986f807e4c6895  codebook.py
85425045a5639be216cb412d7533a98501aca7cfdae3c0b95158c72d7638b0d5  observe.py
62bae682e636023c77fd166d9e060d2c35e5fcf28053bfc33000a61956d45301  replay.py
4d88ce2f4b8f3c3cf62d18d5fc1956363165d09d6bcaa8923d70fccefaaf0d22  trace_demo.py
07c16d082c9f43e1d2c22d454e6d53e29ddbadf0c2620edac247405b556d346b  walk.py
5098280d159a132fe930168bbb331060b4693f0621e7668682d116a8274dd709  proof.tex
aa09edca5f12dd91453fc423147421ab3be10496d91721047178011e578ad0e8  trace_template.html
5aa330146fae7d2de41b514aa53839ef70ee0ec234743e82d19a61be19effee5  ../20261216-224903-all-length/compact.py
31d38b1c95e33d5258e58396c32dbd3ba37c9e71abf8cf8776b91ed591be015f  ../20261216-224903-all-length/cycles.py
e440ca565ef050982310733982863cc6504c1cbb9123cef2a1204a6c9fac5dc5  ../20261216-224903-all-length/current.py
76bddf2b4e485e93628662aeaf4270575f246324674bc0d8630b6debe48670bd  ../20261216-224903-all-length/all_length.py
215c7bced0850713df7bd08772194cb0e4692e9b236f68d3ef4b13ef22d242a6  ../20261216-224903-all-length/ranking.py
8963fd744b794a5cdb13e74154dbcbeb5585a3648b57172421047f01d0f9207c  ../20261216-224903-all-length/check_sampler.py
96fa0727d50a19ed523a86e4e396950c4a73675c4385349029f0252b48ff4055  ../../papers/transposition_identity_samplers/sections/all_length.tex
222fb7aea8d63d2217819b67516a37da002b5b9b9d963e91f73e3278a3d72f5e  ../../papers/transposition_identity_samplers/sections/implicit_cursor.tex
```
