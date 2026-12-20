"""Q16 finite linear and selection identities. No primitive or private inputs."""

from itertools import product, combinations
import json

from check_square import LINES, ROWS, parity


def insert(pivots, x, label):
    while x:
        k = x.bit_length() - 1
        if k not in pivots:
            pivots[k] = (x, label)
            return True
        mask, value = pivots[k]
        x ^= mask
        label ^= value
    return False


def extend(columns, values, order, dim):
    pivots = {}
    for j in order:
        insert(pivots, columns[j], values[j])
    size = len(pivots)
    for k in range(dim):
        insert(pivots, 1 << k, 0)
    assert len(pivots) == dim
    word = 0
    for k, (x, label) in sorted(pivots.items()):
        if parity(x & word) != label:
            word |= 1 << k
    return word, size


def extensions():
    checked = 0
    for columns in product(range(8), repeat=3):
        for w in range(8):
            values = [parity(w & x) for x in columns]
            for order in ([], [0], [1, 0], [0, 0, 2], [2, 1, 0]):
                v, size = extend(columns, values, order, 3)
                span = {0}
                for j in order:
                    span |= {y ^ columns[j] for y in span}
                assert len(span) == 1 << size
                assert all(not parity((v ^ w) & x) for x in span)
                checked += 1
    # Inconsistent labels are totalized, not sent as additional metadata.
    assert extend([1, 1], [1, 0], [0, 1], 1) == (1, 1)
    assert extend([1, 1], [1, 0], [1, 0], 1) == (0, 1)
    return checked


def exchangeability():
    checks = 0
    for cols in product(range(4), repeat=3):
        for sample in product(range(3), repeat=3):
            indispensable = []
            for t, j in enumerate(sample):
                other = {0}
                for s, l in enumerate(sample):
                    if s != t:
                        other |= {x ^ cols[l] for x in other}
                if cols[j] not in other:
                    indispensable.append(cols[j])
            for inside, rank in [({0}, 0), ({0, 3}, 1), (set(range(4)), 2)]:
                outside = sum(cols[j] not in inside for j in sample)
                assert len(indispensable) <= rank + outside
                checks += 1
    return checks


def selector():
    # A full square on a column has zero parity along every four-row line.
    # An additional singleton exercises nonconstant incident bits.
    dictionaries = [0b00111100, 0b01011010]
    subsets = [s for d in range(3) for s in combinations(range(4), d)]
    all_columns = range(8)
    winners = []
    results = []
    for group, base in enumerate(dictionaries):
        table = [base ^ (1 << group if i == 6 else 0) for i in ROWS]
        for trial, h in enumerate(dictionaries):
            words, discrepancies = [], []
            for i in ROWS:
                cols = []
                for j in all_columns:
                    col = sum(((x >> j) & 1) << p for p, x in enumerate(table))
                    bits = [(h >> j) & 1] + [parity(col & l) for l in LINES[i]]
                    cols.append(sum(int(all(bits[p] for p in s)) << b
                                    for b, s in enumerate(subsets)))
                # Omit column 7 and deliberately repair any disagreement.
                v, _ = extend(cols, [(table[i] >> j) & 1 for j in all_columns],
                              list(range(7)), len(subsets))
                words.append(v)
                for j, x in enumerate(cols):
                    # Inject one test discrepancy after preliminary decoding
                    # to exercise repair even for a perfect extension.
                    decoded = parity(v & x) ^ ((i, j) == (0, 7))
                    if decoded != ((table[i] >> j) & 1):
                        discrepancies.append((i, j))
            if len(discrepancies) <= 1:
                winners.append(trial)
                results.append((table, words, discrepancies))
                break
    assert winners == [0, 1]
    assert all(r[2] == [(0, 7)] for r in results)
    # Group monomials by line subset, each shared across dictionary choices.
    readings = 0
    for g, (table, words, differences) in enumerate(results):
        for j in all_columns:
            col = sum(((x >> j) & 1) << p for p, x in enumerate(table))
            for i, v in enumerate(words):
                value = 0
                for degree in range(3):
                    for incident in combinations((1, 2, 3), degree):
                        arm = 0
                        for trial, h in enumerate(dictionaries):
                            for b, s in enumerate(subsets):
                                if tuple(k for k in s if k) == incident:
                                    arm ^= (winners[g] == trial and (v >> b) & 1
                                            and (0 not in s or (h >> j) & 1))
                        value ^= arm and all(parity(col & LINES[i][k-1])
                                             for k in incident)
                decoded = value ^ ((i, j) == (0, 7))
                assert (decoded ^ ((i, j) in differences)) == (table[i] >> j) & 1
                readings += 1
    return dict(winners=winners, readings=readings, repairs=len(results))


if __name__ == "__main__":
    print(json.dumps(dict(extensions=extensions(), rank_checks=exchangeability(),
                          selection=selector()), indent=2))
