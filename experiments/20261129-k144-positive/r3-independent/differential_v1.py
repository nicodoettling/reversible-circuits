"""Post-exposure differential check against the blind mixed-axis reference."""

import hashlib
import itertools
import json
from pathlib import Path
import sys

from mixed_reference_v1 import SYMBOLS as FOUR_SYMBOLS
from mixed_reference_v1 import cube_evaluate

HERE = Path(__file__).resolve().parent
AUTHOR = HERE.parent / "coordinator"
sys.path.insert(0, str(AUTHOR))
import column_decision_v1 as tested
import sampler_v1 as sampler


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def literal(word):
    return tuple(tested.SYMBOLS.index(FOUR_SYMBOLS[k]) for k in word)


def check_all_slices(ref):
    counts = []
    for cuberef in ref["cube"]:
        s = cuberef["s"]
        for level in cuberef["levels"]:
            m = level["m"]
            positives = set(level["returns"])
            assert not level["unknown"]
            for letters in itertools.product(FOUR_SYMBOLS, repeat=m):
                word = "".join(letters)
                assert tested.identity(s, literal(word)) == (word in positives), (s, word)
            counts.append((s, m, 4**m, len(positives)))
    return counts


def check_pinned():
    s = 15
    cases = []
    for word, offsets in (("XY", (2, 2)), ("XYXY", (1, 1)), ("XYXY", (2, 2))):
        point = (1, 1, 1, 1, 2**s + offsets[0], 2**s + offsets[1])
        moved = cube_evaluate(word, offsets) != offsets
        formula = tested.trajectory(s, literal(word), point=point)
        sat = tested.satisfiable(formula)
        assert sat == moved, (word, offsets, sat)
        cases.append(dict(word=word, offsets=offsets, sat=sat, vars=len(formula.columns) - 2,
                          clauses=len(formula.clauses)))
    return cases


def check_dp():
    clauses = ((2,), (-2,), (3,), (-3,), (2, 3), (2, -3), (-2, 3), (-2, -3))
    count_sat = 0
    for mask in range(2**len(clauses)):
        formula = tested.Formula()
        assert [formula.var(c) for c in (0, 1)] == [2, 3]
        selected = [c for i, c in enumerate(clauses) if mask & (1 << i)]
        for c in selected:
            formula.require(*c)
        possible = any(all(any((lit > 0) == bits[abs(lit) - 2] for lit in c)
                           for c in selected) for bits in itertools.product((False, True), repeat=2))
        assert tested.satisfiable(formula) == possible
        count_sat += int(possible)
    cycles = []
    for n in (5, 6, 15, 16):
        formula = tested.Formula()
        nodes = [formula.var(i) for i in range(n)]
        for i, a in enumerate(nodes):
            b = nodes[(i + 1) % n]
            formula.require(a, b)
            formula.require(-a, -b)
        sat = tested.satisfiable(formula)
        assert sat == (n % 2 == 0)
        cycles.append((n, sat))
    return dict(two_var_formulas=256, two_var_sat=count_sat, no_units_cycles=cycles)


def check_sampler():
    s = 15
    m = sampler.length(s)
    assert m == 4 and sampler.length(16) == 6 and sampler.length(31) == 6
    size = 144**m
    width = (size - 1).bit_length()
    target = literal("PXPX")
    bad = literal("XYXY")

    def encode(w):
        v = 0
        for d in w:
            v = 144 * v + d
        return v

    cases = []
    for tape in ([encode(target)], [size, encode(bad), encode(target)]):
        requested = []

        def bits(b):
            assert b == width
            requested.append(b)
            return tape[len(requested) - 1]

        assert sampler.sample(s, bits) == target
        assert len(requested) == len(tape)
        cases.append(len(requested))
    failures = 0

    def out_of_range(b):
        nonlocal failures
        assert b == width
        failures += 1
        return size

    assert sampler.sample(s, out_of_range) == (0,) * m
    assert failures == 2 * (18 * s) * 144**(m // 2)
    return dict(width=width, size=size, attempts_until_success=cases,
                fallback_rejected_proposals=failures)


def main():
    shas = {p.name: digest(p) for p in (
        AUTHOR / "sampler_v1.py", AUTHOR / "column_decision_v1.py",
        HERE / "mixed_reference_v1.py", HERE / "mixed-reference-raw-v1.json",
        Path(__file__),
    )}
    expected = {
        "column_decision_v1.py": "4b3925e768885040477da4b7c31244e4b7ff7f6cae418139462679ed9da7a2ba",
        "sampler_v1.py": "c3e3dbd155a05d99962e7b36f09a8a8cecd810e7fea4f956f60e653c9c9a5eb2",
        "mixed_reference_v1.py": "5e49c4760b3ae994ed38dd1000883d6f7b501f42b1a4f624a4abb305b423d4f1",
        "mixed-reference-raw-v1.json": "372e3375b778b1a34e4c002bd51a59b8b6b01b9d60f5350a97e0ae6a2e26dc6e",
    }
    assert all(shas[k] == v for k, v in expected.items())
    raw = json.loads((HERE / "mixed-reference-raw-v1.json").read_text())
    print(json.dumps(dict(source_sha256=shas, slices=check_all_slices(raw),
                          pinned=check_pinned(), dp=check_dp(), sampler=check_sampler(),
                          python=sys.version, seed=None), indent=2))


if __name__ == "__main__":
    main()
