"""Exact nonauthor E1 checks: matching fibers and the concrete deleted relators."""

import argparse
import json
from collections import defaultdict
from itertools import product
from pathlib import Path

from k144_v1 import SYMBOLS, eval_word


ID = (0, 1, 2)
LABELS = ((1, 0, 2), (1, 0, 2), (0, 2, 1))
MENU = {(0, 0), (0, 1)}


def evaluate(word, erased=None):
    p = ID
    for index in reversed(word):
        if index != erased:
            p = tuple(LABELS[index][y] for y in p)
    return p


def enumerate_cover(m):
    blocks = m // 2
    if blocks % 2 == 0:
        blocks -= 1
    cover = no_hit = successes = errors = 0
    grouped = defaultdict(lambda: [0, 0, 0])
    for word in product(range(3), repeat=m):
        if evaluate(word) != ID:
            continue
        cover += 1
        for j in range(blocks):
            if word[2*j:2*j+2] in MENU:
                break
        else:
            no_hit += 1
            continue
        prefix, suffix = word[:2*j], word[2*j+2:]
        projected = evaluate(word, erased=0)
        inverse_image = evaluate(suffix, erased=0).index(0)
        certified = projected[inverse_image] != inverse_image
        errors += bool(certified and projected == ID)
        successes += bool(certified)
        data = grouped[j, prefix, suffix]
        data[0] += 1
        data[1] += int(certified)
        data[2] += int(projected[0] != 0)

    assert all(size == 2 and good >= 1 for size, good, ordinary in grouped.values())
    assert errors == 0
    assert no_hit * 9**blocks <= cover * 7**blocks
    assert 2 * successes >= cover - no_hit
    return {"m": m, "true_returns": cover, "k": blocks, "no_first_hit": no_hit,
            "fiber_count": len(grouped), "aligned_certificates": successes,
            "unaligned_fibers_missing_both_options": sum(row[2] == 0 for row in grouped.values()),
            "false_positives": errors}


def comm(left, right):
    return left + right + left[::-1] + right[::-1]


def chunks(s, a):
    h, i, j, c = a
    k = 3 - i - j
    x, y = (h, i, k, c), (h, k, j, "I")
    # A separately chosen I-relator on the next axis.
    z, u, v = ((h+1)%6, 0, 2, "I"), ((h+1)%6, 0, 1, "I"), ((h+1)%6, 1, 2, "I")
    word = comm((x,), (y,)) + (a,) + comm((u,), (v,)) + (z,)
    words = []
    for t in range(3):
        assert len(word) == 12 * 4**t - 2
        words.append(word)
        word = comm(comm(word, ((h, j, k, "B"),)), ((h, k, j, "I"),))
    return words


def image_unit(s, c, original_col, t):
    shifted_col = (original_col - t) % s
    if c == "I":
        return 1 << shifted_col
    if c == "A":
        return 2 if shifted_col == 0 else 0
    if c == "B":
        return 1 << ((shifted_col - 1) % s)
    if c == "G":
        return int(shifted_col == 0)  # rank-one line gives E00
    raise ValueError(c)


def check_k144(s=15):
    trials = 0
    all_sizes = set()
    for a in SYMBOLS:
        h, i, j, c = a
        words = chunks(s, a)
        core = [1] * 6
        others = [t for t in range(6) if t != h]
        core[others[-1]] = 2
        profiles = [[] for _ in words]
        for col in range(s):
            core[h] = 1 << (j * s + col)
            point = tuple(core)
            for t, word in enumerate(words):
                assert eval_word(s, word, point) == point
                cut = tuple(letter for letter in word if letter != a)
                end = eval_word(s, cut, point)
                delta = image_unit(s, c, col, t)
                expected = list(point)
                expected[h] ^= delta << (i*s)
                assert tuple(expected) == end
                profiles[t].append(delta)
                trials += 1
        menu_actions = set()
        for mask in range(8):
            action = [0] * s
            for t in range(3):
                if (mask >> t) & 1:
                    for col in range(s):
                        action[col] ^= profiles[t][col]
            menu_actions.add(tuple(action))
        all_sizes.add(len(menu_actions))
    assert all_sizes == {8}
    return {"s": s, "d": 3, "symbols": len(SYMBOLS),
            "checked_literal_true_and_projected_chunk_points": trials,
            "distinct_menu_actions_per_symbol": list(all_sizes)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    output = parser.parse_args().output
    if output.exists():
        raise FileExistsError(output)
    data = {"first_hit_exhaustive": [enumerate_cover(m) for m in (2, 4, 6, 8, 10)],
            "K144_literal_chunks": check_k144(), "verdict": "passed"}
    assert data["first_hit_exhaustive"][2]["unaligned_fibers_missing_both_options"] > 0
    temp = output.with_suffix(output.suffix+".tmp")
    temp.write_text(json.dumps(data, indent=2)+"\n")
    temp.replace(output)
    print(data["verdict"], data["K144_literal_chunks"]["checked_literal_true_and_projected_chunk_points"], "K144 checks")


if __name__ == "__main__":
    main()
