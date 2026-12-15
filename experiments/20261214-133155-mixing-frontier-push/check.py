"""Finite falsification checks for staged image contraction and route obstructions.

No numerical observation in this file establishes the asymptotic theorem.
Run from the repository root; only standard-library dependencies are used.
"""
from collections import Counter
from fractions import Fraction as F
import importlib.util
import itertools
import json
import math
from pathlib import Path
import platform
import random
import subprocess

ROOT = Path(__file__).resolve().parents[2]


def module(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


old = module('dense_original', 'experiments/20261128-dense-mixing-audit/check.py')
probe = module('fresh_square', 'experiments/20261203-dense-threshold/square_probe.py')


def emit(**row):
    print(json.dumps(row, sort_keys=True), flush=True)


def phase_constants():
    tested = list(range(3, 1001)) + [10000, 1000000]
    max_failure = 0.0
    for n in tested:
        radius = 1 << (n - 1).bit_length()
        total, count = 0, 0
        while radius >= 2:
            steps = math.ceil(512 * n**3 * math.log(n) / radius)
            probability = F(radius**2, 8 * n**3)
            assert 0 < probability <= 1
            needed = math.ceil(radius / 4)
            mean = steps * float(probability)
            assert needed <= mean / 2
            assert mean >= 64 * radius * math.log(n) * (1 - 1e-14)
            total += steps
            count += 1
            radius //= 2
        assert total <= math.ceil(514 * n**3 * math.log(n))
        assert total <= math.ceil(1024 * n**3 * math.log(n))
        failure = 2 * n**(-12) / (1 - n**(-12))
        assert failure < 1 / 16
        max_failure = max(max_failure, failure)
    emit(check='phase_constants', N_cases=len(tested), max_failure_bound=max_failure,
         status='finite arithmetic check; uniform proof is in proof.md')


def balls():
    for n in range(2, 8):
        d = math.comb(n, 2)
        counts = Counter(old.length(p) for p in itertools.permutations(range(n)))
        for r in range(n + 1):
            size = sum(v for k, v in counts.items() if k <= r)
            assert size <= sum(d**j for j in range(r + 1))
            assert size <= 2 * n**(2*r)
        assert all(k == 0 for k in counts if k % 2 == 0 and k <= 1)
        emit(check='transposition_balls', N=n, distance_counts=dict(sorted(counts.items())))


def grand_square(n):
    model = old.Model(n)
    even = [q for q in model.perms if old.length(q) % 2 == 0]
    histogram = Counter()
    progress = Counter()
    cases = 0
    for a in range(model.d):
        for s in model.cond[model.e, a]:
            for t in model.cond[model.ts[a], a]:
                images = {q: model.eval[model.eval[q][s][0]][t][0] for q in even}
                assert images[model.e] == model.e
                for q, image in images.items():
                    before, after = old.length(q), old.length(image)
                    assert after <= before and after % 2 == 0
                    progress[q] += after <= before - 2
                distinct = set(images.values())
                radius = max(map(old.length, distinct))
                assert len(distinct) <= sum(model.d**j for j in range(radius + 1))
                histogram[len(distinct)] += 1
                cases += 1
    for q in even:
        b = old.length(q)
        if b:
            assert F(progress[q], cases) >= F(b*b, 2*n**3)
    emit(check='all_grand_square_maps', N=n, maps=cases,
         image_count_histogram=dict(sorted(histogram.items())),
         exactly_synchronizing=histogram[1])


def checkpoint_reset(n, seed):
    model = old.Model(n)
    rng = random.Random(seed)
    root = model.e
    images = {q: q for q in model.perms if old.length(q) % 2 == 0}
    current = set(images.values())
    stages = []

    def apply(s):
        nonlocal root, current, images
        before = {q: model.distance(root, value) for q, value in images.items()}
        root = model.eval[root][s][0]
        images = {q: model.eval[value][s][0] for q, value in images.items()}
        current = {model.eval[value][s][0] for value in current}
        assert current == set(images.values())
        assert all(model.distance(root, images[q]) <= before[q] for q in images)

    for k in range(32):
        # A fixed prescribed gate between squares tests moving reference roots.
        a = k % model.d
        apply(rng.choice(model.cond[root, a]))
        # Only now expose the independent fresh square label and instructions.
        a = rng.randrange(model.d)
        apply(rng.choice(model.cond[root, a]))
        apply(rng.choice(model.cond[root, a]))
        radius = max(model.distance(root, q) for q in current)
        assert len(current) <= 2 * n**(2*radius)
        # Restart from the actual current set; original multiplicities vanish.
        current = set(images.values())
        stages.append([len(current), radius])
    emit(check='checkpoint_restart', N=n, seed=seed, squares=32, stages=stages,
         status='illustrative common-map invariant check, not a mixing estimate')


def square_counts(n, m):
    e = tuple(range(n))
    ts = list(itertools.combinations(range(n), 2))
    d = len(ts)

    def product(w):
        p = e
        for a in w:
            p = probe.swap(p, a)
        return p

    words = [w for w in itertools.product(ts, repeat=m) if product(w) == e]
    for k in range(1, m//2 + 1):
        matchings = [starts for starts in itertools.combinations(range(m-1), k)
                     if all(b > a + 1 for a, b in zip(starts, starts[1:]))]
        assert len(matchings) == math.comb(m-k, k)
        residual = sum(product(w) == e for w in itertools.product(ts, repeat=m-2*k))
        single_count = d**k * residual
        for starts in matchings:
            assert sum(all(w[j] == w[j+1] for j in starts) for w in words) == single_count
        union_count = sum(any(all(w[j] == w[j+1] for j in starts)
                              for starts in matchings) for w in words)
        assert union_count <= len(matchings) * single_count
        emit(check='square_inventory_union', N=n, m=m, K=k, words=len(words),
             pair_location_sets=len(matchings), specified_count=single_count,
             union_count=union_count)


def triple_counts():
    for n in range(3, 9):
        ts = list(itertools.combinations(range(n), 2))
        e = tuple(range(n))
        target = probe.swap(e, (0, 1))
        count = 0
        for a, b, c in itertools.product(ts, repeat=3):
            count += probe.swap(probe.swap(probe.swap(e, a), b), c) == target
        expected = math.comb(n, 2) + 2 * math.comb(n-2, 2) + 6 * (n-2)
        assert count == expected == (3*n*n+n-12)//2
        emit(check='transposition_triple_fiber', N=n, count=count)


def distance_two_checks():
    for n in range(4,17):
        e = tuple(range(n))
        ts = list(itertools.combinations(range(n), 2))
        q = probe.representative((2,2)+(1,)*(n-4))
        success = 0
        for a in ts:
            pa = probe.swap(e,a)
            for q1,w1 in probe.outcomes(e,q,a,ts).items():
                if old.length(q1) == 1:
                    success += w1 * probe.outcomes(pa,q1,a,ts)[e]
        probability = F(success,len(ts)*n**4)
        assert probability == F(8*(n+2),n**4)
        emit(check='double_transposition_square_coalescence', N=n,
             exact_probability=str(probability), status='scoped rate, not mixing lower bound')
        if n >= 6:
            for parts,a in (((3,)+(1,)*(n-3),(3,4)),((2,2)+(1,)*(n-4),(4,5))):
                q = probe.representative(parts)
                types = Counter()
                for q1,w in probe.outcomes(e,q,a,ts).items():
                    ct = probe.cycle_type(probe.swap(q1,a))
                    assert n-len(ct) == 2
                    types[ct.count(2)] += w
                if parts[0] == 3:
                    assert F(types[2],n*n) == F(3,n*n)
                else:
                    assert types[2] == n*n
            emit(check='disjoint_gate_shape_reset', N=n,
                 three_cycle_to_double_transposition=str(F(3,n*n)),
                 coalescence_probability='0', status='adaptive-gap route obstruction only')


def core_portal(n, core_vertices, core_length):
    e = tuple(range(n))
    core = tuple(range(core_vertices))
    ts = list(itertools.combinations(core, 2))
    reservoir = (core_vertices, core_vertices+1)
    m, L, z, v = core_length+2, core_length//2, 1, core_vertices

    def product(w):
        p = e
        for a in w:
            p = probe.swap(p, a)
        return p

    words = []
    for w in itertools.product(ts, repeat=core_length):
        if product(w) != e or set(itertools.chain.from_iterable(w)) != set(core):
            continue
        # With v=2 or 3, using every label implies connected support.
        for slots in itertools.combinations(range(m), 2):
            old_word = iter(w)
            words.append(tuple(reservoir if i in slots else next(old_word) for i in range(m)))
    assert words
    portals = 0
    for j in range(m-2):
        eligible = 0
        for w in words:
            t, a, b = w[j:j+3]
            if t not in ts or a != reservoir or b != reservoir:
                continue
            eligible += 1
            for u in itertools.product(core, reservoir):
                u = tuple(sorted(u))
                new = w[:j]+(t,u,u)+w[j+3:]
                assert product(new) == e
                assert set(itertools.chain.from_iterable(new)) == set(core) | {u[1]}
                portals += 1
        assert F(eligible, len(words)) == F(4*L*z, m*(m-1)*(m-2))
    fiber = (3*n*n+n-12)//2
    p3 = F(1, len([r for r in (3,4,5) if r <= m]))
    flow_bound = F(4*L*z*v, m*(m-1)*(m-2)*fiber) * p3
    emit(check='fixed_core_growth_portal', N=n, m=m, v=v, L=L,
         profile_words=len(words), legal_marked_portals=portals,
         conditional_K345_escape_lower_bound=str(flow_bound))


if __name__ == '__main__':
    emit(check='environment', python=platform.python_version(),
         commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
         command='python3 -B experiments/20261214-133155-mixing-frontier-push/check.py',
         dependencies='standard library and preserved project check helpers',
         seeds=[20261214,20261215,20261216])
    phase_constants()
    balls()
    for n in (3,4):
        grand_square(n)
    for n in (3,4,5):
        for seed in (20261214,20261215,20261216):
            checkpoint_reset(n, seed)
    for n,m in ((3,4),(4,4),(4,6),(2,2),(2,4)):
        square_counts(n,m)
    triple_counts()
    distance_two_checks()
    core_portal(4,2,2)
    core_portal(5,3,4)
    emit(check='exceptional_scope', odd_m='empty by sign', m0='singleton',
         m2='pair whole-word refresh; K345 no window', N2='singleton for even m',
         minimal_connected='outside sufficient dense regime', passed=True)
