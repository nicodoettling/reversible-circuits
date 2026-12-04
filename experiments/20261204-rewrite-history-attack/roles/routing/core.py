"""Exact compact NCT K, rightmost-first products; stdlib only.

Uniform distinct NOT/CNOT/Toffoli instructions. Exact same-product refresh
using a weighted meet-in-the-middle join; no rejection truncation.
"""
import itertools
import random
import time
from collections import defaultdict


def inverse(p):
    out = bytearray(len(p))
    for i, j in enumerate(p):
        out[j] = i
    return bytes(out)


def table(p):
    return p + bytes(range(len(p), 256))


def compose(p, q):
    return q.translate(table(p))


class Core:
    def __init__(self, n):
        if not 1 <= n <= 8:
            raise ValueError('byte-permutation diagnostic supports 1 <= n <= 8')
        self.n = n
        self.identity = bytes(range(1 << n))
        self.alphabet = []
        self.gates = []
        for target in range(n):
            others = [i for i in range(n) if i != target]
            for k in range(min(2, n-1)+1):
                for controls in itertools.combinations(others, k):
                    self.alphabet.append((target, controls))
                    self.gates.append(bytes(x ^ (1 << target) if all(x & (1 << c) for c in controls) else x
                                            for x in range(1 << n)))
        self.d = len(self.gates)
        self.tables = [table(g) for g in self.gates]
        self.buckets = [{self.identity: [()] }]
        for length in (1, 2, 3):
            layer = defaultdict(list)
            # Prepending lets the inner permutation composition use a C-level translate.
            for p, words in self.buckets[-1].items():
                for gi, gt in enumerate(self.tables):
                    product = p.translate(gt)
                    layer[product].extend((gi,)+w for w in words)
            self.buckets.append(dict(layer))
        self.prefixes = {}
        for length in (1, 2):
            self.prefixes[length] = [(table(inverse(p)), words) for p, words in self.buckets[length].items()]

    def evaluate(self, word):
        p = self.identity
        for gi in reversed(word):
            p = p.translate(self.tables[gi])
        return p

    @staticmethod
    def is_palindrome(word):
        return tuple(word) == tuple(reversed(word))

    def fiber_options(self, block):
        r = len(block)
        if r not in (2, 3, 4, 5):
            raise ValueError('r must be 2,3,4,5')
        target = self.evaluate(block)
        a = r//2
        right = self.buckets[r-a]
        options = []
        total = 0
        for pinv, left_words in self.prefixes[a]:
            right_words = right.get(target.translate(pinv))
            if right_words:
                weight = len(left_words) * len(right_words)
                total += weight
                options.append((left_words, right_words, weight))
        assert total > 0
        return options, total

    def fiber_refresh(self, block, rng):
        options, total = self.fiber_options(block)
        choice = rng.randrange(total)
        for left, right, weight in options:
            if choice < weight:
                i, j = divmod(choice, len(right))
                return left[i]+right[j]
            choice -= weight
        raise AssertionError('unreachable')

    def generate(self, m, T, seed):
        if m < 0 or m % 2 or T < 0:
            raise ValueError('even nonnegative m and nonnegative T required')
        rng = random.Random(seed)
        half = tuple(rng.randrange(self.d) for _ in range(m//2))
        seed_word = half + half[::-1]
        word = list(seed_word)
        history = []
        lengths = [r for r in (2,3,4,5) if r <= m]
        for step in range(T):
            if not lengths or rng.randrange(2) == 0:
                continue
            r = rng.choice(lengths)
            i = rng.randrange(m-r+1)
            old = tuple(word[i:i+r])
            new = self.fiber_refresh(old, rng)
            if old != new:
                history.append((i, old, new))
                word[i:i+r] = new
        return tuple(word), seed_word, history

    def verify_path(self, start, history, target=None, max_steps=None):
        if max_steps is not None and len(history) > max_steps:
            return False
        word = list(start)
        for i, old, new in history:
            old, new = tuple(old), tuple(new)
            if len(old) not in (2,3,4,5) or len(new) != len(old):
                return False
            if i < 0 or i+len(old) > len(word) or tuple(word[i:i+len(old)]) != old:
                return False
            if any(not isinstance(g,int) or not 0 <= g < self.d for g in new):
                return False
            if self.evaluate(old) != self.evaluate(new):
                return False
            word[i:i+len(old)] = new
        return target is None or tuple(word) == tuple(target)

    @staticmethod
    def reverse_path(history):
        return [(i, new, old) for i, old, new in reversed(history)]


def validate():
    checked = 0
    for n in (1,2,3,4):
        c = Core(n)
        assert len(set(c.gates)) == c.d
        assert all(compose(g,g) == c.identity for g in c.gates)
        for length in (1,2,3):
            assert sum(map(len,c.buckets[length].values())) == c.d**length
            for p, words in c.buckets[length].items():
                for w in words:
                    assert c.evaluate(w) == p
                    checked += 1
        rng = random.Random(704+n)
        for r in (2,3,4,5):
            for rep in range(10):
                b = tuple(rng.randrange(c.d) for _ in range(r))
                options, total = c.fiber_options(b)
                assert any(b == x+y for left,right,_ in options for x in left for y in right)
                for _ in range(10):
                    w = c.fiber_refresh(b,rng)
                    assert c.evaluate(w) == c.evaluate(b)
                if n <= 2:
                    exact = sum(c.evaluate(w) == c.evaluate(b) for w in itertools.product(range(c.d),repeat=r))
                    assert total == exact
        for m in (0,2,4,6,16):
            w, b, path = c.generate(m,50,1234+m)
            assert c.evaluate(w) == c.identity
            assert c.verify_path(b,path,w,max_steps=50)
            assert c.verify_path(w,c.reverse_path(path),b,max_steps=50)
    return {'status':'passed','bucket_word_checks':checked}


if __name__ == '__main__':
    import json
    started=time.perf_counter()
    print(json.dumps({**validate(),'elapsed_seconds':time.perf_counter()-started}))
