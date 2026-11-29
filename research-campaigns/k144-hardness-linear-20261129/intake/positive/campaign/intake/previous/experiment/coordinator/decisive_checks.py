"""Independent finite checks for the projection bound and joint escape law."""
import argparse
import hashlib
import json
import random
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product
from pathlib import Path
from tempfile import NamedTemporaryFile
import sys

from escape_control import CYCLE, SYMBOLS, deletion_chunks, projected_stack, sample

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "r1-model"))
from k144_v1 import eval_word

ROOTS = tuple((i, j) for i in range(3) for j in range(3) if i != j)
GENERATORS = tuple((0, i, j, "I") for i, j in ROOTS)


def act_on_three(word, vector):
    for _, i, j, _ in reversed(word):
        vector ^= ((vector >> j) & 1) << i
    return vector


def subset_bridge():
    """All six I gates of axis zero, conditioned to use only those labels."""
    data = []
    for half in range(5):
        buckets = defaultdict(list)
        for word in product(GENERATORS, repeat=half):
            key = tuple(act_on_three(word, x) for x in (1, 2, 4))
            buckets[key].append(word)
        counts = Counter()
        for words in buckets.values():
            for left in words:
                for right in words:
                    counts[len(projected_stack(left + right[::-1]))] += 1
        total = sum(counts.values())
        if 2 * half >= 6:
            residual = 3 - 6**6 * (1 - Fraction(counts[0], total))
            assert residual <= 0 or residual**2 <= 8
        data.append({"m": 2 * half, "returns": total,
                     "free_reduced_length_counts": dict(sorted(counts.items()))})
    for i, j in CYCLE:
        word = ((0, i, j, "I"), (0, j, i, "I")) * 3
        assert all(act_on_three(word, x) == x for x in range(8))
        assert projected_stack(word) == ((i, j),)
    return data


def commute(a, b):
    return a != b and a[1] != b[2] and b[1] != a[2]


def short_model_neutral(word):
    current = list(word)
    while current:
        pair = None
        for i, a in enumerate(current):
            for j in range(i + 1, len(current)):
                if current[j] == a:
                    pair = (i, j)
                    break
                if not commute(a, current[j]):
                    break
            if pair is not None:
                break
        if pair is None:
            return False
        del current[pair[1]]
        del current[pair[0]]
    return True


def closure_reference():
    levels = [{()}]
    rows = []
    for n in (2, 4, 6):
        reached = set()
        for word in levels[-1]:
            for i in range(n - 1):
                for a in GENERATORS:
                    reached.add(word[:i] + (a, a) + word[i:])
        queue = deque(reached)
        while queue:
            word = queue.popleft()
            for i, (a, b) in enumerate(zip(word, word[1:])):
                if commute(a, b):
                    other = word[:i] + (b, a) + word[i + 2:]
                    if other not in reached:
                        reached.add(other)
                        queue.append(other)
        levels.append(reached)
        reduced = {word for word in product(GENERATORS, repeat=n)
                   if short_model_neutral(word)}
        assert reached == reduced
        assert all(not projected_stack(word) for word in reached)
        rows.append({"m": n, "literal_words_checked": 6**n,
                     "short_model_returns": len(reached)})
    return rows


def joint_tapes():
    rows = []
    for s, m in ((15, 0), (15, 540), (81, 2888), (100, 3600)):
        for seed in (821, 1447, 20261128):
            rng = random.Random(seed)
            word = sample(s, m, rng.getrandbits)
            assert len(word) == m and (not m or word[:2] == [SYMBOLS[0]] * 2)
            side = 2**(3*s) - 1
            points = [tuple(rng.randint(1, side) for _ in range(6)),
                      (1, 2, 3, 4, 5, 6)]
            assert all(eval_word(s, word, p) == p for p in points)
            counts = Counter(word)
            support = sum(n % 2 for n in counts.values())
            assert support % 2 == 0
            rows.append({"s": s, "m": m, "seed": seed,
                         "word_sha256": hashlib.sha256(bytes(SYMBOLS.index(a) for a in word)).hexdigest(),
                         "odd_count_labels": support,
                         "free_stack_length": len(projected_stack(word)),
                         "point_returns": len(points)})
    return rows


def historical():
    # Crossing paired labels in U1-A's Q need not give an identity.
    def swap_word(word):
        points = list(range(3))
        for i, j in word:
            points[i], points[j] = points[j], points[i]
        return points
    q_word = [(0, 1), (1, 2)] * 2
    assert swap_word(q_word) != [0, 1, 2]
    # Two calls sharing a fair finite bank of size t do not have iid bits
    # after averaging the bank. A balanced bank is an exact exception.
    bank_rows = []
    for t in (2, 3, 4):
        equal = sum(Fraction(bank.count(0)**2 + bank.count(1)**2, t*t)
                    for bank in product((0, 1), repeat=t)) / (2**t)
        assert equal - Fraction(1, 2) == Fraction(1, 2*t)
        bank_rows.append({"t": t, "advantage": str(equal - Fraction(1, 2))})
    assert Fraction(1**2 + 1**2, 2**2) == Fraction(1, 2)
    # U1-B directed-ball counterexample and U1-B5 diameter converse.
    assert min(i for i in (1, 2, 3, 4) if i % 3 == 0) == 3
    for m in (2, 4, 6, 8):
        assert all((sum(w) == 0) == (sum(w) % (m + 1) == 0)
                   for n in range(m + 1) for w in product((-1, 1), repeat=n))
    # CP-1: marginal lightness cannot be multiplied after conditioning.
    posterior_A = Fraction(21, 2200) / Fraction(10, 11)
    assert posterior_A == Fraction(21, 2000) > Fraction(1, 10)**2
    assert Fraction(21, 221) < Fraction(1, 10)
    return {"crossed_pair_image": swap_word(q_word), "bank": bank_rows,
            "balanced_bank_advantage": "0", "first_directed_difference": 3,
            "diameter_converse_cases": [2, 4, 6, 8],
            "cached_prefix": [str(posterior_A), "21/221"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    out = parser.parse_args().output
    if out.exists():
        raise FileExistsError(out)
    result = {"six_I_conditional_bridge": subset_bridge(),
              "known_presentation": closure_reference(),
              "joint_tapes": joint_tapes(), "historical": historical()}
    with NamedTemporaryFile("w", dir=out.parent, delete=False) as f:
        json.dump(result, f, indent=2)
        f.write("\n")
    Path(f.name).replace(out)
    print("passed projection, rewriting, joint tapes, historical checks")


if __name__ == "__main__":
    main()
