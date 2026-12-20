"""Small exact checks for Q9's formula, shared coefficients, and list edits."""

from collections import Counter
import json


def bit(x, j):
    return (x >> j) & 1


def records_for(table, inputs, coins):
    a = bit(inputs ^ coins, 0)
    b = bit(inputs ^ coins, 1)
    root = bit(coins, 2)

    def left(x, y):
        return bit(coins, 3 + x * 2 + y)

    def right(y, x):
        return bit(coins, 7 + y * 2 + x)

    edges = tuple(
        bit(table, i ^ (coins & 3)) ^ root
        ^ left(i & 1, i >> 1) ^ right(i >> 1, i & 1)
        for i in range(4)
    )
    return (a, left(a, 0), left(a, 1)), (b, right(b, 0), right(b, 1)), root, edges


def gate_encoding():
    laws = {}
    count = 0
    for table in range(16):
        for inputs in range(4):
            answer = bit(table, inputs)
            records = Counter()
            # Three masks and four two-bit strings.
            for coins in range(1 << 11):
                record = records_for(table, inputs, coins)
                first, second, mask, rows = record
                a, b = first[0], second[0]
                recovered = rows[a + 2 * b] ^ mask ^ first[1 + b] ^ second[1 + a]
                assert recovered == answer
                records[record] += 1
                count += 1
            if answer in laws:
                assert laws[answer] == records
            else:
                laws[answer] = records
    return {"encodings": count, "distinct_per_bit": [len(laws[i]) for i in range(2)]}


def product(a, b):
    # Monomial masks are squarefree; identical terms cancel over F2.
    result = set()
    for x in a:
        for y in b:
            result ^= {x | y}
    return result


def scalar(row, vector):
    return (row & vector).bit_count() & 1


def times(rows, vector):
    return sum(scalar(row, vector) << i for i, row in enumerate(rows))


def common_matrix():
    # Coordinates are two private bits, a heavy bit and two linear variables.
    # Eight output locations use the heavy bit; one light seed bit is unused.
    a = [1, 2, 3, 0, 3]
    w = [3, 1, 0, 2, 2, 1, 3, 0]
    uses = [0, 1, 2, 3, 2, 1, 0, 3]
    fanout = [uses.count(t) for t in range(len(a))]
    columns = []
    for j, t in enumerate(uses):
        linear = {1 << (l + 3) for l in range(2) if bit(a[t], l)}
        private = {1 << (j & 1)}
        columns.append({4} ^ product(linear, private) ^ ({0} if bit(j, 2) else set()))
    replacements = rows = 0
    for u in range(32):
        eval_monomial = [int(u & m == m) for m in range(32)]
        row = sum((sum(eval_monomial[m] for m in c) % 2) << j
                  for j, c in enumerate(columns))
        for flips in range(32):
            seed = times(a, u >> 3) ^ flips
            wanted = sum(
                (bit(u, 2) ^ (bit(u, j & 1) & bit(seed, t)) ^ bit(j, 2)) << j
                for j, t in enumerate(uses)
            )
            ordinary_list = wanted ^ row
            assert ordinary_list.bit_count() <= sum(
                fanout[l] * bit(flips, l) for l in range(len(a))
            )
            rows += 1
            for theta in range(4):
                signal = times(w, theta)
                for other_list in range(256):
                    pad = wanted ^ signal ^ other_list
                    assert row ^ signal ^ pad == ordinary_list ^ other_list
                    assert row ^ ordinary_list == signal ^ pad ^ other_list == wanted
                    replacements += 1
    return {"light_fanout": fanout, "rows": rows, "replacements": replacements}


if __name__ == "__main__":
    print(json.dumps({"gate": gate_encoding(), "matrix": common_matrix()}, indent=2))
