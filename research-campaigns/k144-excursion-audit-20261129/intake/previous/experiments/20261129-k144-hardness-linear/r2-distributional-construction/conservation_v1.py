"""Integer weights for the exact all-input conservation projector."""
from secrets import randbits


def coefficient_integers(n):
    if n < 0:
        raise ValueError("ambient dimension must be nonnegative")
    coeff = [1]
    denominator = 1
    for i in range(1,n+1):
        root_denom = 1 << i
        old = coeff
        coeff = [0]*(len(old)+1)
        for j,value in enumerate(old):
            coeff[j] -= value
            coeff[j+1] += root_denom * value
        denominator *= root_denom-1
    return denominator,coeff


def signed_sensor(n, batch, preserves, bits=randbits):
    """preserves is an all-input predicate supplied by the caller, not a point oracle."""
    denominator,coeff = coefficient_integers(n)
    norm = sum(abs(v) for v in coeff)
    rank = bits((norm-1).bit_length())
    if rank >= norm:
        return bits(1)
    for k,value in enumerate(coeff):
        if rank < abs(value):
            masks = tuple(bits(n) for _ in range(k))
            passed = all(preserves(w,mask) for w in batch for mask in masks)
            return int(value>0) if passed else bits(1)
        rank -= abs(value)
    raise RuntimeError("inconsistent coefficient weights")
