"""Sparse linear-length triangular bridges. Literal gate indices are 0..n-2."""
from math import comb
from secrets import randbits


def identity_matrix(wires):
    """Columns as bit sets, column i has its own diagonal bit set."""
    return tuple(1 << i for i in range(wires))


def append_gate(columns, site):
    """Right multiply by I+E_{site,site+1} in zero-based indexing."""
    result = list(columns)
    result[site + 1] ^= columns[site]
    return tuple(result)


def is_identity(wires, word):
    cols = list(identity_matrix(wires))
    for site in word:
        cols[site + 1] ^= cols[site]
    return all(col == 1 << i for i, col in enumerate(cols))


def split_positions(positions, count, rank):
    """Choose a size-count subset of positions by binary branching in list order."""
    inside, outside = [], []
    for pos, index in enumerate(positions):
        take = comb(len(positions)-pos-1, count-1) if count else 0
        if rank < take:
            inside.append(index)
            count -= 1
        else:
            outside.append(index)
            rank -= take
    if count or rank:
        raise ArithmeticError("invalid subset rank")
    return inside, outside


class ShortRuns:
    """Counts of reached (endpoint, used-letter mask) at each depth."""

    def __init__(self, sites, max_length):
        self.sites = sites
        self.identity = identity_matrix(sites + 1)
        self.layers = [{(self.identity, 0): 1}]
        for _ in range(max_length):
            nxt = {}
            for (matrix, mask), weight in self.layers[-1].items():
                for site in range(sites):
                    child = (append_gate(matrix, site), mask | 1 << site)
                    nxt[child] = nxt.get(child, 0) + weight
            self.layers.append(nxt)

    def total(self, length):
        return self.layers[length].get((self.identity, (1 << self.sites) - 1), 0)

    def unrank(self, length, rank):
        if not 0 <= rank < self.total(length):
            raise ValueError("short-run rank out of range")
        matrix, mask = self.identity, (1 << self.sites) - 1
        word = [0] * length
        for depth in range(length, 0, -1):
            prior = self.layers[depth-1]
            found = False
            for site in range(self.sites):
                if mask & (1 << site):
                    parent = append_gate(matrix, site)
                    for parent_mask in (mask, mask ^ (1 << site)):
                        weight = prior.get((parent, parent_mask), 0)
                        if rank < weight:
                            matrix, mask = parent, parent_mask
                            word[depth-1] = site
                            found = True
                            break
                        rank -= weight
                if found:
                    break
            if not found:
                raise ArithmeticError("missing short-run predecessor")
        return word


class RunProposal:
    """Finite exact proposal with user-chosen local literal length cutoff."""

    def __init__(self, sites, length, cutoff):
        if any(type(x) is not int or x < 0 for x in (sites, length, cutoff)):
            raise ValueError("sites, length, cutoff must be nonnegative integers")
        self.sites, self.length = sites, length
        self.cutoff = min(cutoff, length)
        max_sites = min(sites, length // 2)
        self.parity = [[0] * (length+1) for _ in range(max_sites+1)]
        self.parity[0][0] = 1
        self.short = {}
        self.local = [[0] * (length+1) for _ in range(max_sites+1)]
        for j in range(1, max_sites+1):
            if 2*j <= self.cutoff:
                self.short[j] = ShortRuns(j, self.cutoff)
            for t in range(2*j, length+1, 2):
                parity = sum(comb(t, e)*self.parity[j-1][t-e] for e in range(2, t+1, 2))
                self.parity[j][t] = parity
                self.local[j][t] = self.short[j].total(t) if t <= self.cutoff else parity
        self.counts = [[0] * (length+1) for _ in range(sites+1)]
        self.counts[0][0] = 1
        for a in range(1, sites+1):
            for ell in range(0, length+1, 2):
                value = self.counts[a-1][ell]
                for _, _, _, _, _, size in self._bins(a, ell):
                    value += size
                self.counts[a][ell] = value

    def _bins(self, a, ell):
        for j in range(1, min(a, ell//2)+1):
            rest = max(0, a-j-1)
            for t in range(2*j, ell+1, 2):
                subcount = self.local[j][t]
                restcount = self.counts[rest][ell-t]
                size = comb(ell,t)*subcount*restcount
                if size:
                    yield j, t, rest, subcount, restcount, size

    @property
    def total(self):
        return self.counts[self.sites][self.length]

    def _unrank_parity(self, j, length, rank):
        slots = list(range(length))
        word = [0] * length
        while j:
            ell = len(slots)
            for count in range(2, ell+1, 2):
                restcount = self.parity[j-1][ell-count]
                weight = comb(ell, count)*restcount
                if rank < weight:
                    subset_rank, rank = divmod(rank, restcount)
                    used, slots = split_positions(slots, count, subset_rank)
                    for i in used:
                        word[i] = j-1
                    break
                rank -= weight
            else:
                raise ArithmeticError("missing even multiplicity")
            j -= 1
        return word

    def unrank(self, rank):
        if not 0 <= rank < self.total:
            raise ValueError("proposal rank out of range")
        a = self.sites
        slots = list(range(self.length))
        word = [0] * self.length
        while slots:
            ell = len(slots)
            first = self.sites-a
            unused = self.counts[a-1][ell]
            if rank < unused:
                a -= 1
                continue
            rank -= unused
            for j, t, rest, subcount, restcount, weight in self._bins(a, ell):
                if rank < weight:
                    pair_rank, rank = divmod(rank, restcount)
                    subset_rank, local_rank = divmod(pair_rank, subcount)
                    used, slots = split_positions(slots, t, subset_rank)
                    if t <= self.cutoff:
                        local_word = self.short[j].unrank(t, local_rank)
                    else:
                        local_word = self._unrank_parity(j, t, local_rank)
                    for pos, site in zip(used, local_word):
                        word[pos] = first + site
                    a = rest
                    break
                rank -= weight
            else:
                raise ArithmeticError("missing first run")
        return tuple(word)


def short_length_cutoff(q, length):
    ceiling_argument = 2*(q+1)**2*(length+1)
    return min(length, 2*(ceiling_argument-1).bit_length())


def sparse_sample(n, length, *, precision=None, draw_bits=randbits):
    """Uniform bridge in expectation, or strictly TV <=2^-precision.

    Supports L <= (n-1)/16 and all the separately declared elementary cases.
    Uses fresh independent fair bits for every draw.
    """
    if type(n) is not int or n < 1 or type(length) is not int or length < 0:
        raise ValueError("n must be positive and length nonnegative")
    if precision is not None and (type(precision) is not int or precision < 1):
        raise ValueError("precision must be positive")
    if length == 0:
        return ()
    q = n-1
    if not q or length % 2:
        raise ValueError("infeasible length")
    if q == 1:
        return (0,) * length
    if length != 2 and 16*length > q:
        raise ValueError("length outside the proved sparse regime")
    proposal = RunProposal(q, length, short_length_cutoff(q, length))
    width = (proposal.total-1).bit_length()
    if not width:
        return proposal.unrank(0)
    attempts = 0
    while precision is None or attempts < 3*precision:
        rank = draw_bits(width)
        if rank < proposal.total:
            word = proposal.unrank(rank)
            if is_identity(n, word):
                return word
        if precision is not None:
            attempts += 1
    return (0,) * length
