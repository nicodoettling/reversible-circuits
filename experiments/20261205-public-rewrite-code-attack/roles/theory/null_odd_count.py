"""Exact null odd-count law; no sampler code, third-party packages, or randomness."""
import json
import math
from pathlib import Path
import platform
import subprocess


def null_counts(d, m):
    # counts[q] counts literal gate words having q odd-multiplicity labels.
    counts = [0] * (m + 1)
    counts[0] = 1
    for j in range(m):
        after = [0] * (m + 1)
        for q in range(j + 1):
            if q < d:
                after[q + 1] += counts[q] * (d - q)
            if q:
                after[q - 1] += counts[q] * q
        counts = after
    assert sum(counts) == d ** m
    assert all(c == 0 for q, c in enumerate(counts) if (q - m) % 2)
    return counts


def null_zero_count(n, d, m):
    counts = [0] * (n + 1)
    counts[0] = 1
    a = lambda k: 1 + k + k * (k - 1) // 2
    for _ in range(m):
        after = [0] * (n + 1)
        for k, count in enumerate(counts):
            birth = (n - k) * a(k)
            death = k * a(k - 1) if k else 0
            assert 0 <= birth + death <= d
            after[k] += count * (d - birth - death)
            if k < n:
                after[k + 1] += count * birth
            if k:
                after[k - 1] += count * death
        counts = after
    assert sum(counts) == d ** m
    return counts[0]


def main():
    rows = []
    for n, threshold in ((4, 10), (5, 16), (6, 22), (6, 24), (7, 32), (8, 44)):
        d = (n ** 3 - n ** 2 + 2 * n) // 2
        m = 2 * n * n
        counts = null_counts(d, m)
        denominator = d ** m
        mean = sum(q * c for q, c in enumerate(counts)) / denominator
        formula_mean = d * (1 - (1 - 2 / d) ** m) / 2
        assert math.isclose(mean, formula_mean, rel_tol=1e-12)
        second = sum(q*q*c for q, c in enumerate(counts)) / denominator
        rows.append({"n": n, "d": d, "m": m, "t": m // 16,
                     "threshold": threshold, "tail_numerator": str(sum(counts[:threshold+1])),
                     "tail_denominator": str(denominator),
                     "tail_probability": sum(counts[:threshold+1]) / denominator,
                     "mean": mean, "variance": second - mean*mean,
                     "zero_fixed_probability": null_zero_count(n, d, m) / denominator,
                     "no_NOT_probability": ((d - n) / d) ** m})
    result = {"target": "iid uniform gate list, exact combinatorial null law",
              "status": "passed", "rows": rows,
              "seed": "none; deterministic exact enumeration by recurrence",
              "python": platform.python_version(), "dependencies": "standard library",
              "repository_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
              "command": "python3 -B experiments/20261205-public-rewrite-code-attack/roles/theory/null_odd_count.py"}
    (Path(__file__).parent / "null-odd-count.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "rows": [
        {k:v for k,v in row.items() if not k.startswith("tail_n")} for row in rows]}))


if __name__ == "__main__":
    main()
