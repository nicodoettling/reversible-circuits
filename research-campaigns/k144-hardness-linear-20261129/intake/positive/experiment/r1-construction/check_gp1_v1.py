"""Produce one standalone immutable result. Invoke only through the bounded helper."""
import argparse
from hashlib import sha256
from itertools import product
import importlib.util
import json
from pathlib import Path
from random import Random
import sys
from time import monotonic

from gp1_v1 import Decoder, SYMBOLS, SuffixMachine, dictionary, mixed_word

ROOT = Path(__file__).resolve().parents[3]
MODEL = (ROOT / "research-campaigns/k144-positive-20261129/intake/previous"
         / "experiment/r1-model/k144_v1.py")


def base_model():
    spec = importlib.util.spec_from_file_location("k144_inherited", MODEL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def literal_stack(word, relators):
    result = ()
    for a in word:
        result += (a,)
        length = max((len(r) for r in relators if result[-len(r):] == r), default=0)
        if length:
            result = result[:-length]
    return result


def toy_check():
    relators = {(0, 0), (1, 1), (2, 2), (0, 1, 2), (1, 0, 1, 2), (2, 1, 0, 2, 1)}
    machine = SuffixMachine(relators, degree=3)
    result = []
    for n in range(9):
        expected = [w for w in product(range(3), repeat=n) if not literal_stack(w, relators)]
        decoder = Decoder(machine, n)
        actual = [decoder.unrank(i) for i in range(decoder.empty[n])]
        if expected != actual:
            raise AssertionError(("toy GP1 count or unrank mismatch", n, len(actual), len(expected)))
        result.append({"length": n, "accepted": len(expected), "all_ranks_equal": True})
    return result


def actual_checks(model):
    rows = []
    for n, expected in ((2, 144), (4, 52740)):
        machine = SuffixMachine(dictionary(n))
        decoder = Decoder(machine, n)
        if decoder.empty[n] != expected:
            raise AssertionError(("literal K144 count mismatch", n, decoder.empty[n], expected))
        ranks = sorted({0, 1, expected // 7, expected // 2, expected - 2, expected - 1})
        checked = []
        for r in ranks:
            word = decoder.unrank(r)
            state = ()
            for a in word:
                state = machine.advance(state, a)
            if state:
                raise AssertionError(("word fails parser", r, word))
            rng = Random(64402 + r)
            for _ in range(8):
                point = tuple(rng.randrange(1, 1 << 45) for _ in range(6))
                if model.eval_word(15, [SYMBOLS[a] for a in word], point) != point:
                    raise AssertionError(("unrank word moves point", n, r, word, point))
            checked.append({"rank": r, "literal_word": word})
        rows.append({"s": 15, "length": n, "count": expected,
                     "trie_states": len(machine.child), "first_pop_cells": len(decoder.pop),
                     "ranks": checked})
    return rows


def mixed_checks(model):
    word = tuple(SYMBOLS[a] for a in mixed_word())
    if len(word) != 622:
        raise AssertionError(("literal length", len(word)))
    projection = tuple(a for a in word if a[0] == 0)
    rows = []
    for s in (15, 16, 18, 47):
        for seed in (64401, 64402):
            rng = Random(seed)
            probes = [tuple(rng.randrange(1, 1 << (3 * s)) for _ in range(6)) for _ in range(40)]
            witness = (1 << s, 1, 1, 1, 1, 1)
            probes += [witness, (0,) + witness[1:]]
            for point in probes:
                if model.eval_word(s, word, point) != point:
                    raise AssertionError(("mixed identity moves point", s, seed, point))
            moved = model.eval_word(s, projection, witness)
            if moved != ((1 << s) + 1, 1, 1, 1, 1, 1):
                raise AssertionError(("projected witness image", s, moved))
            rows.append({"s": s, "seed": seed, "probes": len(probes),
                         "known_identity_moved_count": 0, "projection_witness": witness,
                         "projected_image": moved})
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--commit", required=True)
    options = parser.parse_args()
    if options.out.exists():
        raise FileExistsError(options.out)
    start = monotonic()
    model = base_model()
    if SYMBOLS != model.SYMBOLS:
        raise AssertionError("alphabet order differs from M1")
    results = {"commit_supplied": options.commit, "argv": sys.argv,
               "python": sys.version, "model_sha256": sha256(MODEL.read_bytes()).hexdigest(),
               "dependences": "Python standard library and fixed M1",
               "toy": toy_check(), "mixed": mixed_checks(model), "k144": actual_checks(model)}
    results["elapsed_seconds"] = monotonic() - start
    tmp = options.out.with_name(options.out.name + ".tmp")
    with tmp.open("x") as f:
        json.dump(results, f, indent=2, sort_keys=True)
        f.write("\n")
    tmp.replace(options.out)
    print("GP1 checks passed. Receipt written.")


if __name__ == "__main__":
    main()
