"""Fixed-seed diagnostics of prescribed-word conditional instruction coupling.

No empirical hitting-time trend proves a uniform contraction estimate.
"""
import itertools
import json
import platform
import random
import statistics
import subprocess


def emit(**row):
    print(json.dumps(row, sort_keys=True), flush=True)


def run_trial(n, schedule, initial, rng, cap):
    d = n*(n-1)//2
    q = list(range(n))
    if initial == 'distance_two':
        q[2], q[3], q[4], q[5] = 3, 2, 5, 4
    else:
        # An odd-length cycle has even permutation parity.
        k = n-1 if n % 2 == 0 else n
        q[:k] = list(range(1, k))+[0]
    inverse = [0]*n
    for i, j in enumerate(q):
        inverse[j] = i
    moved = sum(i != j for i,j in enumerate(q))
    for step in range(cap):
        u, v = schedule[step % len(schedule)]
        instruction = rng.randrange(n*n)
        if instruction < 2*d:
            if instruction >= d:
                u, v = v, u
            x, y = inverse[u], v
            if x == y:
                x = rng.randrange(n)
                y = rng.randrange(n-1)
                if y >= x:
                    y += 1
        else:
            j = instruction-2*d
            x, y = inverse[j], j
            if x == y:
                x, y = u, v
        # Right multiplication by (x,y).
        moved -= (q[x] != x)+(q[y] != y)
        q[x], q[y] = q[y], q[x]
        inverse[q[x]], inverse[q[y]] = x, y
        moved += (q[x] != x)+(q[y] != y)
        # Left multiplication by the reference transposition (u,v).
        x, y = inverse[u], inverse[v]
        moved -= (q[x] != x)+(q[y] != y)
        q[x], q[y] = q[y], q[x]
        inverse[q[x]], inverse[q[y]] = x, y
        moved += (q[x] != x)+(q[y] != y)
        if moved == 0:
            assert q == list(range(n))
            return step+1, False
    return cap, True


def schedules(n):
    edges = list(itertools.combinations(range(n), 2))
    fixed_rng = random.Random(80713+n)
    return {
        'fixed': [(0,1)],
        'alternating_disjoint': [(0,1),(2,3)],
        'matching_scan': [(i,i+1) for i in range(0,n-1,2)],
        'star_scan': [(0,i) for i in range(1,n)],
        'cycle_scan': [(i,(i+1)%n) for i in range(n)],
        'all_edges_scan': edges,
        'fixed_random_period': [fixed_rng.choice(edges) for _ in range(10*n)],
    }


if __name__ == '__main__':
    emit(check='environment', python=platform.python_version(),
         commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
         command='python3 -B experiments/20261214-143553-fixed-word-coupling/switching_probe.py',
         dependencies='standard library only', samples_per_seed=40,
         seeds=[20261214,20261215,20261216], schedule_seed_rule='80713+N')
    for n in (6,12,24,48):
        cap = 10*n**3
        for name, schedule in schedules(n).items():
            for initial in ('distance_two','large_cycle'):
                for seed in (20261214,20261215,20261216):
                    rng = random.Random(seed)
                    hits = [run_trial(n,schedule,initial,rng,cap) for _ in range(40)]
                    times = sorted(t for t,_ in hits)
                    censored = sum(c for _,c in hits)
                    emit(check='conditional_coupling_hitting', N=n,
                         schedule=name, period=len(schedule), initial=initial, seed=seed,
                         samples=len(times), cap=cap, censored=censored,
                         mean_truncated=statistics.mean(times), median=statistics.median(times),
                         mean_truncated_over_N3=statistics.mean(times)/n**3,
                         maximum=max(times), q90=times[35],
                         status='empirical; truncated mean is a lower bound if censored')
