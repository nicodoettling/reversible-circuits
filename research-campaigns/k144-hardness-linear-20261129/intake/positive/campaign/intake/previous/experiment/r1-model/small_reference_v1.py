"""Certify the complete K144/s=15 bridge through length four.

A partition from universal product identities is a lower bound on equality.
Point witnesses separate its representatives. A successful run closes both
directions without enumerating permutations of N points.
"""

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from k144_v1 import SYMBOLS, apply, apply_label, eval_word, matrix_image


def certified_zero_product(s, left, right):
    # The selected constant A has square zero. All other cases use
    # only the elementary block supports and do not rely on nonvanishing.
    return left == right == "A"


def certified_commute(s, first, second):
    h, i, j, c = first
    t, k, ell, d = second
    if h != t:
        return c != "G" and d != "G"
    return (
        (j != k or certified_zero_product(s, c, d))
        and (ell != i or certified_zero_product(s, d, c))
    )


def formal_key(s, left, right):
    if left == right:
        return ("identity",)
    if left > right and certified_commute(s, SYMBOLS[left], SYMBOLS[right]):
        return ("pair", right, left)
    return ("pair", left, right)


def point_from_seed(s, index):
    side = (1 << (3 * s)) - 1
    digits = []
    for axis in range(6):
        seed = f"K144-model-v1/probe/{s}/{index}/{axis}".encode("ascii")
        number = int.from_bytes(hashlib.shake_256(seed).digest((3 * s + 7) // 8), "big")
        digits.append(1 + number % side)
    return tuple(digits)


def candidate_classes(s):
    representatives = {}
    counts = Counter()
    for a in range(len(SYMBOLS)):
        for b in range(len(SYMBOLS)):
            key = formal_key(s, a, b)
            representatives.setdefault(key, (a, b))
            counts[key] += 1
    for a in range(len(SYMBOLS)):
        representatives[("single", a)] = (a,)
    return representatives, counts


def separate(s, representatives):
    pending = [list(representatives)]
    refinements = []
    probes = []
    for index in range(96):
        if not pending:
            break
        point = point_from_seed(s, index)
        probes.append(point)
        singles = [apply(s, symbol, point) for symbol in SYMBOLS]
        remaining = []
        for group in pending:
            parts = defaultdict(list)
            for key in group:
                representative = representatives[key]
                end = singles[representative[-1]]
                if len(representative) == 2:
                    end = apply(s, SYMBOLS[representative[0]], end)
                parts[end].append(key)
            remaining.extend(part for part in parts.values() if len(part) > 1)
        pending = remaining
        refinements.append({
            "probe": index,
            "remaining_nonsingleton_blocks": len(pending),
            "remaining_representatives": sum(map(len, pending)),
        })
    return probes, refinements, pending


def additional_checks(s, probes):
    all_ones = (1,) * 6
    side = (1 << (3 * s)) - 1
    boundary = ((side,) * 6, all_ones, (0,) + all_ones[1:])
    point_count = 0
    for point in tuple(probes) + boundary:
        packed = sum(x << (3 * s * h) for h, x in enumerate(point))
        for symbol in SYMBOLS:
            end = apply(s, symbol, point)
            assert apply(s, symbol, end) == point
            assert apply_label(s, symbol, packed) == sum(
                x << (3 * s * h) for h, x in enumerate(end)
            )
            if 0 in point:
                assert end == point
            else:
                assert 0 not in end
            point_count += 1
        for h in range(6):
            x, y, z = (h, 0, 1, "I"), (h, 1, 2, "I"), (h, 0, 2, "I")
            assert eval_word(s, (x, y, x, y, z), point) == point

    # Independent bit-by-bit G arithmetic on boundary bit positions.
    rank = (side ** 5) - 1
    for column in range(s):
        expected = sum(((rank >> (r * s + column)) & 1) << r for r in range(s))
        assert matrix_image(s, "G", 1 << column, rank) == expected
    assert (side ** 6).bit_length() == 18 * s
    return point_count


def run(s):
    representatives, counts = candidate_classes(s)
    probes, refinements, pending = separate(s, representatives)
    checked = additional_checks(s, probes)
    output = {
        "model": "K144 v1", "s": s, "lambda": 18 * s, "alphabet": len(SYMBOLS),
        "seed_scheme": "SHAKE256; exact witness lists; no stochastic inference",
        "probes": probes, "refinements": refinements,
        "checked_involutions_and_packed_labels": checked,
        "unseparated_examples": [b[:6] for b in pending[:16]],
        "pair_classes_from_universal_certificates": len(counts),
        "universal_pair_class_size_histogram": dict(sorted(Counter(counts.values()).items())),
    }
    if pending:
        output["verdict"] = "inconclusive"
        return output
    output["verdict"] = "exact"
    output["bridge_counts"] = [1, 0, counts[("identity",)], 0,
                                sum(n * n for n in counts.values())]
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--s", type=int, default=15, choices=(15, 16, 30))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    result = run(args.s)
    temp = args.output.with_suffix(args.output.suffix + ".tmp")
    temp.write_text(json.dumps(result, indent=2) + "\n")
    temp.replace(args.output)
    print(result["verdict"], "refinement steps", len(result["refinements"]))
