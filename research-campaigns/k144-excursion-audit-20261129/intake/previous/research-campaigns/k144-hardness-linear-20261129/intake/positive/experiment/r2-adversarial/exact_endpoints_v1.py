"""Check complete endpoint coordinates in the unmodified v1 trajectory circuit.

Disable only the final 'some bit moved' query and query all original XOR
differences, exposed by auditing the exact production circuit serial order.
"""
import json
import os
from pathlib import Path
import platform
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import decisive_diagnostics_v1 as ref
cd = ref.cd

def inspect_case(s, name, word, point):
    expected = ref.reference(s, word, point)
    width=3*s
    f=cd.trajectory(s,word,point)
    moves=18*s
    # v1 allocates: all mismatch XORs; one OR per mismatch; a negative unit.
    first=len(f.columns)-2*moves
    assert f.columns[first:first+moves] == [n%s for n in range(moves)]
    assert f.clauses.pop()==frozenset([-(len(f.columns)-1)])
    base=len(f.clauses)
    wrong=(expected[0]^1,)+expected[1:]
    answers=[]
    for end in (expected, wrong):
        for h in range(6):
            pattern=end[h]^point[h]
            for j in range(width):
                v=first+width*h+j
                f.require(v if (pattern>>j)&1 else -v)
        answers.append(cd.satisfiable(f))
        del f.clauses[base:]
    assert answers==[True,False],(s,name,answers)
    return dict(s=s,name=name,word=word,point=point,expected_endpoint=expected,
                wrong_endpoint=wrong,query_satisfiable=answers)

def main(output):
    if output.exists():
        raise FileExistsError(output)
    start=time.monotonic()
    rows=[]
    for s in (15,16):
        b=ref.encode_symbol(0,0,1,"B")
        g=ref.encode_symbol(0,0,1,"G")
        t=ref.encode_symbol(5,0,1,"I")
        for source in (1,2):
            p=ref.point_for_rank(s,0,source)
            rows.append(inspect_case(s,f"B.wrap.source.{source}",(b,),p))
        for rank,source in [(2**(15*s-1),1<<(s-1)),(1,1),((2**(3*s)-1)**5-1,(1<<s)-1)]:
            p=ref.point_for_rank(s,rank,source)
            rows.append(inspect_case(s,f"G.rank.{rank}",(g,),p))
        p=list(ref.point_for_rank(s,0,1))
        p[5]=(1<<s)|1
        p=tuple(p)
        # These two fixed mixed-order words change different h output bits.
        u=inspect_case(s,"G.after.other.axis",(g,t),p)
        v=inspect_case(s,"G.before.other.axis",(t,g),p)
        assert u["expected_endpoint"]!=v["expected_endpoint"]
        rows.extend([u,v])
    pkg=dict(rows=rows,argv=sys.argv,python=platform.python_version(),
             randomness="deterministic",elapsed_seconds=time.monotonic()-start,
             method="Preserve raw gates; replace final moved-bit unit by all 18s endpoint delta units.")
    tmp=output.with_name("."+output.name+".tmp")
    tmp.write_text(json.dumps(pkg,indent=2,sort_keys=True)+"\n")
    os.replace(tmp,output)
    print(json.dumps(dict(cases=len(rows),endpoint_queries=2*len(rows),ok=True)))

if __name__=="__main__":
    main(Path(sys.argv[1]))
