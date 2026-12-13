"""Finite audit of V2 and arbitrary-slot bounds. Only via bounded.py."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys


@lru_cache(maxsize=16384)
def step(row, tag):
    # q=2 data endpoint distribution on (A,B,X,y).
    out = list(row)  # c=0
    for z, count in enumerate(row):
        delta = (1, 1, 2, 4+8*((z>>1)&1), 2, 4+8*((z>>1)&1), 8)[tag]
        out[z ^ delta] += count
    return tuple(out)


def code(word):
    row = (1,) + (0,)*15
    for tag in word:
        row = step(row, tag)
    return row


def windows():
    # Endpoint G at t=p. Group by differences from the initial index.
    # This labels actual clock d, since C_i-C_(i-1)=d_i+1 mod 7.
    counts = Counter()
    joint = Counter()
    slices = 0
    sharp = None
    for diff in product(range(7),repeat=6):
        def by_clock(direction):
            values = [0]*16
            for j in range(7):
                row = code((j,)+tuple((j+direction*x)%7 for x in diff))
                for i, v in enumerate(row):
                    values[i] += v
            return values
        # The inverse clock -d needs negated differences plus 2*i.
        left = by_clock(1)
        # Reconstruct the opposite explicitly, also when the first two
        # coordinate sums happen to be equal.
        right = [0]*16
        for j in range(7):
            row = code((j,)+tuple((j+2*i-x)%7 for i,x in enumerate(diff,1)))
            for i,v in enumerate(row):
                right[i] += v
        assert sum(left) == sum(right) == 7*2**7
        # All data signs collapse modulo 2. Simultaneously negating
        # tag indices is not a symmetry. Count only once per actual diff.
        for i,v in enumerate(left):
            counts[v] += 1
            joint[v*right[i ^ (8 if i&6 == 6 else 0)]] += 1
        if not any(diff):
            sharp = left
        slices += 1
    assert slices == 7**6 and sharp[3] == 0
    assert sum(i*c for i,c in counts.items()) == 14**7
    pairs = sum(i*c for i,c in joint.items())
    assert F(56**2, pairs) == F(7,14219122)
    return dict(counts=sorted(counts.items()), maximal_pair=max(joint),
                zero_pairs=joint[0], two_turn_words=pairs, constant=sharp)


def supercounts(mass):
    out = mass.copy()
    for i in range(14):
        for j in range(1<<14):
            if (j >> i) & 1:
                out[j] += out[j ^ (1<<i)]
    return out


def subsets(total):
    # All schedules for J=0, closing by i'_j=2j-i_j.
    # A left rotation by h gives J=2h, so 7 shifts are exhaustive.
    size = 1<<14
    f = [0]*size
    u = [0]*size
    for first in product(range(7),repeat=7):
        tags = first + tuple((2*j-i)%7 for j,i in enumerate(first))
        m = sum(1<<j for j,i in enumerate(tags) if i<2)
        f[m] += 1
        u[m] += code(tags)[0]

    def rotated(a):
        v = [0]*size
        for j,x in enumerate(a):
            if x:
                for s in range(7):
                    v[((j<<s)|(j>>(14-s))) % size] += x
        return supercounts(v)

    Fmask, Umask = rotated(f), rotated(u)
    assert Umask[-1] == total and Fmask[-1] == 7**8
    rec = {}
    for label, counts in [('F', Fmask), ('U', Umask)]:
        def atom(j):
            # All A marks on one side force zero. Otherwise exactly half
            # have zero A sum (toggle one marked position per side).
            forced = counts[j]+counts[j ^ (size-1)]-counts[0]
            return F(counts[-1]+forced, 2*counts[-1])
        values = {j:atom(j) for j in range(size) if j.bit_count()==7}
        assert len(values)==3432 and max(values.values()) < 1
        assert all(atom((size-1) ^ j)==v for j,v in values.items())
        subsets_with_whole_columns = [j for j in values if (j&(j>>7)).bit_count() == 3]
        rec[label] = dict(min_atom=str(min(values.values())),
                          max_atom=str(max(values.values())),
                          consecutive=str(values[127]),
                          max_three_whole_columns=str(max(values[j] for j in subsets_with_whole_columns)),
                          distinct=len(set(values.values())), checked=len(values))
    return rec

def tilted():
    # In production at k=2, all partitions when h=20p have >=19p
    # free tags per side. Ignore the rest. Count uncovered A classes.
    # This dominates missing-side incidence even with arbitrary final slots.
    k = 2
    a = k*k
    A, p, q = a*k, 2*a*k+4*a+1, 2**8
    length = 19*p
    # Use symmetry to track intersection coverage of two independent sides.
    # First draw the count on side one. Then only its seen tags matter.
    def cover(b):
        v = [1]+[0]*b
        for _ in range(length):
            v = [x*(p-2*(b-i))+(2*(b-i+1)*v[i-1] if i else 0)
                 for i,x in enumerate(v)]
        assert sum(v)==p**length
        return v
    moments = [0]*(A+1)
    for seen, mult in enumerate(cover(A)):
        for both,count in enumerate(cover(seen)):
            moments[A-both] += mult*count
    md = F(sum(v*q**i for i,v in enumerate(moments)),p**(2*length))
    bound = (1+2*(q-1)*F(p-2,p)**length)**A
    assert 1<md<=bound<2
    def upper(x):
        return 1+(10**16*(x-1)).__ceil__()
    return dict(p=p, q=q, A=A, h=20*p, free=length, scale=10**16,
                moment_excess_strict_upper_units=upper(md),
                bound_excess_strict_upper_units=upper(bound),
                exact_mass_sha256=sha256(str(moments).encode()).hexdigest())


def lists():
    # Enumerate padded binary reply trees of depth two with five guesses
    # (including a duplicate-sum, different-subset case). Two future tapes
    # selected after a variable length history with the same state.
    hist = [9,1,7,5,3]
    outcomes = Counter()
    for tree in product(range(5),repeat=4):
        for stops in product([0,1],repeat=2):
            leaves = {tree[0],tree[2]}
            if not stops[0]:
                leaves.add(tree[1])
            if not stops[1]:
                leaves.add(tree[3])
            outcomes[sum(hist[g] for g in leaves)] += 1
    assert max(outcomes)==sum(sorted(hist)[-4:])
    # Two tapes can favor different lists. Guessing by optimizing the list
    # after seeing the past itself would permit all five guesses.
    assert sum(hist)>max(outcomes)
    return dict(trees=outcomes.total(), best=max(outcomes), all=sum(hist),
                histogram=sorted(outcomes.items()))


def main():
    if len(sys.argv)!=2 or not __debug__:
        raise ValueError("use a new JSON file")
    dest = Path(__file__).with_name(sys.argv[1])
    if dest.exists() or dest.suffix!=".json":
        raise ValueError("use a fresh output")
    cut = windows()
    payload = dict(python=sys.version, seeds=[], command=sys.argv,
                   source=sha256(Path(__file__).read_bytes()).hexdigest(),
                   surrogate=dict(k=1,p=7,q=2,L=14),
                   cut=cut, subsets=subsets(cut["two_turn_words"]),
                   growing=tilted(), lists=lists())
    data = (json.dumps(payload,indent=2,sort_keys=True)+"\n").encode()
    tmp = dest.with_suffix(".json.tmp-root")
    with tmp.open("xb") as file:
        file.write(data)
    tmp.rename(dest)
    print(dest.name, sha256(data).hexdigest())


if __name__=="__main__":
    main()
