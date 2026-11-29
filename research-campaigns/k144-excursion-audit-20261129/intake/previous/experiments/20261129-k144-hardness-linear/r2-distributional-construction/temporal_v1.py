"""Time-dependent J-coset transport. The J bound is theoretical and impractical."""
from collections import defaultdict
from functools import lru_cache
from itertools import permutations, product
from math import factorial
from secrets import randbits

import cosets_v2 as c
import currents_v1 as lit


def first_witness(s, word):
    # Find a moved valid point. Moved-valid-input formula allocates its initial
    # six 3s-bit fields consecutively starting with literal variable 2.
    f = c.short.trajectory(s, word)
    if not c.short.satisfiable(f):
        raise ValueError("no inequality witness")
    point = [0]*6
    for h in range(6):
        for bit in range(3*s):
            var = 2 + h*3*s + bit
            f.require(-var)
            if not c.short.satisfiable(f):
                f.clauses.pop()
                f.require(var)
                point[h] |= 1<<bit
    return tuple(point)


class Hecke:
    def __init__(self, s, j_symbols=c.NO_SHIFT, alphabet=tuple(range(144))):
        self.s = s
        self.alphabet = tuple(alphabet)
        self.j_symbols = tuple(j_symbols)
        self.reps = c.subgroup_words(s,self.j_symbols)
        n = len(self.reps)

        @lru_cache(maxsize=None)
        def equivalent(v,w):
            return c.short.identity(s,v+w[::-1])

        def member(w):
            return next((i for i,r in enumerate(self.reps) if equivalent(w,r)),None)

        self.multiply = [[member(v+w) for w in self.reps] for v in self.reps]
        self.inv = [member(v[::-1]) for v in self.reps]
        self.j_index = {a:member((a,)) for a in self.j_symbols}
        self.tokens = [()]
        self.steps = {}
        self.by_token = defaultdict(lambda: defaultdict(list))
        for j,r in enumerate(self.reps):
            for a in self.alphabet:
                raw = r+(a,)
                for tok,tau in enumerate(self.tokens):
                    k = member(tau[::-1]+raw)
                    if k is not None:
                        break
                else:
                    tok,k = len(self.tokens),0
                    self.tokens.append(raw)
                self.steps[j,a] = (tok,k)
                self.by_token[tok][j].append((a,k))

        # Probe completeness follows from explicit witnesses for every pair
        # still tied. Try simple valid basis probes before the general witness.
        self.probes = []
        images = [[] for _ in self.reps]
        candidates = [tuple(1<<i if h==t else 1 for h in range(6))
                      for t in range(6) for i in range(3*s)]
        for i in range(n):
            for j in range(i):
                if images[i] != images[j]:
                    continue
                p = next((x for x in candidates if c.apply_point(s,self.reps[i],x) !=
                          c.apply_point(s,self.reps[j],x)),None)
                if p is None:
                    p = first_witness(s,self.reps[i][::-1]+self.reps[j])
                self.probes.append(p)
                for k,w in enumerate(self.reps):
                    images[k].append(c.apply_point(s,w,p))
        self.signatures = {tuple(vals):i for i,vals in enumerate(images)}
        if len(self.signatures) != n:
            raise RuntimeError("incomplete separating probes")

    def encode(self, word):
        tokens = []
        j = 0
        for a in word:
            token,j = self.steps[j,a]
            tokens.append(token)
        return tuple(tokens),j

    def reference_product(self, tokens):
        word = tuple(a for token in tokens for a in self.tokens[token])
        sig = tuple(c.apply_point(self.s,word,p) for p in self.probes)
        # Correct only on promised J-returns. No such promise is inferred
        # from accidental agreement of arbitrary inputs on these probes.
        return self.signatures[sig]

    def fiber(self, tokens, endpoint, bits=randbits, rank=None):
        j_target = self.multiply[self.inv[self.reference_product(tokens)]][endpoint]
        n = len(self.reps)
        counts = [[int(j==j_target) for j in range(n)]]
        for token in reversed(tokens):
            old = counts[-1]
            counts.append([sum(old[k] for a,k in self.by_token[token][j]) for j in range(n)])
        total = counts[-1][0]
        if total <= 0:
            raise ValueError("empty endpoint fiber")
        if rank is None:
            rank = lit.choice(total,18*self.s,bits)
        if not 0 <= rank < total:
            raise ValueError("rank outside fiber")
        j,word = 0,[]
        for i,token in enumerate(tokens):
            for a,k in self.by_token[token][j]:
                weight = counts[len(tokens)-i-1][k]
                if rank < weight:
                    j = k
                    word.append(a)
                    break
                rank -= weight
            else:
                raise RuntimeError("inconsistent fiber counts")
        return tuple(word),total


def certified_dictionary(s, m):
    d = set()
    cutoff = min(m,(s+1).bit_length()-1)
    for length in range(2,cutoff+1):
        for word in product(range(144), repeat=length):
            if c.short.identity(s,word):
                d.add(word)
    for a,(h,i,j,coeff) in enumerate(lit.SYMBOLS):
        d.add((a,a))
        k = 3-i-j
        x,y = lit.ID[h,i,k,coeff], lit.ID[h,k,j,"I"]
        d.add((x,y,x,y,a))
    for h in range(6):
        for i,j in lit.ROOTS:
            d.add(lit.batched(h,i,j))
            d.add(c.singer_relation(h,i,j))
    for axes in permutations(range(6),3):
        d.add(lit.triangle(*axes))
    result = set()
    for word in d:
        if len(word)<=m:
            for orientation in (word,word[::-1]):
                result.update(orientation[i:]+orientation[:i] for i in range(len(word)))
    return tuple(sorted(result))


class Histories:
    """Uniform integer rank of plane histories, with word multiplicity retained."""
    def __init__(self, table, dictionary, m):
        self.table = table
        self.m = m
        self.by_len = defaultdict(list)
        for w in dictionary:
            if not 2 <= len(w) <= m:
                raise ValueError("invalid polygon perimeter")
            self.by_len[len(w)].append(tuple(w))
        largest = max(self.by_len,default=1)
        self.power = [[int(n==0) for n in range(m+1)] for k in range(largest+1)]
        self.closed = self.power[1]
        self.open = [1]
        for n in range(1,m+1):
            self.closed[n] = sum(len(words)*self.power[k][n-k] for k,words in self.by_len.items() if k<=n)
            for k in range(2,largest+1):
                self.power[k][n] = sum(self.closed[j]*self.power[k-1][n-j] for j in range(n+1))
            self.open.append(self.closed[n] + len(table.j_symbols)*sum(
                self.closed[j]*self.open[n-j-1] for j in range(n)))

    def forest(self, k, length, rank):
        result = []
        while k:
            for size in range(length+1):
                suffix = self.power[k-1][length-size]
                count = self.closed[size]*suffix
                if rank < count:
                    picked,rank = divmod(rank,suffix)
                    result.append(("closed",size,picked))
                    length -= size
                    k -= 1
                    break
                rank -= count
            else:
                raise ArithmeticError("bad ordered forest rank")
        return result

    def unrank(self, rank):
        if not 0 <= rank < self.open[self.m]:
            raise ValueError("bad history rank")
        tasks = [("open",self.m,rank)]
        word = []
        boundary = 0
        while tasks:
            kind,n,r = tasks.pop()
            if kind == "emit":
                word.append(n)
                if r:
                    boundary = self.table.multiply[boundary][self.table.j_index[n]]
                continue
            if n == 0:
                continue
            if kind == "open":
                if r < self.closed[n]:
                    tasks.append(("closed",n,r))
                    continue
                r -= self.closed[n]
                for j in range(n):
                    suffix = self.open[n-j-1]
                    unit = len(self.table.j_symbols)*suffix
                    count = self.closed[j]*unit
                    if r<count:
                        left,r = divmod(r,unit)
                        sel,right = divmod(r,suffix)
                        tasks.extend((("open",n-j-1,right),("emit",self.table.j_symbols[sel],1),
                                      ("closed",j,left)))
                        break
                    r -= count
                else:
                    raise ArithmeticError("bad open history")
                continue
            for k,words in self.by_len.items():
                if k>n:
                    continue
                slots = self.power[k][n-k]
                count = len(words)*slots
                if r<count:
                    ix,r = divmod(r,slots)
                    children = self.forest(k,n-k,r)
                    ordered = []
                    for a,child in zip(words[ix],children):
                        ordered.extend((("emit",a,0),child))
                    tasks.extend(reversed(ordered))
                    break
                r -= count
            else:
                raise ArithmeticError("bad closed history")
        return tuple(word),boundary


def configuration(hist, bits=randbits):
    """Bounded approximation to independent histories conditioned on a matching."""
    table = hist.table
    k,m = len(table.reps),hist.m
    tries = k**k * (18*table.s+1)
    # This also covers every rank in the whole bounded inner loop by coupling.
    safety = 18*table.s + (k*tries+1).bit_length() + 4
    for _ in range(tries):
        dest,rows = [],[]
        for j in range(k):
            w,h = hist.unrank(lit.choice(hist.open[m],safety,bits))
            dest.append(table.multiply[j][h])
            rows.append(table.encode(w)[0])
        if len(set(dest)) == k:
            return tuple(dest),tuple(rows)
    # A deterministic valid matching. Its words are identity, and histories
    # exist because the declared alphabet contains each doubled polygon.
    a = table.j_symbols[0]
    row = table.encode((a,)*m)[0]
    return tuple(range(k)), (row,)*k


def extract(table, m, configurations, bits=randbits):
    for pi,rows in configurations:
        if pi[0] == 0:
            return table.fiber(rows[0],0,bits)[0]
    return (table.j_symbols[0],)*m


def sample(s, bits=randbits):
    if type(s) is not int or s<15:
        raise ValueError("s must be at least 15")
    m = 36*s
    table = Hecke(s)
    hist = Histories(table,certified_dictionary(s,m),m)
    tries = factorial(len(table.reps)) * (18*s + 1)
    return extract(table,m,(configuration(hist,bits) for _ in range(tries)),bits)
