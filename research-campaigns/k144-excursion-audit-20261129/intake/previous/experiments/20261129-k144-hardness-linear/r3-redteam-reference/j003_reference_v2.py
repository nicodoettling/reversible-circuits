"""Independent finite checks for the blind current compiler and cycle-walk cards."""
import argparse
import hashlib
import itertools
import json
import math
import os
import platform
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def check_first_returns():
    rows = []
    for size in range(1, 8):
        for marked in range(1, size + 1):
            joint = Counter()
            for permutation in itertools.permutations(range(size)):
                point, steps = 0, 0
                while True:
                    point = permutation[point]
                    steps += 1
                    if point < marked:
                        break
                joint[steps, point] += 1
            trials = math.factorial(size)
            for delay in range(1, size - marked + 2):
                assert len({joint[delay, y] for y in range(marked)}) == 1
            for cap in range(size + 1):
                misses = sum(v for (delay, _), v in joint.items() if delay > cap)
                expected = Fraction(math.perm(size - marked, cap), math.perm(size, cap))
                assert Fraction(misses, trials) == expected
            rows.append({"n": size, "h": marked, "permutations": trials,
                         "delay_counts": [sum(joint[i, j] for j in range(marked))
                                          for i in range(1, size - marked + 2)]})
    return rows


def frozen(edges):
    return tuple(sorted((e, count) for e, count in edges.items() if count))


def arborescences(root, vertices, counts):
    others = sorted(vertices - {root})
    exits = [[(v, n) for (start, _, v), n in counts.items()
              if start == u and v != u and n] for u in others]
    total = 0
    for choice in itertools.product(*exits):
        parent = dict(zip(others, (v for v, _ in choice)))
        for vertex in others:
            seen = set()
            while vertex != root and vertex not in seen:
                seen.add(vertex)
                vertex = parent[vertex]
            if vertex != root:
                break
        else:
            total += math.prod(n for _, n in choice)
    return total


def count_residual(start, root, counts):
    if not counts:
        return int(start == root)
    incoming, outgoing = Counter(), Counter()
    for (u, _, v), n in counts.items():
        if n:
            incoming[v] += n
            outgoing[u] += n
    vertices = set(incoming) | set(outgoing) | {start, root}
    if any(outgoing[v] - incoming[v] != int(v == start) - int(v == root)
           for v in vertices):
        return 0
    augmented_out = {v: outgoing[v] + int(v == root) for v in vertices}
    if any(degree == 0 for degree in augmented_out.values()):
        return 0
    tau = arborescences(root, vertices, counts)
    numerator = tau * math.prod(math.factorial(d - 1) for d in augmented_out.values())
    denominator = math.prod(math.factorial(v) for v in counts.values())
    assert numerator % denominator == 0
    return numerator // denominator


def euler_case(name, transition, root, labels, length):
    tours = defaultdict(list)
    for word in itertools.product(range(labels), repeat=length):
        state, path = root, []
        for tag in word:
            nxt = transition(state, tag)
            path.append((state, tag, nxt))
            state = nxt
        if state == root:
            tours[frozen(Counter(path))].append(tuple(path))
    prefixes = 0
    for full_key, paths in tours.items():
        expected = Counter(prefix for path in paths
                           for prefix in (path[:i] for i in range(length + 1)))
        for prefix, multiplicity in expected.items():
            counts = Counter(dict(full_key))
            counts.subtract(prefix)
            remaining = +counts
            start = prefix[-1][2] if prefix else root
            assert count_residual(start, root, remaining) == multiplicity
        prefixes += len(expected)
    return {"model": name, "length": length, "return_words": sum(map(len, tours.values())),
            "currents": len(tours), "prefix_counts_checked": prefixes,
            "maximum_current_fiber": max(map(len, tours.values()), default=0)}


def check_euler():
    def s3(state, tag):
        i, j = ((0, 1), (0, 2), (1, 2))[tag]
        result = list(state)
        result[i], result[j] = result[j], result[i]
        return tuple(result)
    return ([euler_case("S3 three transpositions", s3, (0, 1, 2), 3, m)
             for m in (0, 2, 4, 6)]
            + [euler_case("C2 two identity and two flip tags", lambda x, a: x ^ (a // 2),
                          0, 4, m) for m in (0, 1, 2, 3, 4, 5)])


def bracket(x, y):
    return x + y + x[::-1] + y[::-1]


def shear(axis, i, j, expression):
    if isinstance(expression, str):
        return ((axis, i, j, expression),)
    other = 3 - i - j
    return bracket(shear(axis, i, other, expression[0]),
                   shear(axis, other, j, expression[1]))


def triangle():
    def difference(h, i, j, t, r):
        p = ("B", "A")
        head = shear(h, i, j, ((p, "G"), p))
        return bracket(head, shear(t, 0, r, "I"))
    a = difference(0, 0, 1, 1, 1)
    b = difference(1, 1, 2, 2, 1)
    c = difference(0, 0, 1, 2, 2)
    f = difference(2, 2, 1, 1, 2)
    return bracket(a, b) + bracket(c, f)


def fold_seed(word):
    n = len(word)
    parent = list(range(n))

    def rep(u):
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        return u

    letters = [(i, a, (i + 1) % n) for i, a in enumerate(word)]
    support = letters + [(v, a, u) for u, a, v in letters]
    while True:
        changed = False
        targets = {}
        for u, a, v in support:
            key = rep(u), a
            first = targets.setdefault(key, v)
            left, right = rep(first), rep(v)
            if left != right:
                parent[right] = left
                changed = True
        if not changed:
            break
    return rep(0), {(rep(u), a): rep(v) for u, a, v in support}


def check_phantom():
    word = triangle()
    assert len(word) == 464 and all(n % 2 == 0 for n in Counter(word).values())
    root, support = fold_seed(word)
    original = set(support.values()) | {root}
    next_unused = max(original) + 1
    a, b, c = ((5, i, j, "I") for i, j in ((0, 1), (1, 2), (0, 2)))
    relator = (a, b, a, b, c)
    path = [root]
    for tag in relator:
        u = path[-1]
        assert (u, tag) not in support
        v = next_unused
        next_unused += 1
        support[u, tag] = v
        support[v, tag] = u
        path.append(v)
    assert len(set(path)) == 6
    for inp in range(8):
        out = inp
        for _, i, j, _ in reversed(relator):
            out ^= ((out >> j) & 1) << i
        assert inp == out
    return {"triangle_length": len(word), "initial_folded_vertices": len(original),
            "new_distinct_vertices": len(path) - 1,
            "phantom_position_differs_from_root": path[-1] != root,
            "binary_constant_relator_truth_table_size": 8}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {"python": platform.python_version(),
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "seed": None, "cycle_walk": check_first_returns(),
              "euler": check_euler(), "phantom": check_phantom()}
    data = json.dumps(result, indent=2, sort_keys=True) + "\n"
    temp = args.output.with_suffix(".pending")
    with temp.open("x", encoding="utf-8") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    if args.output.exists():
        raise FileExistsError(args.output)
    os.replace(temp, args.output)
    print(json.dumps({"rows": len(result["cycle_walk"]) + len(result["euler"]),
                      "output_sha256": hashlib.sha256(data.encode()).hexdigest(),
                      "phantom": result["phantom"]}, sort_keys=True))


if __name__ == "__main__":
    main()
