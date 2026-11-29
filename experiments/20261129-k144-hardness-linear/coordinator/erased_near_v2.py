"""Extract a fixed-length identity from an unweighted near-endpoint source."""
from itertools import product
from pathlib import Path
from secrets import randbits
import sys

import clock_fiber_v1 as clock
from core_fiber_v1 import reduce_word

ROLE = Path(__file__).resolve().parents[1] / "r2-distributional-construction"
sys.path.insert(0, str(ROLE))
import temporal_v1 as finite


def k_for(s):
    if type(s) is not int or s < 15:
        raise ValueError("s outside M1")
    return 2*(((s+1).bit_length()-1)//4)


def rank_word(rank,k,alphabet):
    answer = []
    for _ in range(k):
        rank,j = divmod(rank,len(alphabet))
        answer.append(alphabet[j])
    if rank:
        raise ValueError("out-of-range literal rank")
    return tuple(answer)


class ShortBall:
    """Separate promised short endpoints by exact short-word comparisons."""
    def __init__(self,s,k,alphabet=tuple(range(144))):
        self.s = s
        self.probes = []
        self.reps = []
        self.signatures = {}
        for word in product(alphabet,repeat=k):
            signature = self.signature(word)
            if signature in self.signatures:
                other = self.signatures[signature]
                delta = other[::-1]+word
                if finite.c.short.identity(s,delta):
                    continue
                point = finite.first_witness(s,delta)
                self.probes.append(point)
                self.signatures = {self.signature(w):w for w in self.reps}
                signature = self.signature(word)
            self.reps.append(word)
            self.signatures[signature] = word

    def signature(self,word):
        return tuple(finite.c.apply_point(self.s,word,p) for p in self.probes)

    def promised_rep(self,word):
        return self.signatures[self.signature(word)]


def fault_walk(s,k,bits=randbits):
    """Open process independent of a word sampler. Also retain a short witness."""
    a,b = clock.INDEX[0,0,1,"I"],clock.INDEX[0,0,2,"I"]
    cells = (36*s-k)//2
    t = max(0,(k-2)//4)
    # Draw t positions without replacement with bounded integer ranks.
    positions = list(range(cells))
    for i in range(t):
        j = i+clock.weighted_rank(cells-i,18*s,bits)
        positions[i],positions[j] = positions[j],positions[i]
    damaged = set(positions[:t])
    word,rep = [],[]
    odd = False
    for i in range(cells):
        if i in damaged:
            if odd:
                rep.extend((a,b))
                odd = False
            cell = tuple(clock.weighted_rank(144,18*s,bits) for _ in range(2))
            rep.extend(cell)
        elif i%3 == 2:
            cell = tuple((a,b)[bits(1)] for _ in range(2))
            odd ^= cell[0] != cell[1]
        else:
            x = clock.weighted_rank(144,18*s,bits)
            cell = (x,x)
        word.extend(cell)
    if odd:
        rep.extend((a,b))
    assert len(rep) <= k and (k-len(rep))%2 == 0
    return tuple(word),tuple(rep)


def short_identity(s,word):
    word = reduce_word(word)
    if not word:
        return True
    for axis in range(6):
        for j in (0,s,2*s):
            p = tuple((1<<j) if h==axis else 1 for h in range(6))
            if finite.c.apply_point(s,word,p) != p:
                return False
    return finite.c.short.identity(s,word)


def extract(s,k,next_open,bits=randbits,alphabet=tuple(range(144)),rotate=True):
    """next_open returns (exterior word, short rep for its endpoint)."""
    total = len(alphabet)**k
    width = (total-1).bit_length()
    for _ in range((1<<width)*(18*s+1)):
        w,rep = next_open()
        u = bits(width)
        if u >= total:
            continue
        z = rank_word(u,k,alphabet)
        if not short_identity(s,rep+z):
            continue
        out = w+z
        if rotate:
            i = clock.weighted_rank(len(out),18*s,bits)
            out = out[i:]+out[:i]
        return out
    return (alphabet[0],)*(36*s)


def sample(s,bits=randbits):
    k = k_for(s)
    return extract(s,k,lambda:fault_walk(s,k,bits),bits)


def extract_challenge(s,next_near,bits=randbits):
    k = k_for(s)
    ball = ShortBall(s,k)
    def annotated():
        word = next_near()
        return word,ball.promised_rep(word)
    return extract(s,k,annotated,bits)
