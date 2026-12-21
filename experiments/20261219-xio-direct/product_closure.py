"""Q222. Saturate a product grammar under specified leaf edits and guards."""

from itertools import product


def mul(p, q):
    return tuple(p[y] for y in q)


def compose(parts):
    value = parts[0]
    for part in parts[1:]:
        value = mul(value, part)
    return value


class Limit(Exception):
    """The cap applies to grammars, not to the result of a trial edit."""


class ProductGrammar:
    """Nodes are numbered in postorder. A leaf record is a one-tuple of tokens.

    An internal record is the tuple of child actions, in displayed order.
    Actions, rather than tokens, are the keys at *every* node.
    """

    def __init__(self, tree, alphabet, start, cap):
        self.cap = cap
        self.children = []
        self.leaves = {}
        self.tables = []

        # Deep mirror stacks need not fit the interpreter's recursion limit.
        pending = [(tree, False)]
        ready = []
        while pending:
            node, closing = pending.pop()
            if isinstance(node, int):
                i = len(self.children)
                self.leaves[node] = i
                children = ()
                key = alphabet[node][start[node]]
                record = (start[node],)
            elif not closing:
                if len(node) < 2:
                    raise ValueError("use at least two children per internal node")
                pending.append((node, True))
                pending.extend((child, False) for child in reversed(node))
                continue
            else:
                children, record = zip(*ready[-len(node):])
                del ready[-len(node):]
                key = compose(record)
                i = len(self.children)
            self.children.append(children)
            self.tables.append({key: {record}})
            ready.append((i, key))

        self.alphabet = alphabet
        [(self.root, self.action)] = ready
        self.positions = {i: k for k, i in self.leaves.items()}
        assert tuple(self.leaves) == tuple(range(len(start)))

    def images(self, edit, guards):
        """For each old key list possible new ones with their new productions."""
        images = []
        for i, children in enumerate(self.children):
            change = {}
            for old, records in self.tables[i].items():
                outcomes = {}
                for record in records:
                    if children:
                        choices = [images[j].get(p, {}) for j, p in zip(children, record)]
                        for parts in product(*choices):
                            value = compose(parts)
                            if i not in guards or value == old:
                                outcomes.setdefault(value, set()).add(parts)
                    else:
                        p = self.positions[i]
                        token = record[0]
                        if p in edit and token not in edit[p]:
                            continue
                        new = edit[p][token] if p in edit else token
                        value = self.alphabet[p][new]
                        if i not in guards or value == old:
                            outcomes.setdefault(value, set()).add((new,))
                if outcomes:
                    change[old] = outcomes
            images.append(change)
        return images

    def step(self, edit, guards=()):
        """Only commit records extending to a complete accepted rewrite."""
        images = self.images(edit, set(guards) | {self.root})
        if self.action not in images[self.root]:
            return False
        # A new production may admit many old child keys. Recover all
        # compatible parent/child choices before changing the grammar.
        todo = {(self.root, self.action, self.action)}
        seen = set()
        added = False
        while todo:
            i, old, new = todo.pop()
            if (i, old, new) in seen:
                continue
            seen.add((i, old, new))
            records = images[i][old][new]
            children = self.children[i]
            if children:
                for prior in self.tables[i][old]:
                    for parts in records:
                        links = tuple(zip(children, prior, parts))
                        if all(b in images[j].get(a, {}) for j, a, b in links):
                            todo.update(links)
        for i, old, new in seen:
            target = self.tables[i].setdefault(new, set())
            if len(self.tables[i]) > self.cap:
                raise Limit
            count = len(target)
            target.update(images[i][old][new])
            added |= len(target) != count
        return added

    def saturate(self, rules):
        rounds = 0
        while True:
            rounds += 1
            added = False
            for edit, guards in rules:
                added |= self.step(edit, guards)
            if not added:
                return rounds

    def sizes(self):
        counts, least = [], []
        for i, children in enumerate(self.children):
            counts.append({})
            least.append({})
            for action, records in self.tables[i].items():
                total = 0
                best = None
                for record in records:
                    word, number = (), 1
                    if not children:
                        word = record
                    for j, p in zip(children, record):
                        number *= counts[j][p]
                        word += least[j][p]
                    total += number
                    if best is None or word < best:
                        best = word
                counts[i][action] = total
                least[i][action] = best
        return counts[self.root][self.action], least[self.root][self.action]
