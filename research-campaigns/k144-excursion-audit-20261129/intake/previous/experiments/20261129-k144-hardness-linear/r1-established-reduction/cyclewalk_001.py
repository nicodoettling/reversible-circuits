"""A bounded first-return compiler for the frozen K144 target.

The standalone path simulates the random-permutation side on demand, with a
fixed fair-bit budget per fresh rank. The oracle entry point also accepts a
keyed forward PRP. The concrete membership certificate is sound and partial.
"""

import argparse
import json
import secrets


D = 144
ROOTS = tuple((i, j) for i in range(3) for j in range(3) if i != j)


def dimensions(s):
    if not isinstance(s, int) or s < 15:
        raise ValueError("s must be an integer at least 15")
    length = 36 * s
    ranks = D**length
    bits = (ranks - 1).bit_length()
    bits += bits % 2
    return length, ranks, bits


def decode(rank, length):
    word = [0] * length
    for i in range(length - 1, -1, -1):
        rank, word[i] = divmod(rank, D)
    if rank:
        raise ValueError("rank exceeds word domain")
    return tuple(word)


def free_identity(word):
    stack = []
    for gate in word:
        if stack and stack[-1] == gate:
            stack.pop()
        else:
            stack.append(gate)
    return not stack


def constant_identity(s, word):
    if any(gate % 4 == 3 for gate in word):
        return False
    axes = [[] for _ in range(6)]
    for gate in reversed(word):
        axis, within = divmod(gate, 24)
        root, coeff = divmod(within, 4)
        i, j = ROOTS[root]
        axes[axis].append((i, j, coeff))
    for gates in axes:
        if not gates:
            continue
        for index in range(3 * s):
            block, bit = divmod(index, s)
            original = [0, 0, 0]
            original[block] = 1 << bit
            point = original.copy()
            for i, j, coeff in gates:
                source = point[j]
                if coeff == 1:
                    source = (source & 1) << 1
                elif coeff == 2:
                    source = (source >> 1) | ((source & 1) << (s - 1))
                point[i] ^= source
            if point != original:
                return False
    return True


def certified(s, word):
    return free_identity(word) or constant_identity(s, word)


def compile_with_permutation(s, forward, tries=None):
    length, ranks, bits = dimensions(s)
    tries = s if tries is None else tries
    if not isinstance(tries, int) or not 0 <= tries <= s * s:
        raise ValueError("the trial count must be between zero and s squared")
    rank = 0
    for _ in range(tries):
        rank = forward(rank)
        if not 0 <= rank < 1 << bits:
            raise ValueError("permutation oracle gave an out-of-range rank")
        if rank < ranks:
            word = decode(rank, length)
            if certified(s, word):
                return word
    return (0,) * length


class BoundedLazyPermutation:
    """Simulate the forward answers of a random permutation on fresh queries."""

    def __init__(self, bits, extra, getbits):
        self.size = 1 << bits
        self.draw_width = bits + extra
        self.getbits = getbits
        self.assigned = {}
        self.used = []

    def __call__(self, rank):
        if rank in self.assigned:
            return self.assigned[rank]
        available = self.size - len(self.used)
        index = self.getbits(self.draw_width) % available
        for existing in self.used:
            if existing > index:
                break
            index += 1
        self.assigned[rank] = index
        self.used.append(index)
        self.used.sort()
        return index


def compile_ideal_control(s, getbits=secrets.randbits, tries=None):
    _, _, bits = dimensions(s)
    forward = BoundedLazyPermutation(bits, 18 * s, getbits)
    return compile_with_permutation(s, forward, tries)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s", type=int)
    parser.add_argument("--tries", type=int)
    args = parser.parse_args()
    print(json.dumps(compile_ideal_control(args.s, tries=args.tries)))
