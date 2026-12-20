"""Q34: all assignments of six varying literal positions on a fixed DAG."""

import json
from collections import Counter
from itertools import product


N = 32
ONE = (1 << N) - 1
EDGES = ((0, 1), (0, 2), (1, 3), (2, 3), (1, 4), (2, 4),
         (3, 4), (3, 5), (4, 5), (0, 5))
LITS = [sum(((x >> i) & 1) << x for x in range(N)) for i in range(5)]


def test(variables, counts):
    # H consists of the low four bits. Some edges read outside H.
    idx = variables + (4, 2, 4, 0)
    guard = [LITS[q] ^ (ONE if e % 2 else 0) for e, q in enumerate(idx)]
    maxima = [[0]*4 for _ in range(6)]
    for e, (u, v) in enumerate(EDGES):
        for i in range(4):
            maxima[v][i] = max(maxima[v][i], maxima[u][i] + (idx[e] == i))
    band = [sum(row)//2 for row in maxima]
    assert all(band[u] <= band[v] for u, v in EDGES)
    counts["skipped_bands"] += sum(band[v] > band[u]+1 for u, v in EDGES)

    # Reachability truth tables and unions of all possible tested positions.
    reach = [[0]*6 for _ in range(6)]
    uses = [[0]*6 for _ in range(6)]
    for start in range(6):
        reach[start][start] = ONE
        for e, (u, v) in enumerate(EDGES):
            if (start == u or uses[start][u]) and band[v] == band[start]:
                reach[start][v] |= reach[start][u] & guard[e]
                uses[start][v] |= uses[start][u] | (1 << idx[e])

    # Enumerate crossing-edge lists without enumerating paths inside bands.
    def lists(start):
        if band[start] == band[5]:
            assert (uses[start][5] & 15).bit_count() < 2
            yield reach[start][5]
            return
        for e, (u, v) in enumerate(EDGES):
            if not (band[start] == band[u] < band[v]):
                continue
            if u != start and not uses[start][u]:
                continue
            support = (uses[start][u] | (1 << idx[e])) & 15
            assert support.bit_count() <= 2
            counts["interval_guards"] += 1
            for tail in lists(v):
                yield reach[start][u] & guard[e] & tail

    transcripts = list(lists(0))
    counts["graphs"] += 1
    counts["lists"] += len(transcripts)
    for x in range(N):
        # Direct pointwise path counts, without any progress labels.
        paths = [1] + [0]*5
        for e, (u, v) in enumerate(EDGES):
            if (x >> idx[e]) & 1 != e % 2:
                paths[v] += paths[u]
        hits = sum((t >> x) & 1 for t in transcripts)
        assert hits <= paths[5]
        assert (1-2*hits < 0) == bool(paths[5])
        counts["cells"] += 1
        counts["ambiguous_lists"] += int(hits > 1)
        counts["multiple_paths_same_list"] += int(hits < paths[5])


def main():
    counts = Counter()
    for variables in product(range(4), repeat=6):
        test(variables, counts)
    assert min(counts.values()) > 0
    print(json.dumps(dict(sorted(counts.items())), indent=2))


if __name__ == "__main__":
    main()
