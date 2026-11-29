"""Faithful length-six slice with odd literal multiplicities, deterministic.

Predeclared check: at s=16,m=6 enumerate all 64 literal strings on opposite
constant I-roots X,Y of axis 0. Each layer acts on a pair of bits by the same
2x2 shear, so testing the two unit columns is a complete identity criterion
on this slice. Test the real sampler with each rank as its first proposal,
and a known identity as its second. Compare exact accept/reject decisions,
including the two cube relators with odd multiplicities and no adjacent repeats.
"""
import itertools
import json
import sys
import column_decision_v1 as cd
import sampler_v1 as sampler


def ref(word):
    for initial in ((1,0),(0,1)):
        a,b=initial
        for letter in reversed(word):
            if letter=="X":
                a ^= b
            else:
                b ^= a
        if (a,b)!=initial:
            return False
    return True


codes = {k: cd.SYMBOLS.index(symbol) for k,symbol in
         (("X",(0,0,1,"I")),("Y",(0,1,0,"I")))}
rows = []
for letters in itertools.product("XY",repeat=6):
    word = tuple(codes[k] for k in letters)
    rank = 0
    for digit in word:
        rank=rank*144+digit
    draws=[]
    def bits(width):
        assert width==(144**6-1).bit_length()
        draws.append(width)
        return (rank,0)[len(draws)-1]
    expected=ref(letters)
    output=sampler.sample(16,bits)
    assert (len(draws)==1)==expected and output==(word if expected else (0,)*6)
    rows.append(dict(literal="".join(letters),returns=expected,draws=len(draws)))
true=[r["literal"] for r in rows if r["returns"]]
odd=[w for w in true if w.count("X")%2]
assert len(true)==22 and odd==["XYXYXY","YXYXYX"]
print(json.dumps(dict(s=16,m=6,python=sys.version,argv=sys.argv,alphabet=codes,
                      returns=len(true),odd_multiplicities=odd,rows=rows),indent=2))
