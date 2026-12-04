"""Frozen public NCT encoder model; standard library, bit-sliced batches."""
import hashlib
import json
import random


def circuit(n, seed, length=None):
    rng = random.Random(seed)
    gates = []
    for _ in range(n**3 if length is None else length):
        kind = rng.randrange(3)
        wires = rng.sample(range(n), kind + 1)
        target = wires[0]
        controls = tuple(sorted(wires[1:]))
        gates.append((target, controls))
    return gates


def evaluate(gates, value, reverse=False):
    for target, controls in reversed(gates) if reverse else gates:
        if all((value >> c) & 1 for c in controls):
            value ^= 1 << target
    return value


def pack(values, n):
    # Building byte arrays avoids repeated quadratic big-int append work.
    count = len(values)
    rows = [bytearray((count+7)//8) for _ in range(n)]
    for j, value in enumerate(values):
        mask, offset = 1 << (j & 7), j >> 3
        for i in range(n):
            if value >> i & 1:
                rows[i][offset] |= mask
    return [int.from_bytes(row, 'little') for row in rows]


def unpack(rows, count):
    data = [row.to_bytes((count+7)//8, 'little') for row in rows]
    result = []
    for j in range(count):
        offset, bit = j >> 3, j & 7
        result.append(sum(((row[offset] >> bit) & 1) << i
                          for i, row in enumerate(data)))
    return result


def evaluate_rows(gates, rows, count, reverse=False):
    rows = list(rows)
    mask = (1 << count)-1
    for target, controls in reversed(gates) if reverse else gates:
        if not controls:
            rows[target] ^= mask
        elif len(controls) == 1:
            rows[target] ^= rows[controls[0]]
        else:
            rows[target] ^= rows[controls[0]] & rows[controls[1]]
    return rows


def evaluate_many(gates, values, n, reverse=False):
    return unpack(evaluate_rows(gates, pack(values, n), len(values), reverse),
                  len(values))


def challenge_rows(gates, n, count, seed, real=True, noise=True):
    rng = random.Random(seed)
    if not real:
        return [rng.getrandbits(count) for _ in range(n)]
    rows = [rng.getrandbits(count) if i < n//4 else 0 for i in range(n)]
    rows = evaluate_rows(gates, rows, count)
    if noise:
        for i in range(n):
            # Four independent fair bits all one gives EXACT Bernoulli(1/16).
            rows[i] ^= (rng.getrandbits(count) & rng.getrandbits(count)
                        & rng.getrandbits(count) & rng.getrandbits(count))
    return rows


def challenge_values(gates, n, count, seed, real=True, noise=True):
    return unpack(challenge_rows(gates,n,count,seed,real,noise),count)


def fingerprint(gates):
    return hashlib.sha256(json.dumps(gates,separators=(',',':')).encode()).hexdigest()


def validate():
    rng = random.Random(5431)
    cases = 0
    for n in (3,4,8,12):
        gates = circuit(n, n+1921)
        values = [rng.getrandbits(n) for _ in range(129)]
        direct = [evaluate(gates,x) for x in values]
        assert evaluate_many(gates,values,n) == direct
        assert evaluate_many(gates,direct,n,True) == values
        assert [evaluate(gates,x,True) for x in direct] == values
        cases += len(values)
    return cases


if __name__ == '__main__':
    print(json.dumps({'scalar_batch_roundtrips':validate()}))
