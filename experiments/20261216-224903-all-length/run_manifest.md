# Verification manifest

The run started on commit `08960f3f1381fe5248cd1397e5452f49a66a25e1`
with the in-progress Section 35 files. The goal began on 2026-12-16
at 22:48:30 UTC and has a three-hour limit. This folder uses the UTC
start in its name. The proof and integration date use Berlin time.
Python 3.14.4, standard library only. Assertions were enabled.
There are no third-party numerical or sampler packages.

## Commands

From this directory, `python3 -B replay.py` reproduces the eight streams
and compares their bytes without replacing them. Each name below is also
accepted as a separate replay argument. Equivalent recording commands are

```sh
python3 -B check_counts.py > counts.jsonl
python3 -B check_diagrams.py > diagrams.jsonl
python3 -B check_inverse.py > inverse.jsonl
python3 -B check_clock.py > clock.jsonl
python3 -B sample.py 10 16 --count 2 --seed 71 > example.jsonl
python3 -B rooted.py > rooted.jsonl
python3 -B seam_check.py > seam.jsonl
python3 -B check_sampler.py > results.jsonl
```

All finite enumerations are deterministic. The test generators use
71, 991 and 1543 for independent stress inputs, 71 for selecting one
additional auxiliary integer per small word, and 71 for the example.
The full parameter grid and counts appear in the raw rows. The larger
sampler checks draw six words per setting and seed, plus 25 connected
graph transformations per setting and seed in a separate grid. The
binary-degree inverse tests cover both boundary ranks and ten seeded
ranks per setting. The signed path cap is 25,000. Earlier experiment
imports below are used only by the two exploratory calculations.
The clock test circuits are small fixtures. The uniform polynomial
compilation in the theorem is a mathematical construction.

Build from the repository root with latexmk and pdfLaTeX

```sh
make -C papers/transposition_identity_samplers main.pdf identity_transposition_samplers.pdf
cd papers/transposition_identity_samplers
proofdir=../../experiments/20261216-224903-all-length
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build "$proofdir/proof.tex"
cp build/proof.pdf "$proofdir/proof.pdf"
```

## Input and raw output fingerprints

| File relative to this directory | SHA-256 |
| --- | --- |
| [../../experiments/20261215-184458-short-identity-extraction/sampler.py](../../experiments/20261215-184458-short-identity-extraction/sampler.py) | `744f1e273a0245d374727e8a8fac41b04087fdcf69bd42c48abf4e8d1e587a74` |
| [../../experiments/20261216-114740-reversible-cap-jump/flagged.py](../../experiments/20261216-114740-reversible-cap-jump/flagged.py) | `c730fd87e40f07fec066a711160023cbc615f3b1e050ed59af5b6fe337e2a871` |
| [../../experiments/20261216-114740-reversible-cap-jump/jump.py](../../experiments/20261216-114740-reversible-cap-jump/jump.py) | `840dcc92d9c2ef388b9b84912f8d0fdd69ff8f735388bfeb1064ae065dc64153` |
| [../../experiments/20261216-114740-reversible-cap-jump/small_support.py](../../experiments/20261216-114740-reversible-cap-jump/small_support.py) | `9022ad39d0e6f2cb51dc8e7502f1afb73c05235b723a6e257bd5ee9f831f58b4` |
| [../../experiments/20261216-130439-length-refresh/connected.py](../../experiments/20261216-130439-length-refresh/connected.py) | `2fa8f3d29b89275a19374b937056a8947523923ca166209147f037c206805153` |
| [../../experiments/20261216-130439-length-refresh/refresh.py](../../experiments/20261216-130439-length-refresh/refresh.py) | `d6cf1cf2c85bf2fae3d2c6f72562183e91873112a92626355024e09da8039b9b` |
| [../../experiments/20261216-133428-gate-edits/check.py](../../experiments/20261216-133428-gate-edits/check.py) | `2c78eb61e42c43a3100487fa1f1507d67a0b73089dc328fce7aed44f0db545bf` |
| [../../experiments/20261216-133428-gate-edits/fixed.py](../../experiments/20261216-133428-gate-edits/fixed.py) | `5dc556f3b9a69098bc8a0c036da9dfa19d99f3a4e7782db3c4450fdb1fe6fcdc` |
| [../../experiments/20261216-133428-gate-edits/linear_refresh.py](../../experiments/20261216-133428-gate-edits/linear_refresh.py) | `23eec75491181869ea25f83325e9b799148861a159d5d1a2fbe4e600371c352a` |
| [../../experiments/20261216-133428-gate-edits/long_refresh.py](../../experiments/20261216-133428-gate-edits/long_refresh.py) | `e9e6169db44516b4969bedba254aa8b6bd4fea01b19c831543647c9b1e91d93d` |
| [../../experiments/20261216-133428-gate-edits/stack.py](../../experiments/20261216-133428-gate-edits/stack.py) | `487f816b493fa92c74aa4653c4aa871feb595728a84f379e091e6b2f42942d65` |
| [../../experiments/20261216-133428-gate-edits/survivors.py](../../experiments/20261216-133428-gate-edits/survivors.py) | `789916b9d1967dc3000fc91faeec992ee1ae32c1b6e2fd3101cd4c304783fa23` |
| [all_length.py](all_length.py) | `76bddf2b4e485e93628662aeaf4270575f246324674bc0d8630b6debe48670bd` |
| [check_clock.py](check_clock.py) | `299a6826f70daf49ed58564e186f8dc101475ec89e81616ffc6a00be87c63534` |
| [check_counts.py](check_counts.py) | `ca522ecc9b4350a47fb22b059e25bd22367fbd3cbfcd3188353c00a2a2842672` |
| [check_diagrams.py](check_diagrams.py) | `3f6f13334e9f88f3cb86454315f019e1f0a75082b0cbc3efed22eae1493e9dca` |
| [check_inverse.py](check_inverse.py) | `116e105e10fab6c338e7104f4d1b47ff334facea9425fb95f952583ffa2b5028` |
| [check_sampler.py](check_sampler.py) | `8963fd744b794a5cdb13e74154dbcbeb5585a3648b57172421047f01d0f9207c` |
| [clock.jsonl](clock.jsonl) | `8034e3b928059744c2064d6234ada06fd0537ef7f7f649ed63347189d807f0dc` |
| [clock.py](clock.py) | `151bdbf22b3f984a8a16f78ab402efdbcfef91b0719b095df0ee645fa36262d2` |
| [compact.py](compact.py) | `5aa330146fae7d2de41b514aa53839ef70ee0ec234743e82d19a61be19effee5` |
| [counts.jsonl](counts.jsonl) | `088e29bdbe6e390f35b5e29de5302a3f7ceb41d3495213d90682f78e4adcd6db` |
| [current.py](current.py) | `e440ca565ef050982310733982863cc6504c1cbb9123cef2a1204a6c9fac5dc5` |
| [cycles.py](cycles.py) | `31d38b1c95e33d5258e58396c32dbd3ba37c9e71abf8cf8776b91ed591be015f` |
| [diagrams.jsonl](diagrams.jsonl) | `c06c2d635321ac42e89773a1c1bdf1e92cb446d5abc14a135d699765ab082730` |
| [example.jsonl](example.jsonl) | `468e6bf22a0342e8d9df98c629a4308884ab9984ec00bed6ece2b945fc20757c` |
| [inverse.jsonl](inverse.jsonl) | `bf11a244d235604a7d6e331cdb293043b1649e775e46c60c2fb5ef410354f39a` |
| [proof.tex](proof.tex) | `1fb29b7d616fe0427017b10a872ecb8c23c1991f23f498a58894bdd04b8157c0` |
| [ranking.py](ranking.py) | `215c7bced0850713df7bd08772194cb0e4692e9b236f68d3ef4b13ef22d242a6` |
| [replay.py](replay.py) | `a1dfc39c2814ed5a6131c3b1fc36cfb2b10c59c7e6ff7676838ad62eb7066dcd` |
| [results.jsonl](results.jsonl) | `ccd061c3e8672656b359f57e2c281437f728cf656573688fdfcb2fe48d8adf77` |
| [rooted.jsonl](rooted.jsonl) | `d6451d6d35b0e824575f482f0b5a5fae67be65d0c16d2ba60d5dda90cfd4d1fc` |
| [rooted.py](rooted.py) | `380b3f33b3432a7cdeac3ce226abe1f63b67a1051c1b7333b2cdcda9e4ba7a7d` |
| [sample.py](sample.py) | `c465a50ba605f29342dc2442a1db99279340b4319125156ef8dec06cff75440a` |
| [seam.jsonl](seam.jsonl) | `b819500b53bfb681e3d39547b21d8e568cecd3b983ddb96c61e18d3e804f2aa0` |
| [seam.py](seam.py) | `428fc46c49a641e39986eccc8218a544cd11a755f483945b8533b564d549a7a7` |
| [seam_check.py](seam_check.py) | `6ffdd4c807b4e8096ee657b56934f2188f4a9405df16ab9490d9c804cdb6adbc` |
| [../../papers/transposition_identity_samplers/preamble.tex](../../papers/transposition_identity_samplers/preamble.tex) | `2247f4f066f2416f3dd1b65269f5cc541044fc7ee598c9f1a88c7fe69e590f2c` |
| [../../papers/transposition_identity_samplers/sections/all_length.tex](../../papers/transposition_identity_samplers/sections/all_length.tex) | `96fa0727d50a19ed523a86e4e396950c4a73675c4385349029f0252b48ff4055` |
