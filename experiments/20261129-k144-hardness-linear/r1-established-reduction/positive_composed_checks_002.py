"""Positive-fiber rank endpoint tests for two distinct residual transducers."""
from itertools import product
import json
from pathlib import Path
import platform
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"coordinator"))
import axis_stream_v1 as axis
import composed_001 as joint
from conjugacy_001 import normal_class
from quotient_001 import prior
from relative_001 import Relative


def fixture(mode,letters,n,cap,want):
    space=Relative(15,letters)
    target=normal_class(space,space.value(want))
    table=joint.short_table(15,2,space.alphabet)
    if mode=="axis":
        compiler=lambda slots,pfx:axis.AxisStream(n,prefix=pfx,cap=cap,alphabet=space.alphabet)
        residual=axis.residual
    else:
        compiler=lambda slots,pfx:joint.Residual(slots,table,2,cap)
        residual=lambda x:joint.erase(x,table,2)
    matches=[]
    anyphase=[]
    for w in product(space.alphabet,repeat=n):
        z=residual(w)
        if len(z)>cap:
            continue
        stack,p=space.value(z)
        for j in space.states:
            try:
                same=normal_class(space,(stack,j))==target
            except ValueError:
                continue
            if same:
                anyphase.append(w)
                if j==p:
                    matches.append(w)
    assert len(matches)>2
    def truecount(pfx,allphase=False):
        slots=[(x,) for x in pfx]+[space.alphabet]*(n-len(pfx))
        return joint.Geometric(space,compiler(slots,pfx)).count(target,allphase)
    assert len(anyphase)==truecount((),True) and len(matches)==truecount(())
    probes=[]
    for rank in (0,len(matches)//2,len(matches)-1):
        remain=rank
        prefix=()
        for i in range(n):
            for a in space.alphabet:
                value=truecount(prefix+(a,))
                if remain<value:
                    prefix+=(a,)
                    break
                remain-=value
            else:
                raise AssertionError("unaccounted rank")
        assert prefix==matches[rank]
        probes.append(rank)
    return [mode,n,cap,len(matches),len(anyphase),probes]


if __name__=="__main__":
    op=prior.literal.ID
    b,c=(op[i,0,1,"B"] for i in (0,1))
    i=op[0,1,2,"I"]
    d=op[0,0,2,"B"]
    g=op[0,1,2,"G"]
    print(json.dumps({"python":platform.python_version(),"positive":[fixture("short",(b,c),6,4,(b,c,b,c)),fixture("axis",(b,i,d,g),7,5,(b,i,b,i,d))]}))
