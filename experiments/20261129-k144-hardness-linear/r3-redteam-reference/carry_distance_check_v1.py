"""Finite checks of the native carry-support packing. No external dependencies."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "coordinator"))
sys.path.insert(0, str(HERE.parent / "r2-distributional-construction"))
import carry_v1
import ring_sweep_v1 as ring

lit = carry_v1.lit


def components(s, g, z):
    selector = lit.shear(0, 1, 2, (("B", ("A", "B")), (("G", "B"), "A")))
    residual = lit.comm(ring.sweep(5, 0, 2, 1 << g), lit.shear(5, 2, 1, ("B", "A")))
    gate = lit.comm(selector, residual)
    return residual, lit.comm(ring.sweep(0, 0, 1, z), gate)


def physical_prediction(s, g, z, point):
    base = (1 << (3 * s)) - 1
    rank = 0
    for field in point[1:]:
        rank = rank * base + field - 1
    lower = point[5]
    row = s - g
    changed = lower ^ ((((lower >> s) & 1) << row))
    active = ((rank ^ (rank + changed - lower)) >> s) & 1
    active &= (point[0] >> (2 * s)) & 1
    vector = sum(((z >> j) & 1) << ((-j) % s) for j in range(s))
    return (point[0] ^ (vector if active else 0),) + point[1:], active


def cases(s, g):
    modulus = 1 << (s + 1)
    base = (1 << (3 * s)) - 1
    row = s - g
    for bit in (0, 1):
        last = (1 << s) + (bit << row) + 1
        for q in range(1 << (g + 1)):
            wanted = q << row
            prior = ((wanted - (last - 1)) * pow(base, -1, modulus)) % modulus
            yield bit, q, (1 << (2 * s), 1, 1, 1, 1 + prior, last)


def run(s, g, n):
    masks = (0, 1, (1 << (n-1)) | 1, (1 << n) - 1)
    words = {z: components(s, g, z)[1] for z in masks}
    counts = [0, 0]
    evaluation_count = 0
    seen = set()
    for bit, q, point in cases(s, g):
        expected, active = physical_prediction(s, g, masks[-1], point)
        counts[bit] += active
        digest = (bit, active)
        if digest in seen and q % 13:
            continue
        seen.add(digest)
        for z, word in words.items():
            expected, _ = physical_prediction(s, g, z, point)
            if carry_v1.c.apply_point(s, word, point) != expected:
                raise AssertionError((s, g, n, z, point))
            evaluation_count += 1
    if counts != [2, 2] or len(seen) != 4:
        raise AssertionError(("wrong residue count", counts, seen))
    for seed in (31, 877):
        rng = random.Random(seed + 101 * s + g)
        for _ in range(8):
            p = tuple(rng.randrange(1, 1 << (3 * s)) for _ in range(6))
            for z, word in words.items():
                if carry_v1.c.apply_point(s, word, p) != physical_prediction(s, g, z, p)[0]:
                    raise AssertionError(("random mismatch", s, g, n, z, seed))
                evaluation_count += 1
    return {"s": s, "g": g, "n": n, "residues_per_source_orientation": 1 << (g+1),
            "active_per_orientation": counts, "raw_lengths": [len(words[z]) for z in masks],
            "masks": masks, "full_point_evaluations": evaluation_count}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    report = {"python": platform.python_version(), "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "seeds": [31, 877], "rows": [run(s, g, n) for s, g, n in
              [(15, 1, 4), (15, 3, 8), (19, 5, 8), (33, 7, 12)]]}
    temp = args.output.with_name("." + args.output.name + ".pending")
    with temp.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    os.replace(temp, args.output)
