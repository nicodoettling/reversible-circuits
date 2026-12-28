"""Exact small checks for the binary and partial-function table encodings."""
from itertools import product, combinations

from check_endpoint import report


def mul(x,y):
    # GF(16), modulus X^4+X+1
    v=0
    while y:
        if y&1:
            v ^= x
        x <<= 1
        if x&16:
            x ^= 19
        y >>= 1
    return v


def evaluate(coefs,x):
    r=0
    for bit in reversed(coefs):
        r=mul(r,x)^bit
    return r


def enc(v):
    return sum(((x&v).bit_count() % 2) << x for x in range(16))


def make_table(bits):
    return sum(enc(evaluate(bits,x)) << (16*x) for x in range(16))


def check_distance():
    words = [make_table(v) for v in product((0,1), repeat=8)]
    distance = min((a^b).bit_count() for a,b in combinations(words,2))
    assert distance >= 16*16//4
    assert max(a.bit_count() for a in words) <= 128
    report("binary restrictions", codewords=len(words), relative_distance_numerator=distance,
           relative_distance_denominator=256)
    return words


def check_decoding(words):
    # Exhaustive closest codeword decoding checks the finite recovery
    # condition, not the asymptotic running time of the algebraic decoder.
    l = 16
    width = 8*256
    noise = width*l//4096
    ones = (1 << width)-1
    tested = 0
    for j in (0,1,7,17,64,126,255):
        z=words[j]
        for table in (0,0x93f1,0xaaaa,0xffff):
            for partial in (False,True):
                for location in (0,128,width-9):
                    rows = []
                    for i in range(l):
                        row = z if partial else z^(ones if (table >> i)&1 else 0)
                        if i==0:
                            edits = ((1<<noise)-1) << location
                            row = (row|edits) if partial else (row^edits)
                        if not partial and row.bit_count()*2 >= width:
                            row ^= ones
                        rows.append(row)
                    code = sum((sum((r >> p)&1 for r in rows)*2 >= l) << p
                               for p in range(256))
                    assert min(range(len(words)),
                               key=lambda v:(words[v]^code).bit_count()) == j
                    tested += 1
    report("corruption and deletion", length=width*l, changed_or_erased=noise,
           test_cases=tested, algorithms=["majority","closest word"])
    # Independent check of the field-value correction threshold.
    for j in (1,123,254):
        good = [(words[j] >> (16*i)) & 65535 for i in range(16)]
        for position in range(16):
            vals=[min(range(16),key=lambda y:(enc(y)^r).bit_count()) for r in good]
            vals[position]^=7
            decoded=min(product((0,1),repeat=8),
                         key=lambda w:sum(evaluate(w,i)!=y for i,y in enumerate(vals)))
            assert make_table(decoded)==words[j]
    report("one field symbol wrong", cases=48, passed=True)


def check_bundles():
    for c in (3,5,11):
        d = 3
        checked = 0
        for ell in range(8*c, 12*c+1):
            values = [n for n in range(256,8200,2)
                      if (n**c).bit_length()-1 == ell]
            assert values and max(values) < 2*min(values)
            for u in range(1+2*d):
                m = 3+(1+2*d)*ell+u
                assert (m-3)//(1+2*d) == ell
                checked+=1
        report("width bundling", c=c, d=d, lengths=checked)


if __name__ == "__main__":
    check_decoding(check_distance())
    check_bundles()
