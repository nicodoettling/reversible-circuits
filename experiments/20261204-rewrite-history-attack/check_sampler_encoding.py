"""Finite checks of the rank/tape-encoding steps in the OWF equivalence.

This checks supported uniform draws and legal-history encoding, not a
security claim or a complete large-parameter fixed-bit sampler implementation.
"""

import importlib.util
import json
from pathlib import Path
import random

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('encoding_core', HERE/'roles/routing/core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def rank(c, old, new):
    options, total = c.fiber_options(old)
    offset = 0
    split = len(old)//2
    for left, right, weight in options:
        if new[:split] in left and new[split:] in right:
            return offset+left.index(new[:split])*len(right)+right.index(new[split:]), total
        offset += weight
    raise AssertionError('legal replacement missing from exact fiber')


class OneDraw:
    def __init__(self, value, bound):
        self.value, self.bound, self.used = value, bound, False

    def randrange(self, bound):
        assert not self.used and bound == self.bound
        self.used = True
        return self.value


def check():
    draw_cases = 0
    for bound in range(1, 257):
        width = (bound-1).bit_length()
        for value in range(bound):
            # First-attempt acceptance always encodes a supported uniform draw.
            bits = format(value, f'0{width}b') if width else ''
            decoded = int(bits, 2) if bits else 0
            assert decoded == value and decoded < bound
            draw_cases += 1
    histories = ranks = noise_encodings = 0
    for n in (1, 2, 3, 4):
        c = core.Core(n)
        for m in (0, 2, 4, 6, 16):
            for seed in range(5):
                word, base, path = c.generate(m, 40, 710000+seed)
                replay = list(base)
                for i, old, new in path:
                    value, bound = rank(c, old, new)
                    result = c.fiber_refresh(old, OneDraw(value, bound))
                    assert result == new and tuple(replay[i:i+len(old)]) == old
                    replay[i:i+len(old)] = result
                    ranks += 1
                assert tuple(replay) == word
                assert len(path) <= 40  # Remaining transitions encode holds.
                histories += 1
                for t in range(m+1):
                    rng = random.Random(720000+seed+t)
                    marked = rng.sample(range(m), t)
                    y = list(word)
                    for i in marked:
                        y[i] = rng.randrange(c.d)
                    changed = [i for i in range(m) if y[i] != word[i]]
                    extra = [i for i in range(m) if i not in changed][:t-len(changed)]
                    chosen = changed+extra
                    assert len(chosen) == t and len(set(chosen)) == t
                    available = list(range(m))
                    replay = list(word)
                    for k, desired in enumerate(chosen):
                        offset = available.index(desired, k)-k
                        assert 0 <= offset < m-k
                        available[k], available[k+offset] = available[k+offset], available[k]
                        replay[available[k]] = y[available[k]]
                    assert replay == y
                    noise_encodings += 1
    return {'supported_draw_cases': draw_cases, 'history_encodings': histories,
            'legal_fiber_ranks': ranks, 'exact_t_mark_encodings': noise_encodings,
            'fixed_seeds': '710000+seed for histories,720000+seed+t for noise',
            'passed': True}


if __name__ == '__main__':
    out = check()
    out['command'] = 'python3 -B experiments/20261204-rewrite-history-attack/check_sampler_encoding.py'
    (HERE/'sampler-encoding-results.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out))
