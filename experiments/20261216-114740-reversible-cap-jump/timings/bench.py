"""Measure unchanged branch functions on prescribed inputs, at fixed seeds."""
from pathlib import Path
from random import Random
from time import perf_counter_ns
from statistics import median
import gc
import hashlib
import json
import platform
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import flagged as f
import jump as j
import small_support as ss


class Branch:
    """Supply fixed branch coins and pass all other draws through."""
    def __init__(self, rng, *coins):
        self.rng = rng
        self.coins = list(reversed(coins))

    def randrange(self, size):
        if self.coins:
            val = self.coins.pop()
            assert 0 <= val < size
            return val
        return self.rng.randrange(size)


def measure(name, count, fn, check=None):
    times, events = [], []
    for _ in range(count):
        start = perf_counter_ns()
        out = fn()
        times.append(perf_counter_ns()-start)
        if check is not None:
            events.append(check(out))
        del out
    print(json.dumps(dict(**case, part=name, calls=count, median_us=median(times)/1000,
                          events=sum(events) if events else None, ns=times)), flush=True)


def valid(n, old, y):
    assert len(y) == len(old)
    assert f.direct.product(n, y) == tuple(range(n))
    return y != old


def sparse(n, seed):
    rng = Random(seed)
    w = tuple((a,a+1) for a in range(0,n,2) for _ in range(2))
    case.update(walk='sparse', n=n, m=n, width=n, seed=seed)
    assert not valid(n, w, w)
    j.destinations.cache_clear()
    ss.transitions.cache_clear()
    j.component_size.cache_clear()
    gc.collect()
    def fiber():
        return j.Fiber(n,w,n,2)
    def table():
        return j.Caps(n,n//2,2)
    def step(state, code):
        return j.step(n,state,n,2,Branch(rng,code))
    measure('component_scan',100,lambda: j.groups(w))
    measure('cold_eligibility',1,fiber)
    a = fiber()
    tab = table()
    assert a.mode=='cap' and a.D>=tab.size
    b = a.landing(0)
    assert valid(n,w,b) and j.Fiber(n,b,n,2).mode=='arrival'
    measure('cached_eligibility',100,fiber)
    measure('cap_count_table',25,table)
    measure('pair',100,lambda: step(w,4),lambda y: valid(n,w,y))
    measure('forward_cached_both_tables',30,lambda: a.jump(tab,rng),lambda y: valid(n,w,y))
    for label, x, coin in [('forward',w,6), ('reverse',b,6), ('scatter',b,7)]:
        measure(label,30,lambda: step(x,coin),lambda y: valid(n,x,y))


def prefix(n, seed):
    rng = Random(seed)
    width = 4*f.direct.threshold(n)
    t = width//8
    case.update(walk='prefix',n=n,m=2*width,width=width,seed=seed)
    x = f.iid_prefix(n,width,rng)
    w = x + x[::-1]
    hard = ((0,1),)*(2*width)
    assert not valid(n,w,w) and not valid(n,hard,hard)
    def repair(x, direction):
        return f.attempt(n,x,width,Branch(rng,direction))
    def check(x,y):
        assert x[width:] == y[width:]
        return valid(n,x,y)
    def raw():
        return f.direct.trial(f.direct.Schedule.standard(n),width,tuple(range(n)),rng)
    def check_raw(y):
        if y is None:
            return False
        assert len(y)==width and f.direct.product(n,y)==tuple(range(n))
        return True
    measure('pair',60,lambda: f.step(n,w,width,Branch(rng,2)),lambda y: valid(n,w,y))
    measure('current_test_only',40,lambda: f.flag(n,w,t,rng),bool)
    measure('current_branch',30,lambda: repair(w,0),lambda y: check(w,y))
    measure('pilot_branch',30,lambda: repair(w,1),lambda y: check(w,y))
    measure('constant_test_only',40,lambda: f.flag(n,hard,t,rng),bool)
    measure('constant_branch',30,lambda: repair(hard,0),lambda y: check(hard,y))
    measure('raw_trial',30,raw,check_raw)


if __name__ == '__main__':
    files = [Path(m.__file__) for m in (j,ss,f,f.direct)]
    print(json.dumps(dict(python=platform.python_version(),machine=platform.machine(),
                          sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in files})))
    case = {}
    for seed in (71,991,1543):
        for n in (20,40):
            sparse(n,seed)
        for n in (20,100):
            prefix(n,seed)
