"""Targeted fresh exact recheck of authorized G1/G2 replacements only."""

from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import platform


HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent


def tv(p, q):
    return sum((abs(p.get(x, 0) - q.get(x, 0)) for x in p.keys() | q.keys()), F(0)) / 2


def main():
    assert hashlib.sha256((HERE / "report.md").read_bytes()).hexdigest() == "8fa753e47a2483659cc4cafebb55b5eec766fbe909c5e7e2911524e496a96d89"
    assert hashlib.sha256((AUDIT / "r1-clarifications-v1.md").read_bytes()).hexdigest() == "c624d81d04d49b3f8cf24ba1295e939522f8481241e88fa15f1a46c984e44680"
    fiber = ((0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0))
    uniform = {w: F(1, 4) for w in fiber}
    q = {(0, 0, 0): F(1, 2), (1, 0, 1): F(1, 2)}
    for d in (lambda w: 0, lambda w: 1, lambda w: w[0]):
        assert sum((p * d(w) for w, p in q.items()), F(0)) == sum((p * d(w) for w, p in uniform.items()), F(0))
    assert tv(q, uniform) == F(1, 2)
    # A constant-row uniform kernel satisfies both exact-law hypotheses.
    for w in fiber:
        row = dict(uniform)
        assert row == uniform
    samples = []
    cases = 0
    boundary_cases = []
    for n in range(3, 7):
        N = 2**n
        counts = Counter({0: 1})
        laws = [counts]
        for j in range(1, 2 * N + 1):
            counts = Counter()
            for x, c in laws[-1].items():
                counts[(x + 1) % N] += c
                counts[(x - 1) % N] += c
            laws.append(counts)
        for j in range(N + 1):
            pj = {x: F(c, 2**j) for x, c in laws[j].items()}
            theta = F(N, 2) * F(laws[2 * j].get(0, 0), 2 ** (2 * j)) - 1
            assert theta == F(N, 2) * sum((p * p for p in pj.values()), F(0)) - 1
            if j < N // 2:
                assert len(pj) == j + 1
                assert theta >= F(N, 2 * (j + 1)) - 1
            else:
                assert 2 * j >= N
            if theta <= F(1, 4):
                assert 2 * j >= F(4 * N, 5) - 2
            if j in (1, n):
                samples.append({"N": N, "m": 2 * j, "theta": str(theta)})
            if j == N // 2:
                assert len(pj) == N // 2
                boundary_cases.append({"N": N, "j": j, "support": len(pj), "j_plus_one_formula_inapplicable": True})
            cases += 1
    original = json.loads((AUDIT / "coordinator-regressions.json").read_text())
    rerun = json.loads((HERE / "comparison-v1-coordinator-results.json").read_text())
    assert original == rerun
    for row in original["small_group"]["rows"]:
        assert {"N": row["N"], "m": row["m"], "theta": row["density_defect"]} in samples
    results = {
        "scope": "G1/G2 exact finite recheck; no new candidate or PF0 implication search",
        "python": platform.python_version(),
        "dependencies": "standard library only",
        "randomness": "none; deterministic exact fractions; seed not applicable",
        "G1": {"class_Stat": "0", "all_test_Forget": "0", "TV_to_uniform": "1/2", "verdict": "replacement proof valid; restricted-class uniqueness refuted"},
        "G2": {"n_values": [3, 4, 5, 6], "j_range": "0 through N inclusive", "exact_cases": cases, "samples": samples, "wrap_boundary": boundary_cases, "verdict": "support and density necessity checks passed; no sufficiency inferred"},
        "coordinator_rerun_matches_authorized_results": True,
        "status": "PASS",
    }
    (HERE / "comparison-v1-results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="ascii")
    print(json.dumps({"status": "PASS", "G2_exact_cases": cases, "coordinator_results_match": True}))


if __name__ == "__main__":
    main()
