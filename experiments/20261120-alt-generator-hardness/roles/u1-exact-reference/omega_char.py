"""Method CHAR: |Omega(N,m)| by the Frobenius character formula.

For the class sum K = sum of all transpositions of S_N, K acts on the
irreducible module V_lambda as the scalar c(lambda) = sum over the cells
(i,j) of lambda of the content (j - i).  The coefficient of the identity in
K^m is

    |Omega(N,m)| = (1/N!) * sum_{lambda |- N} (f^lambda)^2 * c(lambda)^m,

with f^lambda = N! / prod(hook lengths).  Pure integer arithmetic; the final
division by N! is checked to be exact.

This module shares no code with the cycle-type DP, the group-element DP or
the brute-force enumerator.
"""

from math import factorial


def partitions(n, maxpart=None):
    """All partitions of n as non-increasing tuples."""
    if maxpart is None:
        maxpart = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def conjugate(lam):
    if not lam:
        return ()
    return tuple(sum(1 for part in lam if part > j) for j in range(lam[0]))


def dim_hook(lam):
    n = sum(lam)
    conj = conjugate(lam)
    prod = 1
    for i, row in enumerate(lam):
        for j in range(row):
            prod *= (row - j - 1) + (conj[j] - i - 1) + 1
    num = factorial(n)
    assert num % prod == 0
    return num // prod


def content_sum(lam):
    # row i (0-based) contributes sum_{j=0}^{row-1} (j - i)
    return sum(row * (row - 1) // 2 - i * row for i, row in enumerate(lam))


def char_data(n):
    """List of (f^lambda, c(lambda)) over partitions lambda of n."""
    return [(dim_hook(lam), content_sum(lam)) for lam in partitions(n)]


def omega_char(n, m, data=None):
    if data is None:
        data = char_data(n)
    total = sum(f * f * c**m for f, c in data)
    nf = factorial(n)
    assert total % nf == 0, (n, m)
    return total // nf


def omega_char_table(n, ms):
    data = char_data(n)
    # sanity: sum f^2 = n!
    assert sum(f * f for f, _ in data) == factorial(n)
    return {m: omega_char(n, m, data) for m in ms}
