"""Check the 24-letter witness with the frozen native rightmost-first evaluator."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import tempfile


def commutator(left, right):
    return left + right + left[::-1] + right[::-1]


def witness():
    p = ((0, 0, 1, "A"),)
    v = ((0, 1, 2, "B"),)
    w = ((0, 2, 1, "A"),)
    marker = commutator(commutator(p, v), w) + p
    return marker, commutator(marker, v)


def evaluations(word):
    return {
        "physical": word,
        "deletion": tuple(letter for letter in word if letter[-1] != "B"),
        "specialization": tuple(
            (*letter[:3], "I") if letter[-1] == "B" else letter for letter in word
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("model", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    spec = importlib.util.spec_from_file_location("frozen_k144_model", args.model)
    model = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model)
    marker, word = witness()
    assert len(marker) == 11 and len(word) == 24
    checks = []
    for s in (15, 16, 17, 31, 32):
        for name, form in (("R", marker), ("Z", word)):
            row = {}
            for projection, spelling in evaluations(form).items():
                images = []
                diffs = []
                if name == "R" and projection != "physical":
                    expected = ((0, 0, 1, "A"),)
                elif name == "Z" and projection == "specialization":
                    expected = ((0, 0, 2, "A"),)
                else:
                    expected = ()
                for b in range(3 * s):
                    pt = (1 << b, 1, 1, 1, 1, 1)
                    got = model.eval_word(s, spelling, pt)
                    assert got == model.eval_word(s, expected, pt)
                    images.append(got[0])
                    if got != pt:
                        diffs.append(b)
                invalid = (1, 1, 1, 1, 0, 1)
                assert model.eval_word(s, spelling, invalid) == invalid
                row[projection] = {"basis_vectors": len(images), "changed_columns": diffs}
            checks.append({"s": s, "word": name, "evaluations": row})
    result = {
        "job": "j001", "model_sha256": hashlib.sha256(args.model.read_bytes()).hexdigest(),
        "python": platform.python_version(), "seed": None, "alphabet": 144,
        "words": {name: [model.SYMBOLS.index(a) for a in spelling]
                  for name, spelling in (("R", marker), ("Z", word))},
        "exact_linear_checks": checks,
        "scope": "Every active-axis column of two explicit linear words. No full-J setup.",
    }
    with tempfile.NamedTemporaryFile("w", prefix=".j001-", dir=args.output.parent, delete=False) as out:
        json.dump(result, out, indent=2)
        out.write("\n")
        tmp = out.name
    os.replace(tmp, args.output)
    print("j001 passed 30 complete active-axis linear-map checks")


if __name__ == "__main__":
    main()
