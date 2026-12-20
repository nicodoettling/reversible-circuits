"""Q61: deterministic finite counting checks in small additive groups."""
from itertools import combinations, product
import json


def add(x, y, m):
    return tuple((a + b) % m for a, b in zip(x, y))


def sums(items, zero, m, coefficients):
    answers = {zero}
    for x in items:
        answers = {add(y, tuple(t * a for a in x), m)
                   for t in coefficients for y in answers}
    return answers


def group(m, dim, depth):
    alphabet = list(product(range(m), repeat=dim))
    zero = alphabet[0]
    free = lists = marked = 0
    for length in range(len(alphabet).bit_length()):
        for items in combinations(alphabet, length):
            choices = sums(items, zero, m, [0, 1])
            if len(choices) != 1 << length:
                continue
            free += 1
            assert len(choices) <= len(alphabet)
            covered = sums(items, zero, m, [-1, 0, 1])
            for new in alphabet:
                extra = sums(items + (new,), zero, m, [0, 1])
                assert (new not in covered) == (len(extra) == 2 * len(choices))
    for length in range(1, depth + 1):
        for items in product(alphabet, repeat=length):
            independent = tuple(item for i, item in enumerate(items)
                                if item not in sums(items[:i] + items[i + 1:],
                                                    zero, m, [-1, 0, 1]))
            assert len(sums(independent, zero, m, [0, 1])) == 1 << len(independent)
            assert 1 << len(independent) <= len(sums(items, zero, m, range(m)))
            lists += 1
            marked += len(independent)
    return {"m": m, "dimension": dim, "free_subsets": free, "lists": lists,
            "marked_indices": marked}


if __name__ == "__main__":
    print(json.dumps([group(2, 2, 5), group(4, 1, 5), group(3, 2, 3)],
                     sort_keys=True, indent=2))
