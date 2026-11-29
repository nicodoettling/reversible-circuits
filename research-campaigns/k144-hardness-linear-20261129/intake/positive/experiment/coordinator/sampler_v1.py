"""Bounded fair-bit sampler of literal ordered K144 identity words."""

import argparse
import json
import secrets

from column_decision_v1 import identity


def length(s):
    if type(s) is not int or s < 15:
        raise ValueError("s must be an integer >= 15")
    return 2 * max(2, s.bit_length() - 2)


def decode(value, m):
    digits = [0] * m
    for i in range(m - 1, -1, -1):
        value, digits[i] = divmod(value, 144)
    return tuple(digits)


def sample(s, bits=secrets.randbits):
    """The random-tape interface bits(b) supplies b new independent fair bits."""
    m = length(s)
    size = 144 ** m
    b = (size - 1).bit_length()
    rounds = 2 * (18 * s) * 144 ** (m // 2)
    for _ in range(rounds):
        index = bits(b)
        if index < size:
            word = decode(index, m)
            if identity(s, word):
                return word
    return (0,) * m


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s", type=int)
    args = parser.parse_args()
    print(json.dumps(sample(args.s)))
