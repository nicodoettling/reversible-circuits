"""Arithmetic checks for Q175. No security comparisons."""

import json
from fractions import Fraction as F
from math import ceil, cos, exp, log, pi


def strict_example():
    count = 16384
    values = [(35+27*cos(2*pi*j/count))/32 for j in range(count)]
    mean = sum(values)/count
    logmean = sum(map(log, values))/count
    prediction = log((35+(35**2-27**2)**.5)/64)
    assert min(values) >= .25 and abs(mean-35/32) < 1e-12
    assert mean > 1 and logmean < -.1
    assert abs(logmean-prediction) < 1e-12
    return {"nodes": count, "arithmetic_ratio": "35/32",
            "log_ratio_rounded": round(logmean, 8)}


def parameters():
    count = 0
    for b in (1, 2, 4, 33, 1000):
        for h in (1, 3, 80):
            for c in (1, 5, 200):
                for i in range(2, 10):
                    gamma, size = F(1, 2**i), max(h, c)
                    d = ceil((b+h+c+4)/gamma)
                    j, t = 128*d**5, gamma/(2*size**2)
                    bound = b+j*h+2
                    assert t*size <= 1
                    assert -t*gamma+t*t*size**2 == -gamma**2/(4*size**2)
                    assert t*(b+2)-j*gamma**2/(4*size**2) <= -16*d**3
                    assert bound <= 131*d**6 and 4*(bound+1) < (16*d**3)**4//24
                    count += 1
    return count


def two_point():
    count = 0
    for i in range(-9, 0):
        for j in range(1, 10):
            for k in range(65):
                p = k/64
                if p*i+(1-p)*j > -.25:
                    continue
                size = max(-i, j)
                t = .25/(2*size**2)
                assert p*exp(t*i)+(1-p)*exp(t*j) <= exp(-.25**2/(4*size**2))
                count += 1
    return count


if __name__ == "__main__":
    print(json.dumps({"strict_example": strict_example(), "bound_parameters": parameters(),
                      "two_point_drifts": two_point()}, indent=2))
