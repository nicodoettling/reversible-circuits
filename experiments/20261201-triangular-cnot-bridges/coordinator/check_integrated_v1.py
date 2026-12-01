"""Exercise the integrated public API and compare both corrected rank decoders."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import platform
from random import Random
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import bridge_sampler as api

from star_v1 import StarBridge as OldStar
from sparse_v1 import RunProposal as OldProposal
from sparse_v2 import RunProposal as NewProposal


def columns(n, word):
    cols = list(range(n))
    cols = [1 << i for i in cols]
    for g in word:
        assert 0 <= g < n - 1
        cols[g + 1] ^= cols[g]
    return cols


def literal_star(d, word):
    for initial in range(1 << (d + 1)):
        x = initial
        for g in reversed(word):
            if g < d:
                x ^= 1 << g
            elif x & (1 << (g - d)):
                x ^= 1 << d
        if x != initial:
            return False
    return True


def check_decoders():
    star_ranks = sparse_ranks = 0
    for d, length in ((0, 0), (1, 8), (2, 6), (3, 4)):
        old = OldStar(d, length)
        new = api.StarBridge(d, length)
        assert old.total == new.total
        for rank in range(new.total):
            w = new.unrank(rank)
            assert w == old.unrank(rank) and literal_star(d, w)
        star_ranks += new.total
    for q, length, cutoff in ((2, 6, 2), (3, 6, 4), (4, 6, 6), (5, 6, 2)):
        old = OldProposal(q, length, cutoff)
        new = NewProposal(q, length, cutoff)
        assert new.total == old.total
        for rank in range(new.total):
            assert new.unrank(rank) == old.unrank(rank)
        sparse_ranks += new.total
    return {"star_ranks": star_ranks, "sparse_ranks": sparse_ranks}


def run_case(n, length, precision, seed, branch, *, zero_first=False, zero_unit=False):
    rng = Random(seed)
    calls = 0
    def bits(width):
        nonlocal calls
        calls += 1
        if (zero_first and calls == 1) or (zero_unit and width == 1):
            return 0
        return rng.getrandbits(width)
    epsilon = None if precision is None else "0." + "0" * (precision - 1) + "1"
    word = api.triangular(n, length, epsilon=epsilon, randbits=bits)
    assert len(word) == length and columns(n, word) == [1 << i for i in range(n)]
    return dict(n=n, length=length, p=precision, seed=seed, branch=branch,
                first_mode_forced_good=zero_first, one_bit_calls_forced_zero=zero_unit,
                calls=calls, sha256=sha256(bytes(word)).hexdigest())


def main():
    output = Path(sys.argv[1])
    if output.exists():
        raise FileExistsError(output)
    cases = []
    for seed in (17, 137):
        for n, length, p, route in ((1, 0, None, "empty"), (2, 24, 2, "one label"),
                                     (5, 2, None, "double"), (97, 6, None, "sparse exact"),
                                     (97, 6, 3, "sparse strict"), (3, 672, 3, "D1"),
                                     (3, 4096, None, "E1 B/B"),
                                     (5, api.front_layout(5, 2).length, 2, "F1")):
            cases.append(run_case(n, length, p, seed, route))
    for n, p in ((3, 120), (5, 1000)):
        length = (n * (n - 1) // 2 - 1) * api._small_layout(n, 1).length
        assert length < min(api.certified_layout(n, p).length, api.front_layout(n, p).length)
        cases.append(run_case(n, length, p, 503, "P1 on shorter block", zero_first=True))
    cases.append(run_case(5, 600000, None, 521, "E1 F/F", zero_unit=True))
    for n, length in ((1, 2), (2, 3), (4, 3)):
        for eps in (None, "0.001"):
            try:
                api.triangular(n, length, epsilon=eps)
            except api.OutsideProvedRegime:
                raise AssertionError("infeasible length classified as uncovered")
            except ValueError:
                continue
            raise AssertionError("infeasible input produced a word")
    for eps in (None, "0.001"):
        try:
            api.triangular(5, 14, epsilon=eps)
        except api.OutsideProvedRegime:
            pass
        else:
            raise AssertionError("uncovered feasible case classified as supported")
        s = api.star(2, 6, epsilon=eps, randbits=Random(27).getrandbits)
        assert len(s) == 6 and literal_star(2, s)
    assert api.star(0, 0, epsilon="0.1") == ()
    assert api._precision("0.011") == 2 and Fraction(1, 4) <= Fraction(3, 8)
    def promised():
        yield from "0.0001"
        raise AssertionError("read redundant precision suffix")
    assert api._precision(promised()) == 4
    paths = ["bridge_sampler.py", "coordinator/integrated-theorem-v1.md",
             "coordinator/triangular_dense_v1.py", "coordinator/triangular_exact_v1.py",
             "r1-star/accuracy_independent_v1.py", "r1-star/star_v2.py", "r1-star/sparse_v2.py",
             "r2-triangular/front_v1.py", "coordinator/check_integrated_v1.py"]
    answer = dict(python=platform.python_version(), dependencies="standard library",
                  argv=sys.argv, base_commit=subprocess.check_output(
                      ["git", "rev-parse", "HEAD"], text=True).strip(),
                  cases=cases, decoders=check_decoders(),
                  source_sha256={s: sha256((ROOT / s).read_bytes()).hexdigest() for s in paths})
    with tempfile.NamedTemporaryFile(mode="w", dir=output.parent, delete=False) as handle:
        json.dump(answer, handle, sort_keys=True, indent=2)
        handle.write("\n")
    Path(handle.name).replace(output)
    print("Integrated API, both mixed-layout plug-ins, corrected rank decoders and boundaries passed.")


if __name__ == "__main__":
    main()
