"""Q153: abstract finite distributions only. No generator or mask samples."""
from fractions import Fraction
from itertools import product, combinations_with_replacement
import json


def compositions(mass, width):
    if width == 1:
        yield (mass,)
    else:
        for i in range(mass + 1):
            for tail in compositions(mass - i, width - 1):
                yield (i,) + tail


def overlap(q, rows):
    return sum(min(x, y) for row in rows for x, y in zip(q, row))


def count_centers(width, slots, mass, partial=False):
    choices = list(compositions(mass, width))
    # Row (0,...,0) designates the failed menu.
    menus = choices + [(0,) * width]
    if partial:
        menus += [row for m in range(1, mass) for row in compositions(m, width)]
    instances = empty = first_level_short = multiple_optima = 0
    for matrix in combinations_with_replacement(menus, slots):
        instances += 1
        levels = list(zip(*(sorted(col, reverse=True) for col in zip(*matrix))))
        formula = sum(min(mass, sum(level)) for level in levels)
        direct = [overlap(q, matrix) for q in choices]
        assert max(direct) == formula
        multiple_optima += int(direct.count(formula) > 1)
        if not formula:
            empty += 1
            continue
        j = sum(sum(level) >= mass for level in levels)
        if not j:
            first_level_short += 1
        q = list(levels[j]) if j < slots else [0] * width
        for i in range(width):
            if not levels[0][i]:
                continue
            upper = levels[j - 1][i] if j else mass
            q[i] += min(mass - sum(q), upper - q[i])
        assert sum(q) == mass
        assert overlap(q, matrix) == formula
        assert all(not x or levels[0][i] for i, x in enumerate(q))
    return dict(width=width, slots=slots, mass=mass, partial=partial, instances=instances,
                empty=empty, first_level_short=first_level_short,
                multiple_optima=multiple_optima)


def count_trials(mass, h):
    # Joint trials with two abstaining rules, alphabet {0, 1, 2}
    # where 0 is abstention. Enumerate every iid history over tokens.
    kinds = list(product(range(3), repeat=2))
    laws = strict = never = 0
    for joint in combinations_with_replacement(kinds, mass):
        laws += 1
        nonempty = sum(int(bool(x or y)) for x, y in joint)
        different = sum(x != y for x, y in joint)
        if not nonempty:
            bound = Fraction(1)
            never += 1
        else:
            none = Fraction(mass - nonempty, mass)**h
            bound = none + Fraction(different, nonempty) * (1 - none)
        misses = 0
        for history in product(joint, repeat=h):
            x, y = [next((v for v in column if v), 0) for column in zip(*history)]
            misses += int(not x or x != y)
        actual = Fraction(misses, mass**h)
        assert actual <= bound
        strict += int(actual < bound)
    return dict(mass=mass, trials=h, laws=laws, strict=strict, never=never)


if __name__ == "__main__":
    print(json.dumps(dict(centers=[count_centers(3, 4, 4), count_centers(4, 3, 3),
                                   count_centers(2, 4, 4, partial=True)],
                          trials=[count_trials(4, 1), count_trials(4, 4)]), indent=2))
