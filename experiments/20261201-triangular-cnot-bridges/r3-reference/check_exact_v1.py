"""Exact finite checks of the rare-branch mixture and memory-bounded decoder."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import sys

from check_dense_v1 import expand, skeleton, target_rows

ROLE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROLE.parent / "coordinator"))
import triangular_dense_v1 as dense
import triangular_exact_v1 as exact


def inspect_mixture():
    n = 3
    layout = dense.Layout((1,), ((1, 0),))
    truth = set()
    probability = Counter()
    skeleton_laws = {}
    trial_evaluations = 0
    for proposal in product(range(2), repeat=6):
        if target_rows(n, proposal) == dense.identity(n):
            truth.add(proposal)
        a = proposal[:layout.length]
        shape = skeleton(a, n, layout) + (((0,), (1,)),) * 3
        assert exact._tokenize(n, proposal, layout) == shape
        if shape not in skeleton_laws:
            words = expand(shape)
            h = sum(target_rows(n, w) == dense.identity(n) for w in words)
            skeleton_laws[shape] = (len(words), h)
        denominator, h = skeleton_laws[shape]
        good = a[1] != a[2]
        bound = 2 if good else denominator
        assert 2 * h <= denominator
        for z in range(bound):
            calls = []
            def draw_bits(width):
                calls.append(width)
                return z
            returned = exact.exact_trial(n, proposal, layout, draw_bits)
            assert calls == [(bound - 1).bit_length()]
            trial_evaluations += 1
            if returned is not None:
                probability[returned] += Fraction(1, 64 * bound)
    assert set(truth) == set(probability)
    assert len(truth) == 20
    assert set(probability.values()) == {Fraction(1, 32)}
    assert sorted(skeleton_laws.values()) == [(16, 6), (16, 6), (32, 8)]
    return {"n": 3, "length": 6, "proposal_tapes": 64,
            "skeleton_D_h": sorted(skeleton_laws.values()),
            "trial_evaluations": trial_evaluations, "literal_bridges": len(truth),
            "mass_per_bridge": "1/32", "acceptance": str(sum(probability.values()))}


def inspect_stack():
    n = 3
    representatives = {}
    for h in range(5):
        for word in product(range(2), repeat=h):
            representatives.setdefault(target_rows(n, word), word)
    assert len(representatives) == 8
    tokens = (((0,), (1,)), ((0, 1), (1, 0)), ((0, 0),), ((1,),),
              ((0,), (1,)))
    count_cases = rank_cases = 0
    for target in representatives:
        fiber = exact.TokenFiber(n, tokens, target)
        for pos in range(len(tokens) + 1):
            suffixes = expand(tokens[pos:])
            for start, begin in representatives.items():
                direct = sum(target_rows(n, begin + suffix) == target for suffix in suffixes)
                assert fiber.suffix_count(pos, start) == direct
                count_cases += 1
        attained = [w for w in expand(tokens) if target_rows(n, w) == target]
        assert [fiber.unrank(rank) for rank in range(len(attained))] == attained
        rank_cases += len(attained)
        for rank in (-1, len(attained)):
            try:
                fiber.unrank(rank)
            except ValueError:
                pass
            else:
                raise AssertionError("invalid rank accepted")
    return {"n": 3, "tokens": len(tokens), "all_start_end_states": len(representatives),
            "suffix_counts": count_cases, "valid_unranks": rank_cases}


def inspect_boundaries():
    def no_bits(_):
        raise AssertionError("unexpected randomness")
    # Empty singleton and a fixed XX pair plus XYXY gap leave no hidden bits.
    # The central XYXY is nonidentity, so h=0 and the trial spends no bits.
    layout = dense.Layout((0,), ((1, 4),))
    word = (0, 0, 0, 1, 0, 1)
    assert target_rows(3, word) != dense.identity(3)
    assert exact.exact_trial(3, word, layout, no_bits) is None

    # Conversely a fixed identity word with no B suffix can violate the
    # conditional envelope; the public implementation rejects that short setup.
    try:
        exact.exact_trial(3, (0,) * 6, layout, no_bits)
    except ValueError as exc:
        assert "envelope" in str(exc)
    else:
        raise AssertionError("missing envelope check")

    assert exact.sample_exact(1, 0, no_bits) == ()
    assert exact.sample_exact(2, 10, no_bits) == (0,) * 10
    for n, length in ((1, 2), (3, 5), (3, 4)):
        try:
            exact.sample_exact(n, length, no_bits)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid public input accepted")
    tape = iter((3, 3, 2))
    def nondyadic(width):
        assert width == 2
        return next(tape)
    assert exact.sample_exact(4, 2, nondyadic) == (2, 2)

    n, length = 3, 4096
    certified = exact.exact_layout(n, length)
    assert certified.length + dense.certified_layout(n, 1).length <= length
    proposal = [0] * length
    proposal[certified.singles[0] + 1] = 1
    tape = iter(proposal + [1] + proposal + [0])
    calls = 0
    def forced(width):
        nonlocal calls
        calls += 1
        assert width == 1
        return next(tape)
    out = exact.sample_exact(n, length, forced)
    assert calls == 2 * (length + 1)
    assert target_rows(n, out) == dense.identity(n)
    return {"zero_completion_no_bits": True, "false_envelope_rejected": True,
            "certified_repeat_n": n, "certified_repeat_L": length,
            "first_layout_length": certified.length, "second_layout_length": dense.certified_layout(n, 1).length,
            "two_trial_calls": calls}


def main():
    source = ROLE.parent / "coordinator" / "triangular_exact_v1.py"
    source_hash = sha256(source.read_bytes()).hexdigest()
    assert source_hash == "9329587d6d1d215ee6dd4ea2f96e3af61c0d200d3976e2cb953161a4b58efd4e"
    print(json.dumps({"method": "exhaustive deterministic fair-tape and action checks",
                      "python": platform.python_version(), "seeds": [],
                      "canonical_source_sha256": source_hash,
                      "mixture": inspect_mixture(), "stack": inspect_stack(),
                      "boundaries": inspect_boundaries()}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
