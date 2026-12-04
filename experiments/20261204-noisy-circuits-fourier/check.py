"""Deterministic algebra checks; no empirical claim of cryptographic hardness."""
import json
from collections import Counter
from fractions import Fraction
from itertools import permutations, product


def emit(name, **values):
    print(json.dumps(dict(check=name, **values), sort_keys=True))


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return tuple(result)


def mul(*ps):
    result = tuple(range(len(ps[0])))
    for p in ps:
        result = compose(result, p)
    return result


def parity(x):
    return x.bit_count() % 2


def nct(n, target, controls=()):
    return tuple(x ^ (1 << target) if all(x & (1 << c) for c in controls)
                 else x for x in range(1 << n))


def noise_mass(e, n, eta):
    return eta**e.bit_count() * (1-eta)**(n-e.bit_count())


def translation(v, n):
    return tuple(x ^ v for x in range(1 << n))


def main():
    n, k, eta = 3, 2, Fraction(1, 4)
    tested = 0
    for cols in product(range(1 << n), repeat=k):
        direct, encoded = Counter(), Counter()
        for s in range(1 << k):
            codeword = 0
            for j, col in enumerate(cols):
                if s >> j & 1:
                    codeword ^= col
            for e in range(1 << n):
                y = codeword ^ e
                mass = noise_mass(e, n, eta) / (1 << k)
                direct[y] += mass
                gates = [translation(col, n) for j, col in enumerate(cols)
                         if s >> j & 1]
                perm = mul(translation(e, n), *gates)
                assert perm == translation(y, n)
                encoded[perm[0]] += mass
                tested += 1
        assert direct == encoded and sum(direct.values()) == 1
    emit('LPN_translation_exact_distribution', n=n, k=k,
         matrices=(1 << n)**k, secret_error_cases=tested, eta=str(eta))

    # Check the literal noisy Hurwitz move against the transported left errors.
    group = list(permutations(range(3)))
    trans = [p for p in group if sum(i != j for i, j in enumerate(p)) == 2]
    tested = 0
    for a, b, e, f in product(trans, trans, group, group):
        clean_second = mul(inv(b), a, b)
        noisy_a, noisy_b = mul(e, a), mul(f, b)
        noisy_second = mul(inv(noisy_b), noisy_a, noisy_b)
        transported_second = mul(inv(b), inv(f), e, a, f, inv(a), b)
        assert mul(transported_second, clean_second) == noisy_second
        assert mul(noisy_a, noisy_b) == mul(noisy_b, noisy_second)
        tested += 1
    emit('Hurwitz_fault_transport', group='S3', cases=tested)

    d, eta = 5, Fraction(1, 3)
    tested = 0
    for a, b in product(range(d), repeat=2):
        acceptance = Fraction(0)
        for x, y in product(range(d), repeat=2):
            px = (1-eta) * (x == a) + eta/d
            py = (1-eta) * (y == b) + eta/d
            acceptance += px*py*(x == y)
        predicted = (1-eta)**2*(a == b) + (1-(1-eta)**2)/d
        assert acceptance == predicted
        tested += 1
    emit('replacement_equality_attenuation', alphabet=d, eta=str(eta), cases=tested)

    # Unnormalized Walsh entries; H U H is the integer numerator divided by D.
    n, D = 3, 8
    walsh = [[1-2*parity(x & y) for y in range(D)] for x in range(D)]
    cases = 0
    for control, target in permutations(range(n), 2):
        g = nct(n, target, (control,))
        dual = nct(n, control, (target,))
        for y, z in product(range(D), repeat=2):
            numerator = sum(walsh[y][g[x]]*walsh[x][z] for x in range(D))
            assert numerator == D*(y == dual[z])
        cases += 1
    for target in range(n):
        g = nct(n, target)
        for y, z in product(range(D), repeat=2):
            numerator = sum(walsh[y][g[x]]*walsh[x][z] for x in range(D))
            assert numerator == D*(y == z)*(1-2*((z >> target) & 1))
        cases += 1
    toffoli = nct(n, 2, (0, 1))
    numerators = [sum(walsh[y][toffoli[x]]*walsh[x][z] for x in range(D))
                  for y, z in product(range(D), repeat=2)]
    assert any(v not in (0, D) for v in numerators)
    emit('Walsh_gate_conjugation', n=n, linear_gate_cases=cases,
         Toffoli_numerators=sorted(set(numerators)), denominator=D)

    n, eta = 6, Fraction(1, 16)
    for h in range(1 << n):
        bias = sum(noise_mass(e, n, eta)*(1-2*parity(h & e))
                   for e in range(1 << n))
        assert bias == (1-2*eta)**h.bit_count()
    emit('parity_noise_bias', n=n, eta=str(eta), dual_vectors=1 << n)

    # Unrestricted fault histories admit an all-replacement preimage; with
    # a hard half-length budget any word is near a palindrome over involutions.
    d, m, tested = 3, 6, 0
    for word in product(range(d), repeat=m):
        seed = word[:m//2] + tuple(reversed(word[:m//2]))
        assert sum(a != b for a, b in zip(word, seed)) <= m//2
        tested += 1
    emit('half_length_palindrome_preimage', alphabet=d, m=m, words=tested)


if __name__ == '__main__':
    main()
