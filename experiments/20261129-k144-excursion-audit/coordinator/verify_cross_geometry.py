"""Faithful restricted geometry checks for the two-way cross-support theorem."""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import random
import sys
import tempfile

from verify_a_insertion import IDENTITY, add_row, factor, formal, inverse, times


def pure_sweep(h, i, j, coefficient, tags, sweep, index):
    # Evaluate X*f at the field generator alpha=2. Cursor root pairs are kept
    # intact; the two injector types use the linear and quadratic coefficients.
    f = times(coefficient, inverse(2))
    k = 3-i-j
    xy = index[h,i,k,"B"], index[h,k,j,"B"]
    quadratic = xy + xy
    word = []
    for tag in sweep(h, i, j, f):
        root = tags[tag]
        if root == (h,i,j,"I"):
            word.append(index[h,i,j,"B"])
        elif root == (h,i,j,"B"):
            word.extend(quadratic)
        else:
            word.append(tag)
    return tuple(word)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    previous = args.snapshot / "experiments/20261129-k144-hardness-linear"
    for role in ("coordinator", "r1-established-reduction", "r2-distributional-construction"):
        sys.path.insert(0, str(previous / role))
    import syllable_cyclic_v1 as cyclic
    import axis_stream_v1 as sorter
    import winding_six_001 as native_sweep
    from relative_001 import Relative
    from conjugacy_001 import normal_class

    am = cyclic.am
    index = am.lit.ID
    tags = am.lit.SYMBOLS
    all_b = tuple(t for t in range(144) if tags[t][-1] == "B")
    # On pure-B words starting at the identity, all letters remain in the
    # identity D-copy; multiplying by adjacent GG merely cancels in V4.
    pure_geometry = am.Geometry(17, all_b, [])
    for i,j in itertools.permutations(range(3),2):
        for c in range(8):
            word = pure_sweep(0,i,j,c,tags,native_sweep.fast_sweep,index)
            assert all(tags[t][-1] == "B" for t in word)
            assert formal(word,0,tags) == add_row(IDENTITY,i,j,c)
            assert len(word) <= 9*3+5
    g = index[5,1,0,"G"]
    examples = []
    for seed in (11,47,211,601,1009):
        rng = random.Random(seed)
        matrix = IDENTITY
        for _ in range(35):
            i,j = rng.sample(range(3),2)
            matrix = add_row(matrix,i,j,rng.randrange(1,8))
        ops = factor(matrix)
        sides = [tuple(t for i,j,c in ops for t in pure_sweep(h,i,j,c,tags,native_sweep.fast_sweep,index))
                 for h in range(6)]
        x,y = sum(sides,()),sides[2]
        pure = x+y+x[::-1]+y[::-1]
        assert pure_geometry.value(pure) == am.ROOT
        forward = sum(((g,g)+side+(g,g) for side in sides),())
        assert all(formal(sorter.residual(forward),h,tags) == matrix for h in range(6))
        examples.append({"seed":seed,"side":len(y),"whole_pure":len(pure),"formal_V4_state":"identity"})
    a,b = index[0,0,1,"B"],index[1,0,1,"B"]
    selected = tuple(sorted((a,b,g)))
    geometry = am.Geometry(15,selected,[])
    assert geometry.size == 2
    lift = cyclic.whole.relative.Lift(geometry,6)
    chart = cyclic.Cyclic(lift,())
    reference = {w for w in itertools.product(selected,repeat=6) if geometry.value(w) == am.ROOT}
    n = chart.count(6,0)
    states = {chart.state_at(6,0,r) for r in range(n)}
    assert states == {am.ROOT} and len(reference) == n
    words = [lift.heat.unrank(am.ROOT,6,r) for r in range(n)]
    assert set(words) == reference and len(words) == len(set(words))
    crossing = (a,b,g,g,a,b)
    assert crossing in reference
    # The G pair is an actual sorter barrier and then cancels in either chart.
    sorted_crossing = sorter.residual(crossing)
    assert sorted_crossing == crossing
    smaller = Relative(15,(a,b))
    assert len(normal_class(smaller,smaller.value((a,b,a,b)))[0]) == 4
    assert sorter.residual((a,b,a,b)) == ()
    result = {"job":"j004", "python":platform.python_version(), "field":"F8, X^3+X+1",
              "source_sha256":{p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (
                  Path(cyclic.__file__),Path(native_sweep.__file__),Path(sorter.__file__))},
              "B_only": {"s":17,"labels":all_b,"exact_root_scalars":48,"examples":examples},
              "cyclic_slice":{"s":15,"m":6,"labels":selected,"J":geometry.size,"P":1,
                              "total_literals":len(selected)**6,"root_fiber":n,
                              "crossing":crossing,"crossing_rank":words.index(crossing),
                              "sorted_six_labels":sorted_crossing,
                              "reduced_pure_chart_edges_with_shield":4,
                              "reduced_sorted_edges_without_shield":0},
              "scope":"Finite exact chart/rank regression on the named alphabets. No full J or asymptotic membership computation."}
    with tempfile.NamedTemporaryFile("w",prefix=".j004-",dir=args.output.parent,delete=False) as out:
        json.dump(result,out,indent=2)
        out.write("\n")
        tmp = out.name
    os.replace(tmp,args.output)
    print("j004 confirmed B-only injector identities, chart-neutral polygons, and all three-label ranks")


if __name__ == "__main__":
    main()
