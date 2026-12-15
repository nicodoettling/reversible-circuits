#!/usr/bin/env python3
"""Exhaustive local checks of the general-reset star invariant."""
import itertools
import json
import platform
import subprocess
from pathlib import Path
from verify_reset_middle import mul, swap, inverse, dist, ordinary, fallback


def cycle_of(q, vertex):
    out = {vertex}
    x = q[vertex]
    while x != vertex:
        out.add(x)
        x = q[x]
    return out


def core_of(r):
    return {i for i in range(len(r)) if r[i] != i}


def verify_marks(q, r, leaves):
    core = core_of(r)
    assert len(core) == 2
    assert len(leaves) == len(set(leaves))
    assert core.isdisjoint(leaves)
    cycle = cycle_of(q, next(iter(core)))
    assert core | set(leaves) <= cycle
    assert len(leaves) <= dist(q) - 1


def run(n):
    edges = list(itertools.combinations(range(n), 2))
    trans = [swap(n, *edge) for edge in edges]
    ordinary_checks = fallback_checks = birth_checks = 0
    for q in itertools.permutations(range(n)):
        b = dist(q)
        if b == 0 or b % 2:
            continue
        for r in trans:
            if dist(mul(r, q)) != b-1:
                continue
            core = core_of(r)
            cycle = cycle_of(q, next(iter(core)))
            leaves = cycle - core
            verify_marks(q, r, leaves)
            for a, (u, v) in zip(trans, edges):
                acore = {u, v}
                encounter = v in cycle_of(q, u)
                core_encounter = encounter and u in cycle
                for label, target in ((u, v), (v, u)):
                    reset = inverse(q)[label] == target
                    for eta in trans if reset else trans[:1]:
                        qo = ordinary(q, a, label, target, eta)
                        ro = ordinary(r, a, label, target, eta)
                        if dist(qo) < b or core_encounter:
                            continue
                        # At an outside-cycle encounter all marks are fixed.
                        transport = lambda z: label if z == target else z
                        newcore = {transport(z) for z in core}
                        newleaves = [transport(z) for z in leaves]
                        assert newcore == core_of(ro)
                        verify_marks(qo, ro, newleaves)
                        ordinary_checks += 1
                for j in range(n):
                    qo = fallback(q, a, j)
                    ro = fallback(r, a, j)
                    if dist(qo) < b:
                        continue
                    if j in core:
                        # The common core is selected: every certificate dies.
                        continue
                    newleaves = [a[z] for z in leaves if z != j]
                    assert core_of(ro) == {a[z] for z in core}
                    moved = q[j] != j
                    if moved and len(core & acore) == 1:
                        newleaf = next(iter(core & acore))
                        newleaves.append(newleaf)
                        birth_checks += 1
                    verify_marks(qo, ro, newleaves)
                    fallback_checks += 1
    return dict(N=n, ordinary_transports_checked=ordinary_checks,
                fallback_transports_checked=fallback_checks,
                distinct_leaf_births_checked=birth_checks, passed=True)


if __name__ == '__main__':
    result = dict(
        python=platform.python_version(),
        commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        command='python3 experiments/20261215-120622-gap-frontier/roles/reset_excursions/verify_star.py',
        randomness='none: exhaustive exact checks',
        results=[run(n) for n in range(3, 7)],
    )
    Path(__file__).with_name('star_checks.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))
