"""Exact finite-tape regressions for the two v2 guarded retry counters."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
import sys
from unittest.mock import patch

ROLE = Path(__file__).resolve().parent
AUTHOR = ROLE.parent / "r1-star"
sys.path.insert(0, str(AUTHOR))
import sparse_v2
from star_v2 import StarBridge

SALT = "REF-04/guarded-retry/93b7"
EXPECTED = {"star_v2.py": "d3d460e28e2b4ef3e7f0a18d9c586d64616af99653fb16ade0cfb42da68c85eb",
            "sparse_v2.py": "cca50b07b67c3004db65040087330640b627f97c6569da45c9989359a4913a2b"}


def salt_integer(label):
    return int.from_bytes(sha256((SALT + label).encode()).digest(), "big")


def bounded_tape(sampler, rejected_rank, return_rank, prefix, precision, bound, width):
    draws = 0
    largest_counter = 0
    def draw_bits(request):
        nonlocal draws, largest_counter
        assert request == width
        live_counter = sys._getframe(1).f_locals["attempts"]
        assert live_counter == (0 if precision is None else draws)
        largest_counter = max(largest_counter, live_counter)
        draws += 1
        if draws <= prefix:
            return rejected_rank
        assert draws == prefix + 1
        return return_rank
    out = sampler(precision=precision, draw_bits=draw_bits)
    expected_draws = prefix + 1 if bound is None else min(prefix + 1, bound)
    assert draws == expected_draws
    return out, {"rejections_requested": prefix, "draws": draws,
                 "max_sampler_counter_at_draw": largest_counter}


def endpoint_on_basis(n, word):
    for i in range(n):
        state = 1 << i
        for site in reversed(word):
            state ^= ((state >> (site + 1)) & 1) << site
        if state != 1 << i:
            return False
    return True


def exercise(label, sampler, total, unrank, is_valid, cap_multiplier, length):
    width = (total - 1).bit_length()
    seed = salt_integer(label)
    rejected = total + seed % ((1 << width) - total)
    rank = (seed // 67) % total
    expected = unrank(rank)
    assert is_valid(expected)
    long_prefix = 8192 + seed % 257
    result, exact = bounded_tape(sampler, rejected, rank, long_prefix, None, None, width)
    assert result == expected

    precision = 7
    cap = cap_multiplier * precision
    result, strict_success = bounded_tape(sampler, rejected, rank, cap-1, precision, cap, width)
    assert result == expected
    result, strict_fallback = bounded_tape(sampler, rejected, rank, cap+2, precision, cap, width)
    assert result == (0,) * length and is_valid(result)
    return {"size": total, "width": width, "accepted_rank": rank, "rejected_rank": rejected,
            "exact": exact, "strict_final_attempt": strict_success, "strict_fallback": strict_fallback}


def finite_law(sampler, total, precision, cap):
    width = (total - 1).bit_length()
    radix = 1 << width
    histogram = Counter()
    for tape in product(range(radix), repeat=cap):
        draws = iter(tape)
        histogram[sampler(precision=precision, draw_bits=lambda _: next(draws))] += 1
    assert len(histogram) == total
    tv = sum(abs(Fraction(weight, radix**cap) - Fraction(1, total))
             for weight in histogram.values()) / 2
    assert tv == Fraction(radix-total, radix)**cap * (1-Fraction(1,total))
    return {"tapes": radix**cap, "fiber_size": total, "TV": str(tv)}


def relaxed_endpoint_rejection():
    n, length = 65, 4
    proposal = sparse_v2.RunProposal(n-1, length, 0)
    good_rank = bad_rank = None
    for rank in range(proposal.total):
        if endpoint_on_basis(n, proposal.unrank(rank)):
            if good_rank is None:
                good_rank = rank
        else:
            bad_rank = rank
        if good_rank is not None and bad_rank is not None:
            break
    assert good_rank is not None and bad_rank is not None
    width = (proposal.total - 1).bit_length()
    def sampler(**kwargs):
        return sparse_v2.sparse_sample(n, length, **kwargs)
    # This artificial cutoff admits the alternating neighboring commutator
    # already at length four. It exercises the second rejection cause.
    with patch.object(sparse_v2, "short_length_cutoff", lambda q, ell: 0):
        out, exact = bounded_tape(sampler, bad_rank, good_rank, 257, None, None, width)
        assert out == proposal.unrank(good_rank)
        out, strict = bounded_tape(sampler, bad_rank, good_rank, 17, 4, 12, width)
        assert out == (0,) * length
    return {"q": n-1, "length": length, "test_only_cutoff": 0, "valid_rank": good_rank,
            "nonidentity_rank": bad_rank, "nonidentity_word": proposal.unrank(bad_rank),
            "exact": exact, "strict": strict}


def main():
    hashes = {name: sha256((AUTHOR / name).read_bytes()).hexdigest() for name in EXPECTED}
    assert hashes == EXPECTED
    star = StarBridge(2, 4)
    star_words = [w for w in product(range(4), repeat=4) if star_identity(2, w)]
    assert len(star_words) == star.total
    star_report = exercise("star", star.sample, star.total, star_words.__getitem__,
                           lambda w: star_identity(2,w), 1, 4)
    n, length = 66, 4
    sparse_ref = sparse_v2.RunProposal(n-1,length,length)
    def sparse_sampler(**kwargs):
        return sparse_v2.sparse_sample(n,length,**kwargs)
    sparse_report = exercise("tri", sparse_sampler, sparse_ref.total, sparse_ref.unrank,
                             lambda w: endpoint_on_basis(n,w), 3, length)
    small_star = StarBridge(3, 2)
    print(json.dumps({"hashes": hashes, "python": platform.python_version(),
                      "salt": SALT, "star": star_report, "sparse": sparse_report,
                      "star_tape_law": finite_law(small_star.sample, 6, 2, 2),
                      "sparse_tape_law": finite_law(
                          lambda **kw: sparse_v2.sparse_sample(4,2,**kw), 3, 1, 3),
                      "relaxed_sparse_endpoint_rejection": relaxed_endpoint_rejection()},
                     indent=2, sort_keys=True))


def star_identity(d, word):
    for initial in range(1 << (d+1)):
        state = initial
        for label in reversed(word):
            if label < d:
                state ^= 1 << label
            else:
                state ^= ((state >> (label-d)) & 1) << d
        if state != initial:
            return False
    return True


if __name__ == "__main__":
    main()
