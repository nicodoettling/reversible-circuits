#!/usr/bin/env python3
"""Falsify the optional local-to-global synchronization shortcut in S5."""
import itertools
import json
import platform
import random
from pathlib import Path
from verify_reset_middle import mul, swap, inverse, dist, ordinary, fallback


def main():
    n = 5
    perms = [p for p in itertools.permutations(range(n)) if dist(p) % 2 == 0]
    index = {p: i for i, p in enumerate(perms)}
    zero = index[tuple(range(n))]
    local = [i for i, p in enumerate(perms) if dist(p) == 2]
    far = [i for i, p in enumerate(perms) if dist(p) == 4]
    edges = list(itertools.combinations(range(n), 2))
    trans = [swap(n, *e) for e in edges]
    maps = {}
    for a, (u, v) in zip(trans, edges):
        for label, target in ((u, v), (v, u)):
            for eta in trans:
                mp = tuple(index[ordinary(q, a, label, target, eta)] for q in perms)
                maps.setdefault(mp, dict(a=a, label=label, target=target, eta=eta, kind='ordinary'))
        for j in range(n):
            mp = tuple(index[fallback(q, a, j)] for q in perms)
            maps.setdefault(mp, dict(a=a, j=j, kind='fallback'))
    entries = list(maps.items())
    runs = []
    for seed in (7823, 104729, 982451653):
        rng = random.Random(seed)
        best = len(local)
        for trial in range(400):
            witness = rng.choice(far)
            images = tuple(range(len(perms)))
            history = []
            for step in range(180):
                candidates = []
                for mp, data in rng.sample(entries, min(60, len(entries))):
                    if mp[images[witness]] == zero:
                        continue
                    new = tuple(mp[x] for x in images)
                    unmerged = sum(new[x] != zero for x in local)
                    distinct = len({new[x] for x in local})
                    score = (unmerged, distinct)
                    candidates.append((score, rng.random(), new, data))
                if not candidates:
                    break
                candidates.sort(key=lambda z: (z[0], z[1]))
                if rng.random() < 0.1:
                    _, _, images, data = rng.choice(candidates)
                else:
                    _, _, images, data = candidates[0]
                history.append(data)
                unmerged = sum(images[x] != zero for x in local)
                best = min(best, unmerged)
                if unmerged == 0:
                    result = dict(status='refuted', N=n, seed=seed, trial=trial,
                                  witness=perms[witness], reference=perms[zero],
                                  final_witness=perms[images[witness]], history=history,
                                  steps=len(history), unique_maps=len(entries),
                                  python=platform.python_version())
                    Path(__file__).with_name('local_collapse_search.json').write_text(json.dumps(result, indent=2)+'\n')
                    print(json.dumps({k:v for k,v in result.items() if k != 'history'}, indent=2))
                    return
        runs.append(dict(seed=seed, trials=400, max_steps=180, fewest_unmerged_local=best))
    result = dict(status='not_refuted', N=n, runs=runs, unique_maps=len(entries),
                  python=platform.python_version())
    Path(__file__).with_name('local_collapse_search.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
