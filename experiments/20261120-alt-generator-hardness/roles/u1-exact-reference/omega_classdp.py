"""Method CLASSDP: |Omega(N,m)| by dynamic programming over cycle types.

State: the cycle type of the current prefix product, stored as the
non-increasing tuple of cycle lengths >= 2; the number of fixed points is
f = N - sum(state).  a_j(mu) is the number of words of length j whose product
has cycle type mu (summed over the whole class).

Right-multiplying a permutation g by a transposition t = (x y):
  * x, y in different cycles of lengths a and b  -> those cycles merge into
    one cycle of length a+b; for a fixed pair of distinct cycles there are
    a*b such t (fixed points are cycles of length 1);
  * x, y in the same cycle of length L -> the cycle splits into lengths d and
    L-d; for an unordered split {d, L-d} with d != L-d there are L such t, and
    L/2 when d = L/2.
These counts sum to C(N,2) for every g (asserted at run time).

Meet in the middle: since every letter is an involution and a_j is a class
function,  |Omega(N,m)| = sum_mu a_h(mu) * a_{m-h}(mu) / |C_mu|,  h = m//2,
where |C_mu| = (N)_s / prod_{a>=2} a^{k_a} k_a!  (s = moved points).
The division is exact because a_j(mu) = |C_mu| * (count for one element).

Pruning (exact): a state whose transposition distance sum(len-1) exceeds the
number of remaining letters cannot return to the identity and is dropped in
the full (non-MITM) variant.

Shares no code with the character formula, the group-element DP or the
brute-force enumerator.
"""

from collections import defaultdict
from math import factorial


def _with_part(parts, a):
    lst = list(parts)
    lst.append(a)
    lst.sort(reverse=True)
    return tuple(lst)


def _replace_parts(parts, remove, add):
    lst = list(parts)
    for a in remove:
        lst.remove(a)
    for a in add:
        if a >= 2:
            lst.append(a)
    lst.sort(reverse=True)
    return tuple(lst)


def transitions(mu, n):
    """Dict nu -> number of transpositions t with g*t of type nu, g of type mu."""
    f = n - sum(mu)
    assert f >= 0
    mult = defaultdict(int)
    for a in mu:
        mult[a] += 1
    out = defaultdict(int)
    # fixed point + fixed point -> new 2-cycle
    if f >= 2:
        out[_with_part(mu, 2)] += f * (f - 1) // 2
    # fixed point + cycle of length a -> cycle a+1
    if f >= 1:
        for a, k in mult.items():
            out[_replace_parts(mu, [a], [a + 1])] += f * k * a
    # two nontrivial cycles merge
    lens = sorted(mult)
    for i, a in enumerate(lens):
        ka = mult[a]
        if ka >= 2:
            out[_replace_parts(mu, [a, a], [2 * a])] += (ka * (ka - 1) // 2) * a * a
        for b in lens[i + 1:]:
            out[_replace_parts(mu, [a, b], [a + b])] += ka * mult[b] * a * b
    # split a cycle of length L into d and L-d
    for L, k in mult.items():
        for d in range(1, L // 2 + 1):
            w = L if 2 * d != L else L // 2
            out[_replace_parts(mu, [L], [d, L - d])] += k * w
    tot = sum(out.values())
    assert tot == n * (n - 1) // 2, (mu, n, tot)
    return out


def class_size(mu, n):
    s = sum(mu)
    num = 1
    for i in range(s):
        num *= n - i
    mult = defaultdict(int)
    for a in mu:
        mult[a] += 1
    den = 1
    for a, k in mult.items():
        den *= a**k * factorial(k)
    assert num % den == 0
    return num // den


def distance(mu):
    return sum(a - 1 for a in mu)


def forward(n, steps, budget=None):
    """List of dicts a_0..a_steps (cycle type -> word count).

    If budget is given, states with distance > budget - j are dropped at
    step j (exact pruning for words of total length `budget`)."""
    layers = [{(): 1}]
    cache = {}
    for j in range(steps):
        new = defaultdict(int)
        for mu, cnt in layers[-1].items():
            tr = cache.get(mu)
            if tr is None:
                tr = transitions(mu, n)
                cache[mu] = tr
            for nu, w in tr.items():
                if budget is not None and distance(nu) > budget - (j + 1):
                    continue
                new[nu] += cnt * w
        layers.append(dict(new))
    return layers


def omega_classdp_mitm(n, m, layers=None):
    if m % 2 == 1:
        return 0
    h = m // 2
    if layers is None:
        layers = forward(n, h)
    a = layers[h]
    total = 0
    for mu, cnt in a.items():
        cs = class_size(mu, n)
        assert cnt % cs == 0
        total += cnt * (cnt // cs)
    return total


def omega_classdp_full(n, m):
    layers = forward(n, m, budget=m)
    return layers[m].get((), 0)
