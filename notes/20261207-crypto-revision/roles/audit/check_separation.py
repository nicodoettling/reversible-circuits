"""Exact independent check of the six-symbol two-NOT separation example."""

import itertools
import json
from pathlib import Path
import platform
import subprocess


HERE = Path(__file__).resolve().parent
GATES = (tuple(x ^ 1 for x in range(4)), tuple(x ^ 2 for x in range(4)))
WORDS = tuple(itertools.product((0, 1), repeat=3))


def evaluate(word):
    out = []
    for x in range(4):
        for symbol in reversed(word):
            x = GATES[symbol][x]
        out.append(x)
    return tuple(out)


def rotate(block):
    fiber = [word for word in WORDS if evaluate(word) == evaluate(block)]
    return fiber[(fiber.index(tuple(block)) + 1) % len(fiber)]


def formula(block):
    x, y, z = block
    return x ^ y, y ^ 1, y ^ z ^ 1


def encode(word):
    return "".join(map(str, word))


def main():
    assert all(rotate(word) == formula(word) for word in WORDS)
    # Phi_1 is a hold; Phi_2 and Phi_3 rotate the two blocks respectively.
    faulty = rotate((0, 1, 0)) + rotate((0, 0, 0))
    assert faulty == (1, 0, 0, 0, 1, 1)
    rows = []
    for half in WORDS:
        source = half + half[::-1]
        clean = rotate(half) + rotate(half[::-1])
        assert evaluate(source) == evaluate(clean) == tuple(range(4))
        distance = sum(x != y for x, y in zip(faulty, clean))
        assert distance == 3
        rows.append({"source": encode(source), "clean_endpoint": encode(clean),
                     "distance_from_faulty_endpoint": distance})
    result = {
        "target": "All eight palindrome sources over two distinct NOT gates",
        "parameters": {"wire_count": 2, "word_length": 6, "instructions": 3,
                       "fault_time": 1, "fault_position_one_based": 2},
        "method": "Exact permutation fibers on four states; no random sampling",
        "seed": None,
        "python": platform.python_version(),
        "dependencies": "Python standard library only",
        "repository_commit": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], text=True).strip(),
        "command": "python3 -B notes/20261207-crypto-revision/roles/audit/check_separation.py",
        "rank_formula_cases_passed": 8,
        "faulty_endpoint": encode(faulty),
        "clean_endpoints": rows,
        "minimum_distance": min(row["distance_from_faulty_endpoint"] for row in rows),
        "maximum_distance": max(row["distance_from_faulty_endpoint"] for row in rows),
        "verdict": "keep: exact finite counterexample verified; no hardness inference",
    }
    (HERE / "separation-check.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"rank_formula_cases": 8, "source_cases": 8,
                      "faulty_endpoint": encode(faulty), "distances": [3] * 8}))


if __name__ == "__main__":
    main()
