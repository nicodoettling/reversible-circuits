"""Independent enumeration of raw sorting/stack charts and barriers."""
from collections import Counter, defaultdict
from itertools import product
import json
import platform
import random

from axis_stream_v1 import AxisStream, residual
from clock_checks_v1 import eval_half


def direct(w):
    blocks=[[]]
    barriers=[]
    for a in w:
        if a%4==3:
            barriers.append(a)
            blocks.append([])
        else:
            blocks[-1].append(a)
    out=[]
    for i,block in enumerate(blocks):
        for h in range(6):
            row=[a for a in block if a//24==h]
            while True:
                j=next((j for j in range(len(row)-1) if row[j]==row[j+1]),None)
                if j is None:
                    break
                del row[j:j+2]
            out.extend(row)
        if i<len(barriers):
            out.append(barriers[i])
    return tuple(out)


def distribution(table):
    at=[Counter() for _ in table.edges]
    at[table.start][()]=1
    out=Counter()
    for i,edges in enumerate(table.edges):
        for w,n in at[i].items():
            if i in table.finals:
                out[w]+=n*table.finals[i]
            for a,q,v in edges:
                assert q>i
                at[q][w+(a,)]+=v*n
    return out


def exhaust():
    records=[]
    alphabet=(0,1,24,25,3)
    for n,prefix,cap in [(0,(),0),(4,(),4),(5,(24,0),5),(5,(1,3,24),5),
                         (6,(1,24,1),3),(4,(3,3),3),(5,(1,24,1,24,3),4)]:
        expected=Counter()
        for suffix in product(alphabet,repeat=n-len(prefix)):
            w=prefix+suffix
            z=direct(w)
            assert z==residual(w)
            if len(z)<=cap:
                expected[z]+=1
        table=AxisStream(n,prefix,cap,alphabet)
        actual=distribution(table)
        assert actual==expected
        for w,count in list(expected.items())[:10]:
            assert table.mass(w)==count
        records.append([n,list(prefix),cap,len(expected),sum(expected.values()),len(table.edges)])
    return records


def literal():
    full=AxisStream(2,cap=2)
    assert full.mass(())==108
    assert all(full.mass((g,g))==1 for g in range(3,144,4))
    assert full.mass((0,24))==2
    assert full.mass((24,0))==0
    rng=random.Random(40157)
    checks=0
    for s in (15,33):
        for _ in range(36):
            w=tuple(rng.randrange(144) for _ in range(24))
            p=tuple(rng.randrange(1,1<<(3*s)) for _ in range(6))
            assert eval_half(s,w,p)==eval_half(s,residual(w),p)
            checks+=1
    return {"all_native_m2_empty":108,"all_native_m2_G_doubles":36,
            "physical_random_checks":checks,"full_m2_states":len(full.edges)}


if __name__=="__main__":
    print(json.dumps({"python":platform.python_version(),"tiny":exhaust(),"native":literal()},indent=2))
