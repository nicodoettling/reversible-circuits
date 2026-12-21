"""Q188, independent finite sums and likelihood accounting, deterministic."""

import json
from fractions import Fraction as Q
from itertools import product

from check_word_filter import score_direct, table
from word_marginals import aggregate, fitted, pair_data, search, uniform


def prob(law, path, k):
    value = 1
    for j, i in enumerate(path):
        weights = law[j][path[max(0, j-k):j]]
        value *= Q(weights[i], sum(weights))
    return value


def check():
    gates = [None, (2, 0), (2, 1), (2, 2), (2, 3)]
    d, h = len(gates), 4
    paths = list(product(range(d), repeat=h))
    context = {k: [[(j, path[max(0, j-k):j], i) for j, i in enumerate(path)]
                   for path in paths] for k in (0, 1, 2)}
    tests = matches = exact_steps = 0
    exits = [0, 0, 0]
    for index in range(16):
        t = table(index)
        pair = pair_data(3, t, gates)
        sq = [score_direct([gates[i] for i in reversed(path)], t)**2 for path in paths]
        for k in (0, 1, 2):
            laws = [uniform(h, k, d)]
            current = [Q(1, len(paths))]*len(paths)
            for _ in range(3):
                mass, mu, counts = aggregate(pair, laws, k)
                assert mass == 1 and mu == sum(a*b for a, b in zip(current, sq)) > 0
                actual = fitted(counts, laws[0], d, rounding=False)
                rounded = fitted(counts, laws[0], d)
                observed, expected = {}, {}
                next_probs = []
                for i, path in enumerate(paths):
                    post = current[i]*sq[i]/mu
                    fit = prob(actual, path, k)
                    new = prob(rounded, path, k)
                    assert new >= fit/2
                    after = (current[i]+new)/2
                    if sq[i] == 1:
                        assert fit and post
                        # Exact pre-log identity, and the rounded gain lower bound.
                        ratio = post/fit
                        assert ratio == current[i]/(mu*fit)
                        assert after/current[i] >= (1 + 1/(2*mu*ratio))/2
                        exact_steps += 1
                    for key in context[k][i]:
                        expected[key] = expected.get(key, 0)+post
                        observed[key] = observed.get(key, 0)+fit
                    next_probs.append(after)
                assert expected == observed
                assert all(expected[key]*mu == counts[key] for key in counts)
                matches += len(expected)
                assert sum(next_probs) == 1
                current = next_probs
                laws.append(rounded)
                tests += len(paths)

            threshold = Q(3, 5)
            answer = search(3, t, h, k, threshold/4, gates=gates, rounds=4)
            if answer is not None:
                assert abs(score_direct(answer, t)) >= threshold
                exits[k] += 1
    return {"paths_with_rounds": tests, "marginals": matches,
            "exact_path_gains": exact_steps, "exits_by_memory": exits}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2, sort_keys=True))
