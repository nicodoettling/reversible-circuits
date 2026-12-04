"""Independent scalar checks and exact finite quadratic-code audit."""
import importlib.util
import json
import math
import random
import time
from datetime import datetime, timezone
from pathlib import Path

from core import circuit, evaluate, evaluate_many, fingerprint, pack, validate
from bounded_error_attack import decode
from quadratic_constraints import features, null_vectors


def low_pivot_rank(rows):
    basis = {}
    for row in rows:
        while row:
            pivot = (row & -row).bit_length() - 1
            if pivot in basis:
                row ^= basis[pivot]
            else:
                basis[pivot] = row
                break
    return len(basis)


def emit(value):
    value['utc'] = datetime.now(timezone.utc).isoformat()
    print(json.dumps(value, sort_keys=True), flush=True)


def main():
    start = time.perf_counter()
    checked = 0
    for n in (4, 8, 12):
        gates = circuit(n, 7021+n)
        book = [evaluate(gates, s) for s in range(1 << (n//4))]
        values = list(range(1 << n)) if n <= 8 else list(range(0, 1 << n, 17))
        for radius in (0, 1, 2):
            for begin in range(0, len(values), 32):
                ys = values[begin:begin+32]
                fast, _ = decode(gates, n, ys, radius)
                slow = [min((y ^ x).bit_count() for x in book) <= radius for y in ys]
                assert fast == slow
                checked += len(ys)
    emit(dict(kind='independent_scalar_decoding', checked=checked,
              core_roundtrips=validate(), seconds=time.perf_counter()-start))

    rng = random.Random(190721)
    for dimension in (1, 2, 5, 16, 47):
        for count in (0, 1, 5, 20, 60):
            rows = [rng.getrandbits(dimension) for _ in range(count)]
            rank, vectors = null_vectors(rows, dimension, limit=dimension)
            assert rank == low_pivot_rank(rows)
            assert len(vectors) == dimension-rank
            assert low_pivot_rank(vectors) == len(vectors)
            assert all((v & x).bit_count() % 2 == 0 for v in vectors for x in rows)
    emit(dict(kind='independent_kernel_validation', cases=25, seed=190721))

    for n in (24, 32, 48):
        for seed in (809, 907, 1009):
            clock = time.perf_counter()
            gates = circuit(n, seed)
            book = evaluate_many(gates, list(range(1 << (n//4))), n)
            dimension = 1+n+n*(n-1)//2
            rows = [features(v, n) for v in book]
            rank, vectors = null_vectors(rows, dimension, limit=dimension)
            assert rank == low_pivot_rank(rows)
            assert all((v & x).bit_count() % 2 == 0 for v in vectors for x in rows)
            emit(dict(kind='complete_codebook_quadratic_rank', n=n, k=n//4,
                      seed=seed, gate_sha256=fingerprint(gates),
                      codebook_size=len(book), dimension=dimension, rank=rank,
                      nullity=dimension-rank, seconds=time.perf_counter()-clock))

    for n in (64, 96, 128, 256, 512, 1024, 1536):
        for radius in (0, 1, 2, 3):
            volume = sum(math.comb(n, j) for j in range(radius+1))
            hit = sum(math.comb(n, j)*(1/16)**j*(15/16)**(n-j)
                      for j in range(radius+1))
            false = volume*2.0**(n//4-n)
            emit(dict(kind='analytic_bound_not_benchmark', n=n, k=n//4,
                      radius=radius, inverse_calls=volume,
                      real_acceptance_lower_bound=hit,
                      null_acceptance_upper_bound=min(1., false),
                      advantage_lower_bound=max(0., hit-false),
                      minus_log2_real_lower_bound=-math.log2(hit)))


if __name__ == '__main__':
    main()
