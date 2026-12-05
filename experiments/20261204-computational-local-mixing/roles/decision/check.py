"""Finite checks for the public invertible local-rewrite code; not security tests."""
import importlib.util
import itertools
import json
import math
import platform
import random
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
spec = importlib.util.spec_from_file_location(
    "rewrite_core",
    ROOT / "experiments/20261204-rewrite-history-attack/roles/routing/core.py",
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PublicProgram:
    def __init__(self, core, m, length, seed):
        self.core = core
        self.m = m
        self.cache = {}
        rng = random.Random(seed)
        self.steps = []
        for _ in range(length):
            if rng.randrange(2) == 0:
                self.steps.append(None)
                continue
            r = rng.choice([r for r in (2, 3, 4, 5) if r <= m])
            self.steps.append((rng.randrange(m-r+1), r, rng.getrandbits(128)))

    def fiber(self, block):
        key = (len(block), self.core.evaluate(block))
        if key not in self.cache:
            options, size = self.core.fiber_options(block)
            words = sorted(a+b for left, right, _ in options for a in left for b in right)
            assert len(words) == size == len(set(words))
            self.cache[key] = (words, {w: i for i, w in enumerate(words)})
        return self.cache[key]

    def apply(self, word, backwards=False):
        word = list(word)
        steps = reversed(self.steps) if backwards else self.steps
        for step in steps:
            if step is None:
                continue
            i, r, offset = step
            block = tuple(word[i:i+r])
            fiber, rank = self.fiber(block)
            new_rank = (rank[block] + (-offset if backwards else offset)) % len(fiber)
            word[i:i+r] = fiber[new_rank]
        return tuple(word)


def run():
    records = []
    c = module.Core(2)
    m = 4
    all_words = list(itertools.product(range(c.d), repeat=m))
    for seed in (421, 809, 1223):
        program = PublicProgram(c, m, 12, seed)
        images = [program.apply(w) for w in all_words]
        assert len(set(images)) == c.d**m
        for word, image in zip(all_words, images):
            assert program.apply(image, backwards=True) == word
            assert c.evaluate(image) == c.evaluate(word)
        code = {program.apply(h+h[::-1]) for h in itertools.product(range(c.d), repeat=m//2)}
        assert len(code) == c.d**(m//2)
        neighborhood = set(code)
        for word in code:
            for i in range(m):
                for gate in range(c.d):
                    neighbor = list(word)
                    neighbor[i] = gate
                    neighborhood.add(tuple(neighbor))
        packing_bound = len(code)*(1+m*(c.d-1))
        assert len(neighborhood) <= packing_bound
        records.append(dict(kind="exhaustive", n=2, m=m, T=12, seed=seed,
                            words=len(all_words), codewords=len(code),
                            radius_one_neighborhood=len(neighborhood),
                            union_bound=packing_bound))

    for n in (3, 4):
        c = module.Core(n)
        m = 8
        for seed in (421, 809, 1223):
            rng = random.Random(seed)
            program = PublicProgram(c, m, 24, seed)
            for _ in range(30):
                word = tuple(rng.randrange(c.d) for _ in range(m))
                image = program.apply(word)
                assert program.apply(image, backwards=True) == word
                assert c.evaluate(image) == c.evaluate(word)
                half = tuple(rng.randrange(c.d) for _ in range(m//2))
                clean = program.apply(half+half[::-1])
                assert c.evaluate(clean) == c.identity
                noisy = list(clean)
                noisy[rng.randrange(m)] = rng.randrange(c.d)
                decoded_noisy = program.apply(noisy, backwards=True)
                distance = sum(a != b for a, b in zip(decoded_noisy, half+half[::-1]))
                assert distance <= min(m, 1+4*24)
            records.append(dict(kind="random_roundtrip", n=n, m=m, T=24,
                                seed=seed, trials=30))

    for n in (4, 8, 16, 32, 64):
        d = (n**3-n**2+2*n)//2
        m = 2*n*n
        t = m//16
        # A conservative simple bound V_t <= 2^m d^t.
        log2_null_bound = m+(t-m//2)*math.log2(d)
        records.append(dict(kind="packing_bound", n=n, d=d, m=m, t=t,
                            log2_upper_bound=log2_null_bound))
    output = dict(
        commit=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        command="python3 experiments/20261204-computational-local-mixing/roles/decision/check.py",
        python=platform.python_version(), dependencies="Python standard library only",
        sampler="128-bit public offsets; exact bijections, approximately heat-bath averaged marginal",
        records=records,
    )
    (HERE / "results.json").write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps({"status": "pass", "records": len(records)}))


if __name__ == "__main__":
    run()
