"""Frozen GP1 compiler. All words use lexicographic symbol IDs 0,...,143.

Uniform integer unranking follows the exact deterministic parser return counts.
The asymptotic complexity is polynomial in m for the fixed dictionary. The
large fixed dictionary makes this prototype expensive on the linear schedule.
Only the coordinator may execute a mathematical job under the campaign limits.
"""
from collections import Counter, deque
from itertools import combinations, product
from secrets import randbits


COEFFICIENTS = ("I", "A", "B", "G")
SYMBOLS = tuple(
    (h, i, j, c)
    for h, i, j, c in product(range(6), range(3), range(3), COEFFICIENTS)
    if i != j
)
ID = {symbol: k for k, symbol in enumerate(SYMBOLS)}


def commutator(x, y):
    return x + y + x[::-1] + y[::-1]


def root_word(h, i, j, expression):
    """Expand a binary product tree to one shear, via third-block commutators."""
    if isinstance(expression, str):
        return (ID[h, i, j, expression],)
    k = 3 - i - j
    left, right = expression
    return commutator(root_word(h, i, k, left), root_word(h, k, j, right))


def mixed_word(h=0):
    unit = ("B", "A")
    e = root_word(h, 0, 1, unit)
    g = root_word(h, 0, 1, ((unit, "G"), unit))
    result = g + e
    for t in range(6):
        if t != h:
            transfer = root_word(t, 0, 1, "I")
            reverse = root_word(t, 1, 0, "I")
            result += commutator(commutator(g, transfer), reverse)
    return result


def certified_commute(a, b):
    h, i, j, c = a
    t, k, ell, d = b
    if h != t:
        return c != "G" and d != "G"
    return (j != k and ell != i) or (c == d == "A")


def dictionary(max_length):
    base = {(a, a) for a in range(144)} if max_length >= 2 else set()
    if max_length >= 4:
        for a, b in combinations(range(144), 2):
            if certified_commute(SYMBOLS[a], SYMBOLS[b]):
                base.add((a, b, a, b))
    if max_length >= 5:
        for a, (h, i, j, c) in enumerate(SYMBOLS):
            k = 3 - i - j
            x, y = ID[h, i, k, c], ID[h, k, j, "I"]
            base.add((x, y, x, y, a))
    if max_length >= 6:
        for i, j in ((0, 1), (1, 2), (2, 0)):
            base.add((ID[0, i, j, "I"], ID[0, j, i, "I"]) * 3)
    if max_length >= 622:
        base.add(mixed_word())
    result = set()
    for word in base:
        for orientation in (word, word[::-1]):
            result.update(orientation[k:] + orientation[:k] for k in range(len(word)))
    return result


class SuffixMachine:
    """Aho-Corasick states of all prefixes, with longest ending match."""
    def __init__(self, words, degree=144):
        self.degree = degree
        self.child = [{}]
        self.longest = [0]
        for word in words:
            if len(word) < 2:
                raise ValueError("GP1 requires relators of length at least two")
            state = 0
            for letter in word:
                if letter not in self.child[state]:
                    self.child[state][letter] = len(self.child)
                    self.child.append({})
                    self.longest.append(0)
                state = self.child[state][letter]
            self.longest[state] = len(word)
        self.failure = [0] * len(self.child)
        pending = deque(self.child[0].values())
        while pending:
            u = pending.popleft()
            for letter, v in self.child[u].items():
                parent_fallback = self.failure[u]
                while parent_fallback and letter not in self.child[parent_fallback]:
                    parent_fallback = self.failure[parent_fallback]
                fallback = self.child[parent_fallback].get(letter, 0)
                self.failure[v] = fallback
                self.longest[v] = max(self.longest[v], self.longest[fallback])
                pending.append(v)
        self._weights = {}

    def transition(self, state, letter):
        while state and letter not in self.child[state]:
            state = self.failure[state]
        return self.child[state].get(letter, 0)

    def weights(self, state):
        """Aggregate equal transitions while retaining all literal input weights."""
        if state not in self._weights:
            push, pop = Counter(), Counter()
            for letter in range(self.degree):
                dest = self.transition(state, letter)
                length = self.longest[dest]
                if length:
                    pop[length - 2] += 1
                else:
                    push[dest] += 1
            self._weights[state] = (push, pop)
        return self._weights[state]

    def advance(self, stack, letter):
        state = stack[-1] if stack else 0
        dest = self.transition(state, letter)
        length = self.longest[dest]
        if length:
            if length - 1 > len(stack):
                raise RuntimeError("suffix length exceeds actual height")
            return stack[:len(stack) - length + 1]
        return stack + (dest,)


class Decoder:
    """Build first-pop and empty-stack counts only on the reachable cone."""
    def __init__(self, machine, length):
        self.machine, self.length = machine, length
        # A nonempty stack state's shortest reachable depth gives a safe bound
        # on the remaining input length. Include every push successor as needed.
        first = [set() for _ in range(length + 1)]
        for state in machine.weights(0)[0]:
            if length >= 1:
                first[1].add(state)
        minimum = {}
        for d in range(1, length):
            for state in first[d]:
                if state in minimum:
                    continue
                minimum[state] = d
                first[d + 1].update(machine.weights(state)[0])
        self.pop = {}
        for n in range(1, length):
            for state, d in minimum.items():
                if d + n > length:
                    continue
                pushed, direct = machine.weights(state)
                if n == 1:
                    self.pop[state, n] = dict(direct)
                    continue
                ways = Counter()
                for dest, multiplicity in pushed.items():
                    popped = self.pop[dest, n - 1]
                    for overrun, count in popped.items():
                        if overrun:
                            ways[overrun - 1] += multiplicity * count
                    for j in range(1, n - 1):
                        stay = self.pop[dest, j].get(0, 0)
                        if stay:
                            for overrun, count in self.pop[state, n - 1 - j].items():
                                ways[overrun] += multiplicity * stay * count
                self.pop[state, n] = dict(ways)
        self.empty = [1]
        for n in range(1, length + 1):
            total = 0
            for dest, multiplicity in machine.weights(0)[0].items():
                for j in range(1, n):
                    total += multiplicity * self.pop[dest, j].get(0, 0) * self.empty[n - 1 - j]
            self.empty.append(total)

    def completions(self, stack, n):
        if not stack:
            return self.empty[n]
        # rows[d][k] is the number of accepted completions from stack[:d] with
        # k symbols. Only cells reachable within the original time budget occur.
        rows = [self.empty]
        for d, state in enumerate(stack, 1):
            limit = min(self.length - d, n)
            row = [0] * (limit + 1)
            for k in range(1, limit + 1):
                for j in range(1, k + 1):
                    for extra, ways in self.pop[state, j].items():
                        if extra < d:
                            row[k] += ways * rows[d - 1 - extra][k - j]
            rows.append(row)
        return rows[-1][n]

    def unrank(self, rank):
        if not 0 <= rank < self.empty[self.length]:
            raise ValueError("rank out of range")
        word, stack = [], ()
        for remaining in reversed(range(self.length)):
            for letter in range(self.machine.degree):
                next_stack = self.machine.advance(stack, letter)
                count = self.completions(next_stack, remaining)
                if rank < count:
                    word.append(letter)
                    stack = next_stack
                    break
                rank -= count
            else:
                raise RuntimeError("continuation count mismatch")
        if stack or rank:
            raise RuntimeError("wrong terminal configuration")
        return tuple(word)


def sample(s, bits=randbits):
    if not isinstance(s, int) or s < 15:
        raise ValueError("K144 requires integer s >= 15")
    length, security = 36 * s, 18 * s
    decoder = Decoder(SuffixMachine(dictionary(length)), length)
    count = decoder.empty[length]
    width = (count - 1).bit_length()
    for _ in range(security + 1):
        rank = bits(width)
        if rank < count:
            return decoder.unrank(rank)
    return (0,) * length
