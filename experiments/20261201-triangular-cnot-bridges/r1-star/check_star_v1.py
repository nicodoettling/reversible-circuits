"""Finite permutation/word oracle for the star affine sampler."""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
from itertools import product
import json
from pathlib import Path
import platform
import random
import subprocess
import sys

from star_v1 import StarBridge, orbit_index, precision_from_fractional_bits


def gates_on_points(d):
    n = 2 ** (d + 1)
    return [tuple(x ^ (1 << i) for x in range(n)) for i in range(d)] + [
        tuple(x ^ (((x >> i) & 1) << d) for x in range(n)) for i in range(d)]


def compose(left, right):
    return tuple(left[x] for x in right)


def table_oracle(d):
    identity = tuple(range(2 ** (d + 1)))
    gates = gates_on_points(d)
    states = [identity]
    index = {identity: 0}
    next_index = []
    for state in states:
        outgoing = []
        for gate in gates:
            child = compose(state, gate)
            if child not in index:
                index[child] = len(states)
                states.append(child)
            outgoing.append(index[child])
        next_index.append(outgoing)
    return gates, states, next_index


def compressed(d, perm):
    initial = perm[0]
    a = initial & ((1 << d) - 1)
    central = initial >> d
    hist = [0] * 4
    for i in range(d):
        bi = (perm[1 << i] >> d) ^ central
        hist[2*((a >> i) & 1) + bi] += 1
    return tuple(hist), central


def homogeneous_defect_rank(d, perm):
    # Columns of the affine homogeneous matrix minus the identity, in low d+1 bits.
    columns = [perm[0]] + [perm[1 << i] ^ perm[0] ^ (1 << i) for i in range(d + 1)]
    basis = {}
    for value in columns:
        while value and value.bit_length() in basis:
            value ^= basis[value.bit_length()]
        if value:
            basis[value.bit_length()] = value
    return len(basis)


def observables(d, length, words, states, moves):
    pos = [[0] * (2*d) for _ in range(length)]
    totals, repeats, middle = Counter(), Counter(), Counter()
    for word in words:
        cur = 0
        mid = 0
        for j, gate in enumerate(word):
            pos[j][gate] += 1
            cur = moves[cur][gate]
            if j+1 == length // 2:
                mid = cur
        assert cur == 0 and len(word) == length
        totals[str([word.count(g) for g in range(2*d)])] += 1
        repeats[str(sum(a == b for a,b in zip(word, word[1:])))] += 1
        perm = states[mid]
        central = perm[0] >> d
        b1 = ((perm[1] >> d) ^ central) if d else 0
        middle[f"{homogeneous_defect_rank(d, perm)},{central},{b1}"] += 1
    return dict(position_counts=pos, gate_total_counts=totals, adjacent_repeat_hist=repeats,
                midpoint_rank_c_b1=middle)


def case(d, max_length):
    gates, states, moves = table_oracle(d)
    assert len(states) == (2**(2*d+1) if d else 1)
    group_bridge = StarBridge(d, max_length)
    completion = [1] + [0]*(len(states)-1)
    rows = []
    for length in range(max_length + 1):
        for state, count in zip(states, completion):
            hist, central = compressed(d, state)
            assert group_bridge.layers[length][orbit_index(d, hist, central)] == count
        literal = []
        for word in product(range(len(gates)), repeat=length):
            cur = 0
            for gate in word:
                cur = moves[cur][gate]
            if cur == 0:
                literal.append(word)
        decoder = StarBridge(d, length)
        assert len(literal) == completion[0] == decoder.total
        assert all(decoder.unrank(rank) == word for rank, word in enumerate(literal))
        row = dict(length=length, total=decoder.total,
                   tested_labeled_words=len(gates)**length,
                   checked_full_group_endpoint_counts=len(states), checked_ranks=len(literal))
        if literal:
            row.update(observables(d, length, literal, states, moves))
            for seed in [13, 37, 101]:
                rng = random.Random(seed)
                for precision in [None, 1, 4]:
                    for _ in range(10):
                        word = decoder.sample(precision=precision, draw_bits=rng.getrandbits)
                        cur = 0
                        for gate in word:
                            cur = moves[cur][gate]
                        assert cur == 0 and len(word) == length
            width = (decoder.total-1).bit_length()
            rejects = 2**width-decoder.total
            if rejects:
                assert decoder.sample(precision=2, draw_bits=lambda b: 2**b-1) == (0,)*length
            row["capped_TV_at_k2"] = str(Fraction(rejects, 2**width)**2 *
                                         (1-Fraction(1, decoder.total)))
        else:
            try:
                decoder.sample(precision=1)
            except ValueError:
                pass
            else:
                raise AssertionError("sampled infeasible input")
        rows.append(row)
        completion = [sum(completion[child] for child in children) for children in moves]
    return dict(d=d, full_group_size=len(states), lengths=rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    base = Path(__file__).parent
    result = dict(source_commit=subprocess.check_output(
        ["git","rev-parse","HEAD"], text=True).strip(), python=platform.python_version(),
        dependencies="Python standard library", argv=sys.argv, seeds=[13,37,101],
        source_hashes={p:hashlib.sha256((base/p).read_bytes()).hexdigest() for p in
                       ("star_v1.py","check_star_v1.py","star-v1.md")},
        cases=[case(d, max_len) for d,max_len in [(0,4),(1,8),(2,6),(3,5)]])
    # Exact fair-bit tapes for a nondyadic root count and a two-block budget.
    decoder = StarBridge(1, 4)
    for d, length in [(2,4),(1,4)]:
        decoder = StarBridge(d, length)
        if decoder.total & (decoder.total-1):
            break
    width = (decoder.total-1).bit_length()
    assert width <= 8 and decoder.total < 2**width
    hist = Counter()
    for tape in product(range(2**width), repeat=2):
        digits = iter(tape)
        hist[decoder.sample(precision=2, draw_bits=lambda b: next(digits))] += 1
    tv = sum(abs(Fraction(count, 2**(2*width))-Fraction(1,decoder.total))
             for count in hist.values()) / 2
    assert len(hist) == decoder.total
    assert tv == Fraction(2**width-decoder.total,2**width)**2*(1-Fraction(1,decoder.total))
    assert precision_from_fractional_bits("00010") == 4
    # CP-1 rejects multiplication of marginal hit bounds under posterior selection.
    p_match, gamma = Fraction(21,2000), Fraction(1,10)
    assert p_match > gamma**2 and Fraction(21,221) < gamma
    result.update(capped_tape_test=dict(d=d, L=length, ranks=decoder.total, width=width,
                                        tapes=2**(2*width), TV=str(tv)),
                  cp1=dict(matching=str(p_match), marginal_bound_product=str(gamma**2),
                           surviving_second_hit="21/221"))
    if args.output.exists():
        raise FileExistsError(args.output)
    temp = args.output.with_suffix(".json.tmp")
    temp.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    temp.replace(args.output)
    print("star finite checks passed")


if __name__ == "__main__":
    main()
