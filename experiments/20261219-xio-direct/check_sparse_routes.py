"""Unit checks for Q185 routing and Q186 parity lists, independent of parameters."""

import json
from collections import Counter
from itertools import combinations, product


def dot(x, y):
    return (x & y).bit_count() & 1


def split(x, j, m):
    # Number bits in the order of the routing, least significant first.
    return x & ((1 << j)-1), (x >> j) & 1, (x % (1 << m)) >> (j+1)


def layers(f, g, m, c, d, accept):
    out = []
    for j in range(m):
        forward = j < m//2
        k = j+1 if forward else m-j
        count = Counter()
        changes = Counter()
        for i in range(len(f)):
            x, y = (i, f[i]) if forward else (g[i], i)
            if x >> m != c or y >> m != d or not accept(x, y):
                continue
            prefix, b, _ = split(y, j, m)
            _, a, suffix = split(x, j, m)
            count[prefix, suffix] += 1
            changes[prefix, suffix] ^= a ^ b

        # Independently enumerate the actual completions in each context.
        seen = [set() for _ in range(1 << k)]
        for prefix, suffix in product(range(1 << j), range(1 << (m-j-1))):
            parity = 0
            completions = set()
            for h in range(1 << k):
                if forward:
                    x = (c << m) | (suffix << (j+1)) | (h ^ prefix)
                    y = f[x]
                else:
                    y = (d << m) | ((h ^ suffix) << j) | prefix
                    x = g[y]
                index = x if forward else y
                completions.add(index)
                seen[h].add(index)
                if (x >> m, y >> m) != (c, d) or not accept(x, y):
                    continue
                pre, b, _ = split(y, j, m)
                _, a, post = split(x, j, m)
                if (pre, post) == (prefix, suffix):
                    parity ^= a ^ b
            assert len(completions) == 1 << k
            assert parity == changes[prefix, suffix]
        assert all(len(s) == 1 << (m-1) for s in seen)
        out.append((count, changes))
    return out


def routes():
    words = isolated = collisions = conflicting = entries = 0
    for m in (2, 3, 4):
        n = m+2
        size = 1 << n
        for kind in range(3):
            f = [(5*x+3) % size for x in range(size)]
            g = [f.index(y) for y in range(size)]
            if kind:
                f = [y if x % 3 else 3 for x, y in enumerate(f)]
                g = [x if y % 5 else 0 for y, x in enumerate(g)]
            if kind > 1:
                g = [x if x % 2 == 0 else (x+3) % size for x in g]
            for mask, sign in ((0, 0), (11, 0), (19, 1),
                               (1+(1 << n), 1), (3+(5 << n), 0)):
                def accept(x, y):
                    return dot(mask, x | (y << n)) == sign

                for c, d in product(range(4), repeat=2):
                    switches = layers(f, g, m, c, d, accept)
                    result = []
                    for x, y in enumerate(f):
                        v = x
                        for j, (_, bits) in enumerate(switches):
                            pre, _, post = split(v, j, m)
                            if (v >> m) in (c, c ^ 1):
                                v ^= bits[pre, post] << j
                        result.append(v ^ ((c ^ d) << m))
                        entries += 1
                        if (x >> m, y >> m) != (c, d) or not accept(x, y):
                            continue
                        if g[y] != x:
                            conflicting += 1
                            continue
                        if all(count[split(y, j, m)[0], split(x, j, m)[2]] == 1
                               for j, (count, _) in enumerate(switches)):
                            assert result[-1] == y
                            isolated += 1
                        else:
                            collisions += 1
                    assert sorted(result) == list(range(size))
                    words += 1
    assert min(isolated, collisions, conflicting) > 0
    return {"permutations": words, "evaluations": entries, "isolated": isolated,
            "nonisolated": collisions, "forward_only": conflicting}


def parity_lists():
    # Three random masks on rows of three bits; test every tuple and guess.
    counts = {(i, j): Counter() for i, j in combinations(range(1, 8), 2)}
    reads = guesses = 0
    for base in product(range(8), repeat=3):
        bank = [0]
        for mask in base:
            bank += [a ^ mask for a in bank]
        for (i, j), table in counts.items():
            table[bank[i], bank[j]] += 1
        for row in range(8):
            c = sum(dot(row, mask) << i for i, mask in enumerate(base))
            for a in range(1, 8):
                assert dot(c, a) == dot(row, bank[a])
                for b in range(3):
                    reference = dot(row, bank[a] ^ (1 << b))
                    assert dot(c, a) ^ reference == (row >> b) & 1
                    reads += 1
            guesses += 1
    for table in counts.values():
        assert len(table) == 64 and set(table.values()) == {8}
    return {"true_guesses": guesses, "bit_reads": reads,
            "independent_pairs": len(counts)}


if __name__ == "__main__":
    print(json.dumps({"routes": routes(), "list": parity_lists()},
                     sort_keys=True, indent=2))
