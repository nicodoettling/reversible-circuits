# Marked window comparison

Research date 2026-12-16. Starting HEAD
`c2c2093fdebcbe8ea2340fe4d7fc61840852dc1b` with pre-existing changes,
including the December 15 proofs. The [file list](changed-files.md)
separates the initial entries. Single-session analysis and audit.
Python 3.14.4, standard library only for all research scripts.
No chains simulated. Burn-in, thinning and seeds are inapplicable to
the new exact tests.

From the repository root, reproduce the three outputs as follows.

```sh
cd experiments/20261216-105420-marked-window-mixing
python3 -B check.py > results.jsonl
python3 -B counts.py > counts.json
python3 -B transfer.py > transfer.json
sha256sum counts.json results.jsonl transfer.json
```

All three reruns matched byte for byte.

```text
7f00c403404a05e5fc5f08f801f957b8acb81bb7252228c7cded56549ec0828c  counts.json
bf59ff1bc4737c7b03c5ec6e502495df908df44e95fd67015a8d32b04a631fbf  results.jsonl
e3f3bc4d47c2f42289923f751b0c7a3f4427705dc22631f0e9bd4f7eef8aff18  transfer.json
```

- check.py exhausts length-four ordered position tapes at N=2,3,4.
  Each complete record is decoded at all endpoints, testing every
  endpoint pair for hold differences and every mixed split up to
  distance two. The deterministic route cases use L=8 or 9 according
  to parity, m=L+6 and all products, with two initial tails per case.
  Length four deliberately stresses ties outside the theorem scale.
- counts.py enumerates N,m equal to (2,4), (3,0), (3,2), (4,3),
  (3,4), (4,4), (4,6). Widths are two and three when available,
  with the bit-length choice also checked. It compares all connected
  counts for v=2 through 7 and even lengths up to 24 via permutation
  walk counts, with a v=1 base. It checks every simple graph on five
  vertices with three fixed weight vectors.
- transfer.py exhausts four-symbol complete records at N=2,3,4,
  checks a mixed split around each omitted index, and varies the
  prescribed product and filler product over all permutations.
  It verifies the perturbation on S3,m4 at five exceptional set sizes.
- The previous supply test includes pseudo-random routes at seeds
  71, 991 and 1543. Its output reproduced the archived JSON. A fresh
  directory preserves the original files.

Run the additional checks below from the repository root.

```sh
scratch=$(mktemp -d)
cp experiments/20261215-132054-lazy-bridge-mixing/check_supply.py "$scratch/"
python3 -B "$scratch/check_supply.py"
cmp "$scratch/supply.json" experiments/20261215-132054-lazy-bridge-mixing/supply.json
make -C papers/transposition_identity_samplers main.pdf identity_transposition_samplers.pdf
python3 -B /home/hadi98/.codex/skills/.system/skill-creator/scripts/quick_validate.py .codex/skills/reversible-circuit-sampler
python3 -B notes/project-map/manage.py render --check
python3 -B notes/project-map/manage.py validate
python3 -B notes/project-map/manage.py check-freshness
python3 -B -m unittest discover -s notes/project-map -p 'test_*.py'
git diff --check
git status --short
```

The skill validator uses PyYAML 6.0.3. See the [map receipt](../../notes/project-map/integration-2026-12-16-marked-windows.md)
for inherited validation and discovery drift. No bulk baseline refresh.
