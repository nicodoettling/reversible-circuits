"""Q223. Simultaneous canonical frames for tuples of permutation tables.

Each edge is (left vertex, right vertex, action). At each vertex
give a commuting family of involutions, with independent masks.
"""

from collections import deque


def basis(masks):
    pivots = {}
    for value in masks:
        while value:
            i = value.bit_length() - 1
            if i not in pivots:
                pivots[i] = value
                break
            value ^= pivots[i]
    return tuple(pivots[i] for i in sorted(pivots))


class Frames:
    def __init__(self, generators):
        self.items = [(vertex, g) for vertex, gs in enumerate(generators) for g in gs]
        self.bits = tuple(1 << i for i in range(len(self.items)))

    def point(self, vertex, mask, x):
        while mask:
            bit = mask & -mask
            v, g = self.items[bit.bit_length()-1]
            if v == vertex:
                x = g[x]
            mask ^= bit
        return x

    def change(self, edges, mask):
        return tuple((left, right, tuple(
            self.point(left, mask, p[self.point(right, mask, x)])
            for x in range(len(p)))) for left, right, p in edges)

    def act(self, edge, mask, cell):
        left, right, _ = edge
        x, y = cell
        return self.point(right, mask, x), self.point(left, mask, y)

    def orbit(self, edge, point, directions):
        queue = deque([point])
        masks = {point: 0}
        fixed = []
        while queue:
            x = queue.popleft()
            for a in directions:
                y = self.act(edge, a, x)
                step = masks[x] ^ a
                if y in masks:
                    fixed.append(step ^ masks[y])
                else:
                    masks[y] = step
                    queue.append(y)
        return masks, basis(fixed)

    def cells(self, edge):
        # Omit full-group orbits disjoint from the graph of this permutation.
        _, _, p = edge
        seen = set()
        cells = []
        for point in enumerate(p):
            if point not in seen:
                orbit, _ = self.orbit(edge, point, self.bits)
                seen.update(orbit)
                cells.append(tuple(sorted(orbit)))
        return sorted(cells)

    def canonical(self, edges):
        offset, remaining = 0, self.bits
        for edge in edges:
            p = edge[2]
            for cell in self.cells(edge):
                shifts, kernel = self.orbit(edge, cell[0], remaining)
                best = None
                same = []
                for a in shifts.values():
                    image = tuple(int(p[x] == y) for x, y in
                                  (self.act(edge, a ^ offset, point) for point in cell))
                    if best is None or image < best:
                        best, same = image, [a]
                    elif image == best:
                        same.append(a)
                offset ^= same[0]
                remaining = basis((*kernel, *(a ^ same[0] for a in same[1:])))
                if not remaining:
                    return self.change(edges, offset), offset, ()
        return self.change(edges, offset), offset, remaining

    def transport(self, source, target):
        p, a, fixed = self.canonical(source)
        q, b, _ = self.canonical(target)
        if p != q:
            return None
        return a ^ b, fixed
