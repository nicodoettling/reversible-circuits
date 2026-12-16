"""Rare prefix repair for long words, with the Section 22 trial as backend."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys
import jump

path = Path(__file__).resolve().parents[1]/'20261215-184458-short-identity-extraction'/'sampler.py'
spec = spec_from_file_location('marked_direct_backend', path)
direct = module_from_spec(spec)
sys.modules[spec.name] = direct
spec.loader.exec_module(direct)


def flag(n, prefix, t, rng):
    """True on failed marking or a missing repeated gate in one list."""
    for j in (1, 2, 3):
        if len(set(prefix[j*t:(j+1)*t])) == t:
            return True
    marked = set()
    cursor = 0
    for _ in range(t):
        if rng.randrange(n) == 0:
            i = j = rng.randrange(n)
        else:
            i, j = prefix[cursor]
            cursor += 1
            if rng.randrange(2):
                i, j = j, i
        if i not in marked and (j in marked or i == j):
            marked.add(i)
        elif i in marked and j not in marked:
            marked.remove(i)
            marked.add(j)
    return len(marked) < n


def iid_prefix(n, length, rng):
    out = []
    for _ in range(length):
        i, j = rng.randrange(n), rng.randrange(n-1)
        out.append(jump.edge(i, j+(j >= i)))
    return tuple(out)


def attempt(n, w, width, rng):
    """The repair branch. A failed trial must return the old word."""
    t = width//8
    if width > len(w) or width-4*t < direct.threshold(n):
        raise ValueError('prefix too short for the unconditional trial')
    g = direct.product(n, w[:width])
    if rng.randrange(2) == 0:
        if not flag(n, w, t, rng):
            return w
        pilot = ()
    else:
        pilot = iid_prefix(n, 4*t, rng)
        if not flag(n, pilot, t, rng):
            return w
    goal = direct.mul(direct.inv(direct.product(n, pilot)), g)
    tail = direct.trial(direct.Schedule.standard(n), width-len(pilot), goal, rng)
    if tail is None:
        return w
    return pilot+tail+w[width:]


def step(n, w, width, rng, extra_period=1):
    if extra_period < 1:
        raise ValueError('invalid period')
    coin = rng.randrange(4)
    if coin < 2:
        return w
    if coin == 2:
        i = rng.randrange(len(w)-1)
        choices = jump.pairs(range(n), w[i], w[i+1])
        return w[:i]+choices[rng.randrange(len(choices))]+w[i+2:]
    if extra_period > 1 and rng.randrange(extra_period):
        return w
    return attempt(n, w, width, rng)
