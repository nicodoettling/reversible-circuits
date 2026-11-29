"""R2 versioned adversarial tests. Run only under coordinator bounded reservation."""
import argparse
import json
import os
from pathlib import Path
import platform
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "coordinator"))
import column_decision_v1 as cd
import sampler_v1 as sampler

def encode_symbol(h, i, j, coeff):
    return cd.SYMBOLS.index((h, i, j, coeff))

def point_for_rank(s, rank, source, h=0):
    side = (1 << (3 * s)) - 1
    fields = [0] * 6
    for k in reversed(range(6)):
        if k != h:
            rank, digit = divmod(rank, side)
            fields[k] = digit + 1
    if rank:
        raise ValueError("rank exceeds valid point grid")
    fields[h] = source << s  # the source is the middle s-bit block
    return tuple(fields)

def reference(s, word, point):
    # Direct whole-integer model, independent of the column gates and adder.
    side = 2**(3*s) - 1
    mask = 2**s - 1
    x = list(point)
    if 0 in x:
        return tuple(x)
    for letter in reversed(word):
        h, i, j, c = cd.SYMBOLS[letter]
        v = (x[h] >> (s*j)) & mask
        if c == "I":
            delta = v
        elif c == "A":
            delta = (v & 1) * 2
        elif c == "B":
            delta = ((v >> 1) | ((v & 1) << (s-1)))
        else:
            rank = 0
            for z in (x[k] for k in range(6) if k != h):
                rank = rank*side + (z-1)
            delta = sum(((v & ((rank >> (row*s)) & mask)).bit_count() % 2) << row
                        for row in range(s))
        x[h] ^= delta << (i*s)
    return tuple(x)

def point_tests():
    rows = []
    for s in (15,16):
        side = 2**(3*s)-1
        g = encode_symbol(0,0,1,"G")
        b = encode_symbol(0,0,1,"B")
        t = encode_symbol(5,0,1,"I")
        cases = [(f"B.wrap.{v}",(b,),point_for_rank(s,0,v)) for v in (1,2)]
        for rank, source in [(0,1),(1,1),(2**(15*s-1),1 << (s-1)),
                             (2**(15*s-1),1),(side**5-1,2**s-1)]:
            cases.append((f"G.rank.{rank}.src.{source}",(g,),point_for_rank(s,rank,source)))
        # Changing axis 5 before G changes low rank bit and modifies its high bits as well.
        ram = list(point_for_rank(s, 0, 1))
        ram[5] = (1 << s) | 1
        cases.append(("mixed-forward",(g,t,g,t),tuple(ram)))
        cases.append(("mixed-reverse",(t,g,t,g),tuple(ram)))
        for label, word, point in cases:
            expected = reference(s,word,point) != point
            f = cd.trajectory(s,word,point)
            observed = cd.satisfiable(f)
            if expected != observed:
                raise AssertionError((s,label,expected,observed))
            rows.append(dict(s=s,case=label,word=word,point=point,expected_moved=expected,
                             observed=observed,variables=len(f.columns)-2,clauses=len(f.clauses)))
        invalid = (0,1,1,1,1,1)
        assert cd.satisfiable(cd.trajectory(s,(g,),invalid)) is False
        rows.append(dict(s=s,case="invalid-zero",word=[g],point=invalid,expected_moved=False,
                         observed=False))
    return rows

def rank_of(word):
    value=0
    for a in word:
        value=144*value+a
    return value

def tape_tests():
    s=15
    m=sampler.length(s)
    rounds=2*18*s*144**(m//2)
    bit_count=(144**m-1).bit_length()
    rows=[]
    cases=[("immediate",[0],(0,)*m,1),
           ("one-out-of-range-and-one-nonidentity",[(1<<bit_count)-1,1,rank_of((1,)*m)],
            (1,)*m,3),
           ("all-out-of-range",None,(0,)*m,rounds)]
    for name, values, want, count in cases:
        used=0
        def bits(b):
            nonlocal used
            assert b==bit_count
            used+=1
            return (1<<b)-1 if values is None else values[used-1]
        got=sampler.sample(s,bits)
        assert got==want and used==count
        rows.append(dict(s=s,m=m,case=name,rounds=rounds,used=used,
                         bits_per_trial=bit_count,word=got))
    return rows

def raw_test(case):
    s=15
    a=encode_symbol(0,0,1,"A")
    b=encode_symbol(0,0,1,"B")
    t=encode_symbol(0,1,2,"I")
    z=encode_symbol(0,0,2,"B")
    if case=="a2":
        w=(a,a)
    elif case=="b-steinberg":
        w=(b,t,b,t,z)
    else:
        raise ValueError(case)
    f=cd.trajectory(s,w)
    result=cd.satisfiable(f)
    assert result is False
    return [dict(case=case,word=w,s=s,points_pinned=False,
                 variables=len(f.columns)-2,clauses=len(f.clauses),satisfiable=result)]

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("case", choices=["points","tapes","a2","b-steinberg"])
    parser.add_argument("output",type=Path)
    args=parser.parse_args()
    if args.output.exists():
        raise FileExistsError(args.output)
    start=time.monotonic()
    if args.case=="points":
        rows=point_tests()
    elif args.case=="tapes":
        rows=tape_tests()
    else:
        rows=raw_test(args.case)
    result=dict(case=args.case,rows=rows,python=platform.python_version(),
                elapsed_seconds=time.monotonic()-start,randomness="deterministic",
                argv=sys.argv)
    tmp=args.output.with_name("."+args.output.name+".tmp")
    tmp.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    os.replace(tmp,args.output)
    print(json.dumps(dict(case=args.case,rows=len(rows),ok=True)))

if __name__=="__main__":
    main()
